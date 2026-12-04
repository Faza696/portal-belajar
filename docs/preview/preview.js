const root = document.documentElement;
const themeButton = document.querySelector(".theme-button");
const currentUrl = new URL(location.href);
let read = currentUrl.searchParams.get("read") === "1";
let complete = currentUrl.searchParams.get("complete") === "1";

function updateUrl() {
  currentUrl.searchParams.set("theme", root.dataset.theme);
  if (read) currentUrl.searchParams.set("read", "1");
  if (complete) currentUrl.searchParams.set("complete", "1");
  else currentUrl.searchParams.delete("complete");
  try { history.replaceState(null, "", currentUrl); } catch {
    // Some file URL implementations restrict history updates.
  }
}

function syncLinks() {
  updateUrl();
  for (const link of document.querySelectorAll('a[href$=".html"], a[data-preview-link]')) {
    const target = new URL(link.href);
    target.searchParams.set("theme", root.dataset.theme);
    if (read) target.searchParams.set("read", "1");
    if (complete) target.searchParams.set("complete", "1");
    else target.searchParams.delete("complete");
    link.href = target.href;
    link.dataset.previewLink = "";
  }
}

function setTheme(theme) {
  root.dataset.theme = theme;
  root.classList.toggle("dark", theme === "dark");
  root.classList.toggle("light", theme === "light");
  root.style.colorScheme = theme;
  themeButton.setAttribute("aria-pressed", String(theme === "dark"));
  syncLinks();
}

const mark = document.querySelector("#mark-read");
if (mark) {
  read = true;
  const updateMark = () => {
    mark.textContent = complete ? "Selesai dibaca" : "Tandai selesai";
    mark.setAttribute("aria-pressed", String(complete));
    syncLinks();
  };
  mark.addEventListener("click", () => {
    complete = !complete;
    updateMark();
  });
  updateMark();
}

const continueReading = document.querySelector("#continue-reading");
if (continueReading && read) continueReading.hidden = false;
const progressText = document.querySelector("#lesson-progress");
if (progressText && complete) {
  progressText.textContent = "1 dari 1 subbab selesai";
  document.querySelector("progress").value = 1;
}

setTheme(root.dataset.theme);
themeButton.addEventListener("click", () => setTheme(root.dataset.theme === "dark" ? "light" : "dark"));

for (const bank of document.querySelectorAll(".preview-bank")) {
  const questions = [...bank.querySelectorAll(".preview-question")];
  const tally = bank.querySelector("[data-tally]");
  const filters = [...bank.querySelectorAll("select[data-filter]")];
  const repeat = bank.querySelector("[data-repeat]");
  const empty = bank.querySelector("[data-empty]");
  let repeated = null;

  function update() {
    for (const question of questions) {
      question.hidden = (repeated && !repeated.includes(question)) || filters.some((filter) => (
        filter.value && question.dataset[filter.dataset.filter] !== filter.value
      ));
    }
    tally.textContent = questions.filter((question) => question.dataset.status === "benar").length + " dari " + questions.length + " soal benar";
    if (repeat) {
      repeat.disabled = !repeated && !questions.some((question) => question.dataset.status === "salah");
      repeat.textContent = repeated ? "Akhiri pengerjaan ulang" : "Kerjakan ulang yang salah";
    }
    if (empty) empty.hidden = questions.some((question) => !question.hidden);
  }

  for (const filter of filters) filter.addEventListener("change", update);
  repeat?.addEventListener("click", () => {
    repeated = repeated ? null : questions.filter((question) => question.dataset.status === "salah");
    if (repeated) {
      for (const filter of filters) filter.value = "";
      for (const question of repeated) {
        question.querySelector("form").reset();
        question.querySelector("output").textContent = "";
        const check = question.querySelector('button[type="submit"]');
        if (check) check.disabled = true;
      }
    }
    update();
  });

  for (const question of questions) {
    const form = question.querySelector("form");
    const output = form.querySelector("output");
    const check = form.querySelector('button[type="submit"]');
    const getAnswer = () => new FormData(form).get("answer")?.toString().trim() ?? "";
    function showResult(correct) {
      question.dataset.status = correct ? "benar" : "salah";
      output.textContent = correct ? "Jawaban benar." : "Jawaban salah. Kamu bisa mencoba lagi.";
      output.className = question.dataset.status;
      update();
    }
    form.addEventListener("input", () => { if (check) check.disabled = !getAnswer(); });
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const answer = getAnswer();
      if (!answer) return;
      const terms = answer.replaceAll(",", ".").split("/").map((term) => term.trim());
      const numeric = terms.map(Number);
      const value = numeric.length === 2 ? numeric[0] / numeric[1] : numeric[0];
      const correct = form.dataset.tolerance && numeric.length < 3 && terms.every((term) => /^[+-]?(?:\d+(?:\.\d*)?|\.\d+)$/.test(term))
        ? Number.isFinite(value) && Math.abs(value - Number(form.dataset.answer)) <= Number(form.dataset.tolerance)
        : answer.toLowerCase() === form.dataset.answer.toLowerCase();
      showResult(correct);
    });

    for (const toggle of question.querySelectorAll("[data-toggle]")) {
      const section = document.getElementById(toggle.getAttribute("aria-controls"));
      toggle.addEventListener("click", () => {
        section.hidden = !section.hidden;
        toggle.setAttribute("aria-expanded", String(!section.hidden));
        if (toggle.dataset.toggle === "solution") toggle.textContent = section.hidden ? "Lihat pembahasan" : "Tutup pembahasan";
      });
    }
    const expand = question.querySelector("[data-expand]");
    const next = question.querySelector("[data-next]");
    const all = question.querySelector("[data-all]");
    const parts = [...question.querySelectorAll("[data-part]")];
    function showSteps(count) {
      parts.forEach((item, index) => { item.hidden = index >= count; });
      if (next) next.hidden = count >= parts.length;
      if (all) all.hidden = count + 1 >= parts.length;
    }
    showSteps(1);
    next?.addEventListener("click", () => showSteps(parts.filter((item) => !item.hidden).length + 1));
    all?.addEventListener("click", () => showSteps(parts.length));
    expand?.addEventListener("click", () => {
      const solution = document.getElementById(expand.getAttribute("aria-controls"));
      solution.hidden = !solution.hidden;
      expand.setAttribute("aria-expanded", String(!solution.hidden));
      question.querySelector("[data-self-assess]").hidden = solution.hidden;
      showSteps(parts.length);
    });
    question.querySelector("[data-mark-correct]")?.addEventListener("click", () => showResult(true));
    question.querySelector("[data-mark-incorrect]")?.addEventListener("click", () => showResult(false));
  }

  update();
}

