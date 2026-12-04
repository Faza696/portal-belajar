const { copyFileSync, cpSync, mkdirSync, readFileSync, writeFileSync } = require('node:fs');
const { dirname, join, resolve, relative } = require('node:path');
const { parse } = require('yaml');
const { escapeHtml: esc } = require('./render.cjs');

const root = resolve(__dirname, '../..');
const output = join(root, 'docs/review-fase-3');
const dependency = (name) => require.resolve(name, {
  paths: [root, join(root, '.dev-d/preview-deps')],
});
const katexPath = dependency('katex');
const katex = require(katexPath);
const { marked } = require(dependency('marked'));

const courses = [
  { slug: 'msp', name: 'Metode Statistika Parametrik', color: 'teal', chapter: '07-penarikan-sampel', lesson: 'teorema-limit-pusat' },
  { slug: 'kalkulus', name: 'Kalkulus I', color: 'blue', chapter: '07-aplikasi-integral', lesson: 'luas-antara-dua-kurva' },
  { slug: 'aljabar-linier', name: 'Aljabar Linier', color: 'violet', chapter: '03-kombinasi-pembangun-dan-basis', lesson: 'kombinasi-linier' },
];

const labels = {
  TujuanBelajar: '', Definisi: 'Definisi', Teorema: 'Teorema atau sifat', Rumus: 'Rumus',
  Catatan: 'Catatan', Tips: 'Tips', Peringatan: 'Peringatan', KesalahanUmum: '', Salah: 'Salah',
  Benar: 'Benar', Ringkasan: '', Bukti: 'Bukti atau penurunan', TabelGeser: 'Tabel',
};
const difficulty = { 1: 'Mudah', 2: 'Sedang', 3: 'Ujian' };
const types = { pg: 'Pilihan ganda', isian: 'Isian', uraian: 'Uraian', 'benar-salah': 'Benar atau salah' };

function renderMarkdown(source, inline = false) {
  const figures = [];
  const math = [];
  const masked = String(source).trim().replace(/<figure>\s*(<svg\b[\s\S]*?<\/svg>)\s*<figcaption>([\s\S]*?)<\/figcaption>\s*<\/figure>|(<svg\b[\s\S]*?<\/svg>)/g, (_, figure, caption, svg) => {
    figures.push(figure ? figure + '<figcaption>' + renderMarkdown(caption, true) + '</figcaption>' : svg);
    return '\n\n<figure class="review-diagram">PORTALDIAGRAM' + (figures.length - 1) + 'AKHIR</figure>\n\n';
  }).replace(/\$\$([\s\S]+?)\$\$|(?<!\\)\$([^\n$]+?)\$/g, (match, display, expression) => {
    const latex = (display ?? expression).trim();
    try {
      const rendered = katex.renderToString(latex, { displayMode: display !== undefined, throwOnError: true });
      math.push(display === undefined ? '<span class="review-inline-math">' + rendered + '</span>' : rendered);
    } catch (error) {
      throw new Error('Rumus gagal dirender: ' + latex, { cause: error });
    }
    const token = 'PORTALMATEMATIKA' + (math.length - 1) + 'AKHIR';
    return display === undefined ? token : '\n\n<div class="formula-scroll" tabindex="0">' + token + '</div>\n\n';
  });
  return (inline ? marked.parseInline(masked) : marked.parse(masked))
    .replace(/PORTALMATEMATIKA(\d+)AKHIR/g, (_, index) => math[Number(index)])
    .replace(/PORTALDIAGRAM(\d+)AKHIR/g, (_, index) => figures[Number(index)]);
}

function renderImage(props) {
  if (!props.src?.startsWith('/') || !props.alt) throw new Error('Aset lokal dan teks alternatif wajib untuk Gambar.');
  const publicDir = join(root, 'public');
  const source = resolve(publicDir, props.src.slice(1));
  const path = relative(publicDir, source).replaceAll('\\', '/');
  if (path.startsWith('../') || path.includes(':')) throw new Error('Path aset di luar direktori public: ' + props.src);
  const dest = join(output, 'media', path);
  mkdirSync(dirname(dest), { recursive: true });
  copyFileSync(source, dest);
  const url = 'media/' + path.split('/').map(encodeURIComponent).join('/');
  return '<figure><a href="' + url + '"><img src="' + url + '" alt="' + esc(props.alt) + '"></a>' +
    (props.caption ? '<figcaption>' + esc(props.caption) + '</figcaption>' : '') + '</figure>';
}

function renderLesson(body, course, total) {
  body = body.replace(/^(<(Salah|Benar)>)([^\n]+)(<\/\2>)$/gm, '$1\n\n$3\n\n$4');
  const headings = [];
  const stack = [];
  const practice = course.slug + '-latihan.html';
  const content = body.split(/(^ {0,3}## .+$|^ {0,3}<\/?[A-Z][^\n]*>\s*$)/m).map((part) => {
    part = part.trim();
    if (!part) return '';
    if (part.startsWith('## ')) {
      const title = part.slice(3);
      const id = title.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
      if (headings.some((heading) => heading.id === id)) throw new Error('Judul bagian berulang: ' + title);
      headings.push({ id, title });
      return '<h2 id="' + id + '">' + esc(title) + '</h2>';
    }
    const component = /^<(\/?)([A-Z][A-Za-z]+)\b/.exec(part);
    if (!component) return renderMarkdown(part);
    const [, closing, tag] = component;
    if (closing) {
      const entry = stack.pop();
      if (entry?.tag !== tag) throw new Error('Komponen MDX berpasangan tidak ditemukan: ' + part);
      return '</' + entry.element + '>';
    }
    const props = Object.fromEntries([...part.matchAll(/(\w+)=(?:"([^"]*)"|'([^']*)')/g)]
      .map(([, name, double, single]) => [name, double ?? single]));
    if (tag === 'Gambar') return renderImage(props);
    if (tag === 'Latihan') {
      return '<p>' + total + ' soal beserta pembahasan tersedia.</p><a class="action primary" href="' + practice + '">Buka latihan</a>';
    }
    if (!(tag in labels) && tag !== 'Contoh' && tag !== 'Langkah') throw new Error('Komponen MDX belum ditangani: ' + tag);
    const element = tag === 'Contoh' || tag === 'Bukti' ? 'details' : tag === 'Langkah' ? 'section' : 'div';
    stack.push({ tag, element });
    const title = props.judul ?? labels[tag] ?? (tag === 'Contoh' ? 'Lihat contoh' : '');
    const content = tag === 'Contoh' ? title + ' · ' + props.tingkat : title;
    const className = tag === 'Langkah' ? 'preview-step' : tag === 'Contoh' ? 'preview-example'
      : tag === 'TabelGeser' ? 'preview-note table-scroll' : 'preview-note';
    const id = props.id ? ' id="' + esc(props.id) + '"' : '';
    const heading = element === 'details' ? 'summary' : tag === 'Langkah' ? 'h4' : 'h3';
    return '<' + element + ' class="' + className + '"' + id + '>' +
      (content ? '<' + heading + '>' + esc(content) + '</' + heading + '>' : '');
  }).join('\n');
  if (stack.length) throw new Error('Komponen MDX tidak ditutup: ' + stack.map((entry) => entry.tag).join(', '));
  const toc = '<nav aria-label="Daftar isi">' + headings.map(({ id, title }) =>
    '<a href="#' + id + '">' + esc(title) + '</a>').join('') + '</nav>';
  return { content, toc };
}

function renderQuestion(question, index) {
  const { id, tipe, tingkat, soal, pilihan, jawaban, pembahasan, petunjuk, sumber, gratis } = question;
  const options = tipe === 'pg' ? pilihan : tipe === 'benar-salah' ? ['Benar', 'Salah'] : [];
  const fixedAnswer = tipe === 'pg' ? jawaban + '. ' + pilihan[jawaban.charCodeAt(0) - 65] : jawaban;
  return '<article class="card preview-question" id="' + esc(id) + '">' +
    '<p class="preview-meta">' + esc(difficulty[tingkat]) + ' · ' + esc(types[tipe]) + ' · ' + esc(sumber) + '</p>' +
    '<h2>Soal ' + (index + 1) + '</h2><p class="preview-meta">' + (gratis ? 'Gratis' : 'Premium') + '</p>' + renderMarkdown(soal) +
    (options.length ? '<ol class="question-options"' + (tipe === 'pg' ? ' type="A"' : '') + '>' +
      options.map((option) => '<li>' + renderMarkdown(option, true) + '</li>').join('') + '</ol>' : '') +
    (petunjuk ? '<details class="preview-note"><summary>Petunjuk</summary>' + renderMarkdown(petunjuk) + '</details>' : '') +
    '<details class="preview-note question-solution"><summary>Lihat pembahasan</summary><h3>Jawaban</h3>' +
    renderMarkdown(fixedAnswer) + renderMarkdown(pembahasan) + '</details></article>';
}

function page(title, body) {
  return `<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>${esc(title)} | Ruang Statistika</title>
<script src="theme.js"></script>
<link rel="stylesheet" href="portal.css">
<link rel="stylesheet" href="preview.css">
<link rel="stylesheet" href="katex.min.css">
<link rel="stylesheet" href="review.css">
</head>
<body class="portal">
<header class="masthead"><div class="shell head-inner">
<a class="brand" href="index.html">Ruang Statistika · Fase 3</a>
<button class="theme-button" type="button" data-theme-toggle>Ganti tema</button>
</div></header>
${body}
</body>
</html>`;
}

function prepare(course) {
  if (!/^\d{2}-[a-z0-9-]+$/.test(course.chapter) || !/^[a-z0-9-]+$/.test(course.lesson)) {
    throw new Error('Bab atau slug subbab belum ditetapkan untuk ' + course.name);
  }
  const path = join(root, 'content/statistika', course.slug);
  const lesson = readFileSync(join(path, 'materi', course.chapter, course.lesson + '.mdx'), 'utf8').replace(/^\uFEFF/, '').replaceAll('\r', '');
  const parsed = /^---\n([\s\S]+?)\n---\n([\s\S]*)$/.exec(lesson);
  if (!parsed) throw new Error('Frontmatter tidak ditemukan: ' + course.lesson);
  const { title, description, estimasi_menit: minutes } = parse(parsed[1]);
  const questions = parse(readFileSync(join(path, 'soal', course.chapter + '.yaml'), 'utf8'))
    .filter(({ subbab }) => subbab === course.lesson);
  if (questions.length < 5 || !questions.every(({ pembahasan }) => pembahasan?.trim())) {
    throw new Error('Materi review perlu minimal lima soal dengan pembahasan: ' + course.lesson);
  }
  return { ...course, title, description, minutes, body: parsed[2], questions };
}

const pilots = courses.map(prepare);
mkdirSync(output, { recursive: true });
for (const course of pilots) {
  const { content, toc } = renderLesson(course.body, course, course.questions.length);
  const back = '<a href="index.html">Daftar pilot</a>';
  const lessonFile = course.slug + '-materi.html';
  const practiceFile = course.slug + '-latihan.html';
  const courseNav = '<nav aria-label="Navigasi pilot">' + back + '<a href="' + practiceFile + '">Latihan</a></nav>';
  const lesson = `<main class="shell preview-reader">
<aside><div class="desktop-nav card">${courseNav}</div><details class="mobile-nav"><summary>Navigasi dan daftar isi</summary>${courseNav}${toc}</details></aside>
<article class="preview-article"><p class="breadcrumb">${esc(course.name)}</p><h1>${esc(course.title)}</h1>
<p>${esc(course.description)}</p><p class="preview-meta">Perkiraan baca ${esc(course.minutes)} menit</p>
${content}
</article><aside class="desktop-nav card preview-toc">${toc}</aside></main>`;
  const practice = `<main class="shell practice preview-practice"><header class="page-intro">
<a href="${lessonFile}">Kembali ke materi</a><p>${esc(course.name)}</p><h1>Latihan ${esc(course.title)}</h1>
<p>${course.questions.length} soal beserta petunjuk dan pembahasan.</p></header>
<div class="preview-bank">${course.questions.map(renderQuestion).join('\n')}</div></main>`;
  writeFileSync(join(output, lessonFile), page(course.title, lesson));
  writeFileSync(join(output, practiceFile), page('Latihan ' + course.title, practice));
  console.log(course.title + ': ' + course.questions.length + ' soal');
}

const cards = pilots.map(({ slug, name, color, title, questions }) => `<article class="card" data-color="${color}"><h2>${esc(title)}</h2>
<p>${esc(name)} · ${questions.length} soal</p>
<a href="${slug}-materi.html">Buka materi</a><a href="${slug}-latihan.html">Buka latihan</a></article>`).join('\n');
writeFileSync(join(output, 'index.html'), page('Tinjauan pemilik', `<main class="shell">
<section class="hero"><p class="eyebrow">Tinjauan pemilik</p><h1>Pilot materi Fase 3</h1>
<p>Paket offline khusus pemilik ini memuat tiga subbab beserta soal gratis dan premium, termasuk pembahasan.</p></section>
<section class="section" aria-label="Pilot mata kuliah"><div class="cards">${cards}</div></section>
</main>`));
copyFileSync(join(root, 'src/app/portal.css'), join(output, 'portal.css'));
copyFileSync(join(root, 'docs/preview/preview.css'), join(output, 'preview.css'));
const katexDist = join(dirname(require.resolve('katex/package.json', { paths: [dirname(katexPath)] })), 'dist');
copyFileSync(join(katexDist, 'katex.min.css'), join(output, 'katex.min.css'));
cpSync(join(katexDist, 'fonts'), join(output, 'fonts'), { recursive: true });
copyFileSync(join(katexDist, '..', 'LICENSE'), join(output, 'LICENSE-KaTeX.txt'));
copyFileSync(join(__dirname, 'review.css'), join(output, 'review.css'));
copyFileSync(join(__dirname, 'review-theme.js'), join(output, 'theme.js'));
