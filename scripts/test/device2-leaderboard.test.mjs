import "next/dist/server/node-environment-baseline.js";
import assert from "node:assert/strict";
import { createHmac, randomUUID } from "node:crypto";
import test from "node:test";
import { NextRequest } from "next/server.js";
import { workAsyncStorage } from "next/dist/server/app-render/work-async-storage.external.js";
import { workUnitAsyncStorage } from "next/dist/server/app-render/work-unit-async-storage.external.js";
import { fixtureFetch, fixtureKey } from "./supabase-fixture.mjs";


// Run with node --conditions=react-server --import tsx --test scripts/test/device2-leaderboard.test.mjs.
// Regresi Pilar 1 (tepat 2 perangkat per token) + Pilar 2 (leaderboard).
const origin = "http://portal.test";
const database = "http://supabase.test";
const accessSecret = "local-test-access-secret-32-characters";
const premium = "/belajar/kalkulus/materi/07-aplikasi-integral/luas-antara-dua-kurva";
const email = "dua-perangkat@example.test";
const code = "ST23456789";

function request(path, { json, cookies, method = "GET" } = {}) {
  const headers = new Headers({ origin });
  if (cookies) headers.set("cookie", cookies);
  if (json) headers.set("content-type", "application/json");
  return new NextRequest(origin + path, { method, headers, body: json ? JSON.stringify(json) : undefined });
}

async function result(response, expected) {
  const body = await response.json();
  assert.equal(response.status, expected, JSON.stringify(body));
  return body;
}

function cookieHeader(response, names) {
  const relevant = response.headers.getSetCookie().filter((cookie) =>
    names.includes(cookie.slice(0, cookie.indexOf("="))));
  assert.equal(relevant.length, names.length);
  return relevant.map((cookie) => cookie.split(";", 1)[0]).join("; ");
}

async function fixture(path, init = {}) {
  const headers = { apikey: fixtureKey, authorization: "Bearer " + fixtureKey, "content-type": "application/json" };
  return fixtureFetch(database + path, { ...init, headers: { ...headers, ...init.headers } });
}

function requestContext(req, run) {
  return workAsyncStorage.run({ route: req.nextUrl.pathname }, () =>
    workUnitAsyncStorage.run({ type: "request", phase: "render", cookies: req.cookies }, run));
}

test("exactly two devices per token and leaderboard ranking", async (t) => {
  const values = {
    SITE: "statistika", NODE_ENV: "production", NEXT_PUBLIC_SITE_URL: origin,
    SUPABASE_URL: database, SUPABASE_SERVICE_ROLE_KEY: fixtureKey,
    ACCESS_JWT_SECRET: accessSecret,
  };
  const prior = Object.fromEntries(Object.keys(values).map((key) => [key, process.env[key]]));
  Object.assign(process.env, values);
  t.after(() => {
    for (const [key, value] of Object.entries(prior)) {
      if (value === undefined) delete process.env[key];
      else process.env[key] = value;
    }
  });
  t.mock.method(globalThis, "fetch", (input, init) => {
    assert.equal(new URL(input).origin, database);
    return fixtureFetch(input, init);
  });

  const [{ POST: redeem }, { proxy }, progress, { rate, HttpError }] = await Promise.all([
    import("../../src/app/api/redeem/route.ts"),
    import("../../src/proxy.ts"),
    import("../../src/lib/server/learning-progress.ts"),
    import("../../src/lib/server/http.ts"),
  ]);

  // Lisensi baru langsung berkuota tepat 2.
  const [product] = await result(await fixture("/rest/v1/products?site=eq.statistika&select=id"), 200);
  const [license] = await result(await fixture("/rest/v1/licenses", {
    method: "POST",
    headers: { prefer: "return=representation" },
    body: JSON.stringify({ product_id: product.id, email, code }),
  }), 201);
  assert.equal(license.max_devices, 2);

  const enter = (deviceId = randomUUID()) =>
    redeem(request("/api/redeem", { method: "POST", json: { email, code, deviceId } }));
  const visit = (cookies) => {
    const req = request(premium, { cookies });
    return requestContext(req, () => proxy(req));
  };

  // (1) Device #1 redeem sukses dan bisa membuka materi premium.
  const device1 = randomUUID();
  const first = await enter(device1);
  const access1 = cookieHeader(first, ["akses", "did"]);
  await result(first, 200);
  assert.equal((await visit(access1)).headers.get("x-middleware-next"), "1");

  // (5) Backward compat: token warisan tanpa klaim bid pada lisensi lama
  // (device_binding_id null) tetap sah, tidak tertendang upgrade 2-device.
  await result(await fixture("/rest/v1/licenses?id=eq." + license.id, {
    method: "PATCH",
    headers: { prefer: "return=representation" },
    body: JSON.stringify({ device_binding_id: null }),
  }), 200);
  const [tokenPart, devicePart] = access1.split("; ").sort();
  const [header, payload] = tokenPart.slice("akses=".length).split(".");
  const claims = JSON.parse(Buffer.from(payload, "base64url").toString("utf8"));
  delete claims.bid;
  const unsigned = header + "." + Buffer.from(JSON.stringify(claims)).toString("base64url");
  const legacy = "akses=" + unsigned + "." +
    createHmac("sha256", accessSecret).update(unsigned).digest("base64url") + "; " + devicePart;
  const legacyVisit = await visit(legacy);
  assert.equal(legacyVisit.headers.get("x-middleware-next"), "1",
    legacyVisit.status + " " + legacyVisit.headers.get("location"));

  await result(await fixture("/rest/v1/licenses?id=eq." + license.id, {
    method: "PATCH",
    headers: { prefer: "return=representation" },
    body: JSON.stringify({ device_binding_id: license.device_binding_id }),
  }), 200);

  // (2) Device #2 token sama sukses; Device #1 tetap aktif.
  const device2 = randomUUID();
  const second = await enter(device2);
  const access2 = cookieHeader(second, ["akses", "did"]);
  await result(second, 200);
  assert.equal((await visit(access1)).headers.get("x-middleware-next"), "1");
  assert.equal((await visit(access2)).headers.get("x-middleware-next"), "1");

  // (3) Refresh/akses ulang kedua perangkat tetap sah (redeem ulang idempoten).
  await result(await enter(device1), 200);
  await result(await enter(device2), 200);
  assert.equal((await visit(access1)).headers.get("x-middleware-next"), "1");
  assert.equal((await visit(access2)).headers.get("x-middleware-next"), "1");

  // (4) Device #3 ditolak 409 dengan pesan Bahasa Indonesia yang jelas.
  const rejected = await result(await enter(), 409);
  assert.match(rejected.error, /dua perangkat/);

  // (6) Leaderboard: urutan XP, tie-breaking nama, progres, isolasi per-site.
  // Route /api/leaderboard adalah pembungkus tipis di atas fungsi-fungsi ini
  // (route mengimpor sumber MDX fumadocs yang hanya dikompilasi Next).
  const store = (await progress.getProgressStore(true)).store;
  const member = async (nickname) => {
    const token = randomUUID().replaceAll("-", "") + "x".repeat(11);
    const id = progress.profileId(token);
    await store.saveNickname(id, nickname);
    return { token, id };
  };
  const andi = await member("Andi");
  const bimo = await member("Bimo");
  const citra = await member("Citra");
  await progress.awardActivity(store, andi.id, { action: "award", source: "read", target: premium });
  await progress.awardActivity(store, andi.id, { action: "award", source: "correct", target: "kal-06-01-001", answer: "B" });
  await progress.awardActivity(store, bimo.id, { action: "award", source: "read", target: premium });
  await progress.awardActivity(store, citra.id, { action: "award", source: "read", target: premium });

  // Profil situs lain tidak boleh bocor ke papan statistika.
  await result(await fixture("/storage/v1/object/learning-progress/umum/profiles/" + "a".repeat(64), {
    method: "POST", body: JSON.stringify({ nickname: "UmumSaja" }),
  }), 200);

  const board = await progress.leaderboard(andi.id, await progress.getProgressStore());
  assert.deepEqual(board.entries.map(({ nickname, xp, rank }) => [nickname, xp, rank]), [
    ["Andi", 30, 1], ["Bimo", 10, 2], ["Citra", 10, 3],
  ]);
  assert.deepEqual(
    board.entries.map(({ readCount, correctCount }) => [readCount, correctCount]),
    [[1, 1], [1, 0], [1, 0]],
  );
  assert.equal(board.entries[0].isYou, true);
  assert.equal(board.entries.some(({ nickname }) => nickname === "UmumSaja"), false);

  // (7) Snapshot leaderboard tanpa PII: tanpa email, token mentah, IP, path storage.
  const raw = JSON.stringify(board);
  assert.equal(raw.includes("@"), false);
  assert.equal(raw.includes(andi.token), false);
  assert.equal(/learning-progress|storage\/v1|127\.0\.0\.1/.test(raw), false);

  // (8) Rate limit take_rate_event kind leaderboard & leaderboard_ip, dan
  // helper rate() route melempar HttpError 429 berbahasa Indonesia.
  for (const kind of ["leaderboard", "leaderboard_ip"]) {
    const take = () => fixture("/rest/v1/rpc/take_rate_event", {
      method: "POST",
      body: JSON.stringify({ p_kind: kind, p_key: "uji-" + kind, p_limit: 2, p_window_seconds: 900 }),
    }).then((response) => result(response, 200));
    assert.equal(await take(), true);
    assert.equal(await take(), true);
    assert.equal(await take(), false);
  }
  await rate("leaderboard", "uji-route", 1, 900);
  await assert.rejects(rate("leaderboard", "uji-route", 1, 900), (error) =>
    error instanceof HttpError && error.status === 429 && /Terlalu banyak/.test(error.message));
});
