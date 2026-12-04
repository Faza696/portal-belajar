const { copyFileSync, mkdirSync, readFileSync } = require('node:fs');
const { basename, join } = require('node:path');
const { spawnSync } = require('node:child_process');
const { blocks, inline, escapeHtml: esc } = require('./render.cjs');

function loadYaml(file) {
  const text = readFileSync(file, 'utf8');
  try {
    return require('yaml').parse(text);
  } catch (error) {
    if (error.code !== 'MODULE_NOT_FOUND') throw error;
    const result = spawnSync('python', ['-c', 'import json,sys,yaml; print(json.dumps(yaml.safe_load(sys.stdin.buffer.read())))'], { input: text, encoding: 'utf8' });
    if (result.status !== 0) throw new Error('Install dependencies with npm or use Python with PyYAML: ' + result.stderr);
    return JSON.parse(result.stdout);
  }
}

const difficulty = { 1: 'Mudah', 2: 'Sedang', 3: 'Ujian' };
const format = { pg: 'Pilihan ganda', isian: 'Isian angka', uraian: 'Uraian' };

function renderExercises(questions) {
  const choices = (options) => Object.entries(options).map(([value, title]) => '<option value="' + value + '">' + title + '</option>').join('');
  return `<main class="shell practice preview-practice">
    <header class="page-intro">
      <a href="materi.html">Kembali ke materi</a>
      <p>Metode Statistika Parametrik · Bab 7: Penarikan Sampel</p>
      <h1>Latihan Teorema Limit Pusat</h1>
    </header>
    <div class="preview-bank">
      <section class="card preview-filters" aria-label="Filter soal">
        <label>Tingkat<select data-filter="tingkat"><option value="">Semua tingkat</option>${choices(difficulty)}</select></label>
        <label>Tipe soal<select data-filter="tipe"><option value="">Semua tipe</option>${choices(format)}</select></label>
        <label>Status<select data-filter="status"><option value="">Semua status</option><option value="belum">Belum dikerjakan</option><option value="benar">Benar</option><option value="salah">Salah</option></select></label>
        <p data-tally aria-live="polite"></p>
        <button type="button" class="action" data-repeat>Kerjakan ulang yang salah</button>
      </section>
      <p data-empty hidden>Tidak ada soal yang cocok dengan filter.</p>
      ${questions.map(renderQuestion).join('\n')}
    </div>
  </main>`;
}

function renderQuestion(question, index) {
  const { id, tingkat, tipe, jawaban, toleransi, soal, pilihan, petunjuk, pembahasan } = question;
  const radio = (choice, number) => `<label><input type="radio" name="answer" value="${'ABCD'[number]}"> <span>${'ABCD'[number]}. ${inline(choice)}</span></label>`;
  let fields;
  if (tipe === 'pg') {
    fields = `<fieldset><legend>Pilih jawaban</legend>${pilihan.map(radio).join('')}</fieldset>`;
  } else if (tipe === 'isian') {
    fields = `<label>Jawaban angka<input type="text" name="answer" inputmode="decimal" autocomplete="off"></label>`;
  } else {
    fields = `<label>Jawabanmu<textarea name="answer" rows="4"></textarea></label>`;
  }
  const steps = pembahasan.trim().split(/\n\s*\n(?=\*\*(?:Langkah|Cek))/);
  return `<article id="${id}" class="card preview-question" data-tingkat="${tingkat}" data-tipe="${tipe}" data-status="belum">
    <p class="preview-meta">${difficulty[tingkat]} · ${format[tipe]} · ${esc(question.sumber)}</p>
    <h2>Soal ${index + 1}</h2>
    ${blocks(soal)}
    <form data-answer="${esc(jawaban)}"${toleransi == null ? '' : ' data-tolerance="' + toleransi + '"'}>
      ${fields}
      ${tipe === 'uraian' ? '' : '<button class="action primary" type="submit" disabled>Cek jawaban</button>'}
      <output aria-live="polite"></output>
    </form>
    <div class="actions">
      <button type="button" class="action" data-toggle="hint" aria-expanded="false" aria-controls="${id}-hint">Petunjuk</button>
      ${tipe === 'uraian' ? `<button type="button" class="action" data-expand aria-expanded="false" aria-controls="${id}-solution">Bandingkan jawaban</button>` :
      `<button type="button" class="action" data-toggle="solution" aria-expanded="false" aria-controls="${id}-solution">Lihat pembahasan</button>`}
    </div>
    <div id="${id}-hint" class="preview-note" hidden>${blocks(petunjuk)}</div>
    <section id="${id}-solution" class="preview-note" aria-label="Pembahasan soal ${index + 1}" hidden>
      ${steps.map((text) => '<div data-part>' + blocks(text) + '</div>').join('')}
      <div class="actions">
        <button type="button" class="action" data-next>Langkah berikutnya</button>
        <button type="button" class="action" data-all>Tampilkan semua langkah</button>
      </div>
      ${tipe === 'uraian' ? '<div class="actions" data-self-assess hidden><button type="button" class="action" data-mark-correct>Jawabanku benar</button><button type="button" class="action" data-mark-incorrect>Jawabanku perlu diperbaiki</button></div>' : ''}
    </section>
  </article>`;
}

const componentLabels = {
  TujuanBelajar: '', Definisi: 'Definisi', Teorema: 'Teorema', Rumus: 'Rumus', Bukti: 'Bukti',
  Catatan: 'Catatan', KesalahanUmum: '', Salah: 'Kesalahan', Benar: 'Perbaikan', Ringkasan: '',
};
const slug = (title) => title.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
function renderLesson(file, questions, output) {
  const content = readFileSync(file, 'utf8').replace(/\r/g, '');
  const [, frontmatter, body] = content.match(/^---\n([\s\S]+?)\n---\n([\s\S]+)$/);
  if (!/^gratis: true$/m.test(frontmatter)) throw new Error("Preview requires a free lesson");
  const title = frontmatter.match(/^title: "([^"]+)"$/m)[1];
  const description = frontmatter.match(/^description: "([^"]+)"$/m)[1];
  const headings = [...body.matchAll(/^## (.+)$/gm)].map((match) => match[1]);
  const chapters = '<nav aria-label="Subbab"><a href="belajar.html">Dashboard belajar</a><a href="materi.html" aria-current="page">' + esc(title) + '</a><a href="latihan.html">Latihan</a></nav>';
  const toc = '<nav aria-label="Daftar isi">' + headings.map((heading) => '<a href="#' + slug(heading) + '">' + esc(heading) + '</a>').join('') + '</nav>';
  const rendered = body.split(/(^## .+$|^<\/?[A-Z].*>$)/m).filter((part) => part.trim()).map((part) => {
    if (part.startsWith('## ')) return '<h2 id="' + slug(part.slice(3)) + '">' + esc(part.slice(3)) + '</h2>';
    if (!part.startsWith('<')) return blocks(part);
    const [, closing, component] = part.match(/^<(\/?)([A-Za-z]+)/);
    const props = Object.fromEntries([...part.matchAll(/(\w+)="([^"]*)"/g)].map((match) => [match[1], match[2]]));
    if (component === 'Latihan') return `<p>Uji pemahaman dengan ${questions.length} soal pada subbab ini.</p><a class="action primary" href="latihan.html">Buka latihan</a>`;
    if (component === 'Gambar') {
      const name = basename(props.src);
      const folder = join(output, 'media');
      mkdirSync(folder, { recursive: true });
      copyFileSync(join('public', props.src), join(folder, name));
      return `<figure><img src="media/${esc(name)}" alt="${esc(props.alt)}" width="800" height="450"><figcaption>${esc(props.caption)}</figcaption></figure>`;
    }
    if (component === 'Contoh') return closing ? '</details>' : `<details class="preview-example" id="${esc(props.id)}"><summary>${esc(props.judul)} <span class="preview-meta">· ${esc(props.tingkat)}</span></summary>`;
    if (component === 'Langkah') return closing ? '</section>' : '<section class="preview-step"><h4>' + esc(props.judul) + '</h4>';
    if (component === 'TabelGeser') return closing ? '</div>' : '<div class="preview-note"><h4>' + esc(props.judul) + '</h4>';
    if (!(component in componentLabels)) throw new Error('Unknown MDX component ' + component);
    const label = props.judul || componentLabels[component];
    return closing ? '</div>' : '<div class="preview-note">' + (label ? '<h3>' + esc(label) + '</h3>' : '');
  }).join('\n');
  return `<main class="shell preview-reader">
    <aside><div class="desktop-nav card">${chapters}</div><details class="mobile-nav"><summary>Navigasi dan daftar isi</summary>${chapters}${toc}</details></aside>
    <article class="preview-article">
      <p class="breadcrumb">Metode Statistika Parametrik · Bab 7: Penarikan Sampel</p>
      <h1>${esc(title)}</h1>
      <p>${esc(description)}</p>
      ${rendered}
      <div class="actions"><button id="mark-read" class="action" type="button" aria-pressed="false">Tandai selesai</button><a class="action" href="belajar.html">Kembali ke dashboard</a></div>
    </article>
    <aside class="desktop-nav card preview-toc">${toc}</aside>
  </main>`;
}

function previewContent(output) {
  const path = 'content/statistika/msp/';
  const questions = loadYaml(path + 'soal/07-penarikan-sampel.yaml').filter((item) => item.gratis && item.subbab === 'teorema-limit-pusat');
  const lesson = renderLesson(path + 'materi/07-penarikan-sampel/teorema-limit-pusat.mdx', questions, output);
  copyFileSync('src/app/portal.css', join(output, 'portal.css'));
  return { count: questions.length, lesson, exercises: renderExercises(questions) };
}

module.exports = { previewContent };


