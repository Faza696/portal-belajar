const { writeFileSync } = require('node:fs');
const { previewContent } = require('./content.cjs');
const { count, lesson, exercises } = previewContent('docs/preview');
function icon(type) {
  const paths = {
    book: '<path d="M12 7v14m0-14C9 4 6 3 2 4v14c4-1 7 0 10 3 3-3 6-4 10-3V4c-4-1-7 0-10 3z"/>',
    arrow: '<path d="M5 12h14m-7-7 7 7-7 7"/>',
    list: '<path d="m3 6 2 2 3-4m-5 9 2 2 3-4m3-5h10m-10 7h10m-10 7h10"/>',
    theme: '<path d="M12 3v2m0 14v2M3 12h2m14 0h2M5.6 5.6 7 7m10 10 1.4 1.4m0-12.8L17 7M7 17l-1.4 1.4"/><circle cx="12" cy="12" r="4"/>',
  };
  return '<svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round">' + paths[type] + '</svg>';
}
const header = '<header class="masthead"><div class="shell head-inner">' +
  '<a class="brand" href="index.html">' + icon('book') + ' Ruang Statistika</a><nav aria-label="Navigasi utama">' +
  '<a href="belajar.html">Belajar</a><a href="bank.html">Latihan</a>' +
  '<button class="theme-button" type="button" aria-label="Ganti tema">' + icon('theme') + '</button></nav></div></header>';
const footer = '<footer class="site-footer"><div class="shell">Ruang Statistika</div></footer>';
const init = '(function(){const query=new URL(location.href).searchParams.get("theme"); const theme=(query==="dark" || query==="light") ? query : (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"); document.documentElement.dataset.theme=theme; document.documentElement.classList.add(theme); document.documentElement.style.colorScheme=theme;})();';
function wrap(title, body) {
  return '<!doctype html>\n<html lang="id">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>' + title + '</title>\n<script>' + init + '</script>\n<link rel="stylesheet" href="portal.css">\n<link rel="stylesheet" href="preview.css">\n<script src="preview.js" defer></script>\n</head>\n<body class="portal">\n' + header + '\n' + body + '\n</body>\n</html>\n';
}
const courseNames = [
  ['blue', 'Kalkulus I'], ['violet', 'Aljabar Linier'], ['teal', 'Metode Statistika Parametrik'],
];
function courseCards(board = false) {
  return courseNames.map(([color, name]) => {
    const sample = color === 'teal';
    return '<article class="card" data-color="' + color + '">' + icon('book') + '<h3>' + name + '</h3>' +
      '<p>' + (sample ? '1 bab · 1 subbab · ' + count + ' soal' : '0 bab · 0 subbab · 0 soal') + '</p>' +
      (sample ? '<a href="materi.html">Buka materi ' + icon('arrow') + '</a>' : '') +
      (sample && board ? ' <a href="latihan.html">Buka latihan ' + icon('arrow') + '</a>' : '') +
      '</article>';
  }).join('\n');
}
const home = '<main class="shell">\n' +
  '<section class="hero"><p class="eyebrow">Materi kuliah dan latihan</p><h1>Ruang Statistika</h1>' +
  '<p>Pelajari konsep dari dasar, ikuti setiap langkah pembahasan, lalu uji pemahaman dengan latihan soal.</p>' +
  '<div class="actions"><a class="action primary" href="materi.html">Coba gratis ' + icon('arrow') + '</a><a class="action" href="#cara-beli">Beli akses Rp2.000</a></div></section>\n' +
  '<section class="section" aria-labelledby="matkul"><h2 id="matkul">Mata kuliah</h2><div class="cards">' + courseCards() + '</div></section>\n' +
  '<section class="section"><h2>Isi lengkapnya</h2>' +
  courseNames.map(([color, name]) => '<details><summary>' + name + '</summary>' +
    (color === 'teal' ? '<ul><li><a href="materi.html">Teorema Limit Pusat</a></li></ul>' : '<p>Materi contoh belum tersedia.</p>') + '</details>').join('\n') +
  '</section>\n<section class="section" aria-label="Contoh"><div class="cards">' +
  '<a class="card" href="materi.html">' + icon('book') + '<h3>Contoh materi</h3><p>Teorema Limit Pusat</p></a>' +
  '<a class="card" href="latihan.html">' + icon('list') + '<h3>Contoh latihan</h3><p>Kerjakan soal dan buka pembahasan.</p></a></div></section>\n' +
  '<section class="section" id="cara-beli"><h2>Cara beli akses</h2><p>Pembelian akan tersedia setelah portal dibuka.</p><ol><li>Bayar menggunakan QRIS.</li><li>Unggah bukti pembayaran untuk diverifikasi.</li><li>Gunakan kode yang dikirim ke email untuk masuk.</li></ol></section>\n' +
  '<section class="section"><h2>Pertanyaan umum</h2><details><summary>Bisakah saya mencoba secara gratis?</summary><p>Ya. Buka materi dan latihan contoh langsung dari halaman ini.</p></details></section>\n' +
  '</main>' + footer;
const board = '<main class="shell"><header class="page-intro"><h1>Dashboard belajar</h1><p>Pilih mata kuliah atau lanjutkan bacaan terakhirmu.</p></header>' +
  '<section class="section" id="continue-reading" hidden><h2>Lanjutkan bacaan</h2><a class="action primary" href="materi.html">Teorema Limit Pusat</a></section>' +
  '<section class="section"><h2>Mata kuliah</h2><div class="cards">' +
  courseNames.map(([color, name]) => '<article class="card" data-color="' + color + '"><h3>' + name + '</h3><p' + (color === 'teal' ? ' id="lesson-progress"' : '') + '>0 dari ' +
    (color === 'teal' ? '1 subbab selesai</p><progress aria-label="Progres Metode Statistika Parametrik" value="0" max="1"></progress><a href="materi.html">Buka materi</a><a href="latihan.html">Bank soal</a>' : '0 subbab selesai</p>') + '</article>').join('') + '</div></section></main>';
const bank = '<main class="shell"><header class="page-intro"><h1>Bank soal</h1><p>Pilih mata kuliah untuk berlatih.</p></header><div class="cards">' +
  courseNames.map(([color, name]) => '<article class="card" data-color="' + color + '"><h2>' + name + '</h2>' +
    (color === 'teal' ? '<p>' + count + ' soal tersedia</p><a href="latihan.html">Mulai latihan</a>' : '<p>0 soal tersedia</p>') + '</article>').join('') + '</div></main>';
for (const [file, title, contents] of [
  ['index', 'Ruang Statistika', home],
  ['belajar', 'Dashboard belajar | Ruang Statistika', board],
  ['bank', 'Bank soal | Ruang Statistika', bank],
  ['materi', 'Teorema Limit Pusat | Ruang Statistika', lesson],
  ['latihan', 'Latihan Teorema Limit Pusat | Ruang Statistika', exercises],
]) {
  writeFileSync('docs/preview/' + file + '.html', wrap(title, contents));
}

