const fs = require('fs');
const s = fs.readFileSync('Mulai_Dari_Nol.html','utf8');
const js = s.match(/<script>([\s\S]*?)<\/script>/)[1];
new Function(js);
const data = JSON.parse(js.match(/const lessons=([\s\S]*?);\s*const key/)[1]);
if(data.length !== 15 || data.some(x => !x.opts[x.answer] || x.steps.length !== 4)) throw Error('Invalid lesson');
const href = s.match(/href="([^"]+)"/)[1];
if(!fs.existsSync(href)) throw Error('Missing reference');
console.log('PASS: JavaScript syntax, 15 lessons, answer indices, worked steps, local reference');
