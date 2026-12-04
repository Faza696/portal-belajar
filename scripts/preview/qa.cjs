const assert = require("node:assert/strict");
const { spawn } = require('node:child_process');
const { join, resolve } = require('node:path');
const { mkdirSync, mkdtempSync, writeFileSync } = require('node:fs');
const { pathToFileURL } = require('node:url');
const chrome = process.env.CHROME_PATH || "C:/Program Files/Google/Chrome/Application/chrome.exe";
const profile = mkdtempSync(join(process.env.TEMP, "portal-qa-"));
const browser = spawn(chrome, [
  "--headless=new", "--remote-debugging-pipe", "--no-sandbox", "--disable-gpu",
  "--disable-crash-reporter", "--noerrdialogs", "--disable-breakpad",
  "--disable-crashpad-for-testing", "--user-data-dir=" + profile, "about:blank",
], { windowsHide: true, stdio: ["ignore", "ignore", "ignore", "pipe", "pipe"] });
const pipe = browser.stdio[3];
let buffered = "";
let sequence = 0;
const jobs = new Map();
const listeners = new Set();
browser.stdio[4].setEncoding("utf8").on("data", (chunk) => {
  buffered += chunk;
  let boundary = buffered.indexOf("\0");
  while (boundary >= 0) {
    const message = JSON.parse(buffered.slice(0, boundary));
    buffered = buffered.slice(boundary + 1);
    jobs.get(message.id)?.(message);
    listeners.forEach((listener) => listener(message));
    boundary = buffered.indexOf("\0");
  }
});

function command(method, params = {}, sessionId) {
  const id = ++sequence;
  return new Promise((resolve, reject) => {
    jobs.set(id, (message) => {
      clearTimeout(timer);
      jobs.delete(id);
      message.error ? reject(new Error(JSON.stringify(message.error))) : resolve(message.result);
    });
    const timer = setTimeout(() => { jobs.delete(id); reject(new Error("Timeout " + method)); }, 12000);
    pipe.write(JSON.stringify({ id, method, params, sessionId }) + "\0");
  });
}

async function main() {
  const { targetId } = await command("Target.createTarget", { url: "about:blank" });
  const { sessionId } = await command("Target.attachToTarget", { targetId, flatten: true });
  const send = (method, params) => command(method, params, sessionId);
  const evaluate = async (expression) => {
    const result = await send("Runtime.evaluate", { expression, awaitPromise: true, returnByValue: true });
    if (result.exceptionDetails) throw new Error(JSON.stringify(result.exceptionDetails));
    return result.result.value;
  };
  await send("Page.enable");
  await send("Runtime.enable");
  const errors = [];
  listeners.add((message) => {
    if (message.method === "Runtime.exceptionThrown" && message.sessionId === sessionId) {
      errors.push(message.params.exceptionDetails.exception?.description ?? message.params.exceptionDetails.text);
    }
  });
  const output = resolve("docs/screenshots");
  mkdirSync(output, { recursive: true });
  const pages = process.argv.slice(2).length ? process.argv.slice(2) : ["index", "belajar", "bank", "materi", "latihan"];
  for (const name of pages) {
    for (const [width, height] of [[360, 800], [768, 1024], [1280, 800]]) {
      for (const mode of ["light", "dark"]) {
        const before = errors.length;
        await send("Emulation.setDeviceMetricsOverride", { width, height, deviceScaleFactor: 1, mobile: false });
        await send("Emulation.setEmulatedMedia", { features: [{ name: "prefers-color-scheme", value: mode }] });
        const file = pathToFileURL(resolve("docs/preview", name + ".html"));
        file.searchParams.set("theme", mode);
        file.searchParams.set("width", String(width));
        let stop;
        const loaded = new Promise((resolve, reject) => {
          const timer = setTimeout(() => { listeners.delete(stop); reject(new Error("Page failed to load: " + file.href)); }, 12000);
          stop = (message) => {
            if (message.sessionId !== sessionId || message.method !== "Page.loadEventFired") return;
            clearTimeout(timer);
            listeners.delete(stop);
            resolve();
          };
          listeners.add(stop);
        });
        const result = await send("Page.navigate", { url: file.href });
        await loaded;
        if (result.errorText) throw new Error(result.errorText + " for " + file.href);
        await evaluate("document.fonts.ready.then(() => true)");
        const overview = await evaluate("({ h1: document.querySelector('h1')?.textContent.trim(), width: document.documentElement.clientWidth, scrollWidth: document.documentElement.scrollWidth, theme: document.documentElement.dataset.theme, background: getComputedStyle(document.body).backgroundColor, unlabelledImages: [...document.images].filter(image => !image.hasAttribute('alt')).length, brokenImages: [...document.images].filter(image => !image.complete || !image.naturalWidth).length })");
        const cover = await send("Page.captureScreenshot", { format: "png", fromSurface: true });
        writeFileSync(join(output, [name, width, mode].join("-") + ".png"), Buffer.from(cover.data, "base64"));
        await send("Input.dispatchKeyEvent", { type: "keyDown", key: "Tab", code: "Tab", windowsVirtualKeyCode: 9 });
        await send("Input.dispatchKeyEvent", { type: "keyUp", key: "Tab", code: "Tab", windowsVirtualKeyCode: 9 });
        const focus = await evaluate("({ name: document.activeElement?.textContent?.trim().slice(0, 80), visible: document.activeElement?.matches(':focus-visible'), outline: getComputedStyle(document.activeElement).outlineStyle, outlineWidth: getComputedStyle(document.activeElement).outlineWidth })");
        assert(overview.h1, "Missing page heading");
        assert(overview.width <= width && overview.width >= width - 30);
        assert.equal(overview.scrollWidth, overview.width, name + " overflows horizontally at " + width);
        assert.equal(overview.theme, mode);
        assert.equal(overview.unlabelledImages, 0);
        assert.equal(overview.brokenImages, 0);
        assert(focus.visible && focus.outline === "solid" && focus.outlineWidth === "2px", "Missing keyboard focus ring");
        assert.deepEqual(errors.slice(before), []);
        const brokenLinks = await evaluate(`[...document.links].filter(link => {
          const target = new URL(link.href);
          if (target.pathname === location.pathname && target.hash) return !document.getElementById(decodeURIComponent(target.hash.slice(1)));
          return target.protocol !== "file:" || !["index", "belajar", "bank", "materi", "latihan"].some(page => target.pathname.endsWith("/" + page + ".html"));
        }).map(link => link.href)`);
        assert.deepEqual(brokenLinks, []);
        console.log(JSON.stringify({ name, mode, viewportWidth: width, ...overview, focus, errors: errors.slice(before) }));
      }
    }
  }
  async function follow(selector, page) {
    await evaluate(`document.querySelector(${JSON.stringify(selector)}).click()`).catch((error) => {
      if (!/context|navigat/i.test(error.message)) throw error;
    });
    for (let attempt = 0; attempt < 40; attempt++) {
      const ready = await evaluate(`location.pathname.endsWith("/${page}.html") && document.readyState === "complete"`).catch(() => false);
      if (ready) return;
      await new Promise((resolve) => setTimeout(resolve, 75));
    }
    throw new Error("Navigation failed to " + page);
  }

  const home = pathToFileURL(resolve("docs/preview/index.html"));
  home.searchParams.set("theme", "light");
  await send("Page.navigate", { url: home.href });
  for (let attempt = 0; attempt < 40; attempt++) {
    if (await evaluate("location.pathname.endsWith('/index.html') && document.readyState === 'complete'").catch(() => false)) break;
    await new Promise((resolve) => setTimeout(resolve, 75));
  }
  await evaluate("document.querySelector('.theme-button').click()");
  assert.equal(await evaluate("document.documentElement.dataset.theme"), "dark");
  await follow(".hero .primary", "materi");
  assert.equal(await evaluate("document.documentElement.dataset.theme"), "dark");
  assert.equal(await evaluate("document.querySelectorAll('.preview-example').length"), 3);
  await evaluate("document.querySelector('#ex-msp-07-03-002 summary').click()");
  assert.equal(await evaluate("document.querySelector('#ex-msp-07-03-002').open"), true);
  assert(await evaluate("document.querySelector('#ex-msp-07-03-002 mtable').getBoundingClientRect().height > 0"));
  await evaluate("document.querySelector('#ex-msp-07-03-002').scrollIntoView()");
  const example = await send("Page.captureScreenshot", { format: "png", fromSurface: true });
  writeFileSync(join(output, "materi-contoh-1280-dark.png"), Buffer.from(example.data, "base64"));
  await evaluate("document.querySelector('#mark-read').click()");
  assert.equal(await evaluate("document.querySelector('#mark-read').getAttribute('aria-pressed')"), "true");
  await follow(".preview-article a[href*='belajar.html']", "belajar");
  assert.equal(await evaluate("document.querySelector('#continue-reading').hidden"), false);
  assert.equal(await evaluate("document.querySelector('progress').value"), 1);
  await follow(".masthead a[href*='bank.html']", "bank");
  await follow(".cards a[href*='latihan.html']", "latihan");
  const interaction = await evaluate(`(() => {
    const questions = [...document.querySelectorAll(".preview-question")];
    const [pg, numeric, essay] = questions;
    const click = (root, selector) => root.querySelector(selector).click();
    const fill = (root, selector, value) => {
      const field = root.querySelector(selector);
      field.value = value;
      field.dispatchEvent(new Event("input", { bubbles: true }));
    };
    const check = (root) => click(root, "button[type=submit]");
    click(pg, "[value=A]");
    check(pg);
    const wrong = pg.dataset.status === "salah";
    click(document, "[data-repeat]");
    const retry = !pg.hidden && numeric.hidden && essay.hidden && pg.querySelector("button[type=submit]").disabled;
    click(pg, "[value=B]");
    check(pg);
    click(document, "[data-repeat]");
    fill(numeric, "input", "2");
    check(numeric);
    const outsideTolerance = numeric.dataset.status === "salah";
    fill(numeric, "input", "1,50");
    check(numeric);
    click(numeric, "[data-toggle=hint]");
    click(numeric, "[data-toggle=solution]");
    const firstOnly = numeric.querySelectorAll("[data-part]:not([hidden])").length === 1;
    click(numeric, "[data-next]");
    const nextStep = numeric.querySelectorAll("[data-part]:not([hidden])").length === 2;
    click(numeric, "[data-all]");
    const allSteps = [...numeric.querySelectorAll("[data-part]")].every(part => !part.hidden);
    const hint = numeric.querySelector("[data-toggle=hint]").getAttribute("aria-expanded") === "true";
    fill(essay, "textarea", "Gunakan pendekatan normal; luas ekor kiri 0,0228.");
    click(essay, "[data-expand]");
    click(essay, "[data-mark-correct]");
    const filter = document.querySelector("[data-filter=tipe]");
    filter.value = "uraian";
    filter.dispatchEvent(new Event("change", { bubbles: true }));
    const filtered = pg.hidden && numeric.hidden && !essay.hidden;
    filter.value = "";
    filter.dispatchEvent(new Event("change", { bubbles: true }));
    return { wrong, retry, outsideTolerance, hint, firstOnly, nextStep, allSteps, filtered, tally: document.querySelector("[data-tally]").textContent };
  })()`);
  assert.deepEqual(interaction, { wrong: true, retry: true, outsideTolerance: true, hint: true, firstOnly: true, nextStep: true, allSteps: true, filtered: true, tally: "3 dari 3 soal benar" });
  assert.equal(await evaluate("document.documentElement.dataset.theme"), "dark");
  await follow(".masthead a[href*='belajar.html']", "belajar");
  assert.equal(await evaluate("document.querySelector('progress').value"), 1);
  assert.deepEqual(errors, []);
  console.log(JSON.stringify({ interaction, navigation: true, progress: true, themePersistence: true }));
  await command("Browser.close");
}

main().then(() => process.exit(0), (error) => { console.error(error); browser.kill(); process.exit(1); });





