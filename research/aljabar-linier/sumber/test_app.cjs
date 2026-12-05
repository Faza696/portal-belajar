// DOM simulation for application logic; this is not a browser-layout test.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const source=fs.readFileSync('Aljabar_Linier_FINAL.html','utf8');
const data=JSON.parse(source.match(/<script id="course-data" type="application\/json">([\s\S]*?)<\/script>/)[1]);
const decode=s=>s.replace(/&quot;/g,'"').replace(/&#39;/g,"'").replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&amp;/g,'&');
class El{
 constructor(tag='div',attrs={},parent=null){this.tag=tag;this.attrs=attrs;this.parent=parent;this.children=[];this._text='';this._value=attrs.value;this._hidden='hidden'in attrs;this.dataset=new Proxy({},{get:(_,k)=>this.attrs['data-'+String(k).replace(/[A-Z]/g,c=>'-'+c.toLowerCase())]});this.classList={contains:c=>(this.attrs.class||'').split(' ').includes(c),add:c=>{this.attrs.class=[...(new Set((this.attrs.class||'').split(' ').concat(c)))].join(' ')},remove:c=>{this.attrs.class=(this.attrs.class||'').split(' ').filter(x=>x!==c).join(' ')},toggle:c=>{let on=!this.classList.contains(c);on?this.classList.add(c):this.classList.remove(c);return on}}}
 set innerHTML(html){this.children=parse(html,this);this._html=html}get innerHTML(){return this._html||''}
 set textContent(s){this._text=String(s);this.children=[]}get textContent(){return this._text+this.children.map(c=>c.textContent).join('')}
 get id(){return this.attrs.id}get value(){if(this._value!==undefined)return this._value;if(this.tag==='select'){let o=this.querySelectorAll('option');return(o.find(x=>'selected'in x.attrs)||o[0])?.attrs.value||''}return ''}set value(v){this._value=String(v)}
 get hidden(){return this._hidden}set hidden(v){this._hidden=!!v}get className(){return this.attrs.class||''}set className(v){this.attrs.class=v}get open(){return 'open'in this.attrs}set open(v){v?this.attrs.open='':delete this.attrs.open}
 get elements(){let o={};this.querySelectorAll('input').forEach(x=>o[x.attrs.name]=x);return o}
 setAttribute(k,v){this.attrs[k]=String(v)}removeAttribute(k){delete this.attrs[k]}hasAttribute(k){return k in this.attrs}getAttribute(k){return this.attrs[k]??null}
 matches(q){return q.split(',').some(sel=>{sel=sel.trim();if(sel==='details:not([open])')return this.tag==='details'&&!this.open;if(sel[0]==='.')return this.classList.contains(sel.slice(1));if(sel[0]==='#')return this.id===sel.slice(1);let m=sel.match(/^\[([^=\]]+)(?:="([^"]*)")?\]$/);if(m)return this.hasAttribute(m[1])&&(m[2]===undefined||this.attrs[m[1]]===m[2]);return this.tag===sel})}
 closest(q){for(let p=this;p;p=p.parent)if(p.matches(q))return p;return null}
 querySelectorAll(q){let out=[];for(let c of this.children){if(c.matches(q))out.push(c);out.push(...c.querySelectorAll(q))}return out}
 focus(){}scrollIntoView(){}appendChild(c){c.parent=this;this.children.push(c)}remove(){this.parent.children=this.parent.children.filter(x=>x!==this)}click(){dispatch('click',this)}
}
function parse(html,parent){let root=new El('fragment',{},parent),stack=[root],tokens=html.match(/<!--[\s\S]*?-->|<[^>]+>|[^<]+/g)||[];for(let token of tokens){if(token.startsWith('<!--')||token.startsWith('<!'))continue;if(token.startsWith('</')){let tag=token.slice(2,-1).trim();let k=stack.length-1;while(k>0&&stack[k].tag!==tag)k--;if(k>0)stack.length=k;continue}if(token[0]==='<'){let tag=token.match(/^<([\w-]+)/)?.[1];if(!tag)continue;let attrs={};let rest=token.slice(tag.length+1,-1);for(let m of rest.matchAll(/([\w:-]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+)))?/g))attrs[m[1]]=decode(m[2]??m[3]??m[4]??'');let el=new El(tag,attrs,stack.at(-1));stack.at(-1).children.push(el);if(!['input','br','hr','meta','link','img'].includes(tag)&&!token.endsWith('/>'))stack.push(el)}else stack.at(-1)._text+=decode(token)}root.children.forEach(x=>x.parent=parent);return root.children}
const body=new El('body');body.innerHTML=source.split('<body>')[1].split('<script id="course-data"')[0];const cd=new El('script',{id:'course-data'});cd.textContent=JSON.stringify(data);body.appendChild(cd);
const listeners={},winListeners={},storage=new Map();const document={body,createElement:t=>new El(t),getElementById:id=>body.querySelectorAll('#'+id)[0]||null,querySelectorAll:q=>body.querySelectorAll(q),addEventListener:(k,fn)=>(listeners[k]??=[]).push(fn)};
const navigation=[];
const ctx=vm.createContext({document,window:{addEventListener:(k,fn)=>(winListeners[k]??=[]).push(fn),scrollTo(){},print(){}},localStorage:{getItem:k=>storage.get(k)||null,setItem:(k,v)=>storage.set(k,v)},location:{hash:''},history:{pushState(a,b,hash){navigation.push(hash);ctx.location.hash=hash}},setTimeout:()=>1,clearTimeout(){},confirm:()=>true,URL:{createObjectURL:()=>'',revokeObjectURL(){}},Blob,console});
vm.runInContext(fs.readFileSync('final_app.js','utf8'),ctx);
const run=s=>vm.runInContext(s,ctx),el=id=>document.getElementById(id);let tests=0;
function check(v,msg){assert(v,msg);tests++}
function dispatch(type,target){for(let fn of listeners[type]||[])fn({target,preventDefault(){}})}
for(let route of ['home','curriculum','labs','practice','glossary','sources','notes']){run(`go('${route}')`);check(el('main').innerHTML.length>200,route+' renders');check(!!el('page-title'),route+' heading');}
for(let i=0;i<data.course.length;i++){
 run(`go('chapter',${i})`);check(el('main').innerHTML.includes(data.course[i].title),'chapter title '+i);check(!!el('chapter-note'),'notes '+i);
 check(body.querySelectorAll('.symbol-guide').length===1,'one symbol guide per chapter '+i);
 check(body.querySelectorAll('.hints').length===2,'separate hints for numeric and written exercise '+i);
 check(body.querySelectorAll('.hints').every(x=>!x.open),'hints stay closed until requested '+i);
 let option=body.querySelectorAll(`[data-quiz="${i}"]`)[data.course[i].answer];dispatch('click',option);check(run(`state.answers['${i}q'].correct`),'quiz correct '+i);
 let form=body.querySelectorAll(`[data-numeric="${i}"]`)[0];form.elements.answer.value=data.course[i].numeric.answer;dispatch('submit',form);check(run(`state.answers['${i}n'].correct`),'numeric correct '+i);
 let bad=body.querySelectorAll(`[data-quiz="${i}"]`)[(data.course[i].answer+1)%data.course[i].opts.length];dispatch('click',bad);check(!run(`state.answers['${i}q'].correct`),'wrong answer '+i);
 form.elements.answer.value='1/0';dispatch('submit',form);check(el('feedback-n-'+i).textContent.includes('penyebut')||el('feedback-n-'+i).textContent.includes('Penyebut'),'zero denominator rejected');
 el('chapter-note').value='<script>alert(1)</script>';dispatch('input',el('chapter-note'));check(run(`state.notes[${i}]`)==='<script>alert(1)</script>','note stored');
 dispatch('click',body.querySelectorAll(`[data-done="${i}"]`)[0]);check(run(`state.done.includes(${i})`),'mark complete');
}
run("go('notes')");check(el('main').innerHTML.includes('&lt;script&gt;'),'notes escaped');
check(run("equalNumber('−0,5','-1/2')"),'unicode negative decimal');check(run("equalNumber('10/12','5/6')"),'equivalent fraction');check(!run("equalNumber('0.333','1/3')"),'no rounded equality');check(!run("rational('2+2')"),'expressions rejected');check(!run("rational('Infinity')"),'nonfinite rejected');check(!run("rational('')"),'empty rejected');check(run('validBackup(state)'),'current backup valid');check(!run("validBackup({current:99,done:[],notes:{},answers:{}})"),'malformed backup rejected');
run("go('labs')");for(let i=0;i<data.presets.length;i++)for(let mode of ['strict']){run(`labIndex=${i};labMode='${mode}';labStep=0;renderOBE()`);check(el('obe-prev').disabled,'first step protected');run(`labStep=presets[labIndex][labMode].steps.length-1;renderOBE()`);check(el('obe-next').disabled,'last step protected');check(el('obe-frame').textContent.includes(data.presets[i].meaning),'meaning rendered')}
for(let mode of ['free','dependent'])for(let a of [-2,0,2])for(let b of [-2,0,2]){el('vector-mode').value=mode;el('vector-a').value=a;el('vector-b').value=b;run('drawVectors()');check(!el('vector-plot').innerHTML.includes('NaN'),'finite vector geometry')}
run("go('glossary')");el('term-search').value='zzzz';dispatch('input',el('term-search'));check(!el('term-empty').hidden,'empty glossary result');
run("search('eigen')");check(!el('search-results').hidden&&el('search-results').innerHTML.includes('eigen'),'search finds eigen');
run("go('practice')");check(body.querySelectorAll('[data-numeric]').length===22,'all numeric practice forms');
run("go('chapter',0)");const closed=el('main').querySelectorAll('details:not([open])').length;winListeners.beforeprint[0]();check(el('main').querySelectorAll('details:not([open])').length===0,'print opens answers');winListeners.afterprint[0]();check(el('main').querySelectorAll('details:not([open])').length===closed,'print restores disclosures');
// Regressions: navigation, retry feedback, prerequisites, and restoration.
run("go('chapter',7)");
check(navigation.at(-1)==='#bab-8','chapter navigation creates history entry');
ctx.location.hash='#bab-4';winListeners.popstate[0]();
check(run("route==='chapter'&&chapter===3&&state.current===3"),'back/forward restores chapter and resume point');
ctx.location.hash='#unknown';winListeners.hashchange[0]();
check(run("route==='home'"),'invalid route returns home');
run("state.done=[];go('chapter',8);go('home')");
check(body.querySelectorAll('[data-chapter="8"]').length>0,'resume keeps last chapter even without completion marks');
run("go('chapter',0)");
let retryForm=body.querySelectorAll('[data-numeric="0"]')[0];retryForm.elements.answer.value='999';dispatch('submit',retryForm);
check(el('feedback-n-0').textContent.includes(data.course[0].numeric.hints[0]),'incorrect answer provides first hint');
check(!el('feedback-n-0').textContent.includes(data.course[0].numeric.explain),'incorrect answer does not reveal full solution');
run('render()');check(!el('feedback-n-0').textContent.includes(data.course[0].numeric.explain),'retry feedback remains hidden after revisiting');
check(!run("validBackup({current:0,done:[],notes:[],answers:{}})"),'array masquerading as notes rejected');
check(!run("validBackup({current:0,done:[],notes:{'00':'x'},answers:{}})"),'ambiguous note keys rejected');
for(let i=0;i<data.course.length;i++){
 run(`go('chapter',${i})`);
 check(el('main').textContent.includes(data.course[i].readiness),'chapter-specific readiness '+i);
 for(let id of data.course[i].prereq){let n=data.course.findIndex(c=>c.id===id);check(n>=0&&n<i&&body.querySelectorAll(`[data-chapter="${n}"]`).length>0,'prerequisite points backwards '+i+' '+id)}
}
run("go('chapter',21)");
check(el('numeric-label-21').querySelectorAll('.matrix').length===1,'last numeric question supplies a readable matrix');
check(!el('numeric-label-21').textContent.includes('[['),'question does not expose matrix serialization');
run("search('lambda')");
check(!el('search-results').hidden&&el('search-results').innerHTML.includes('data-chapter'),'search finds spoken symbol names');
run("go('homework')");
check(body.querySelectorAll('.copy-answer').length===3,'three separate copy-ready answers');
check(body.querySelectorAll('.copy-answer').every(x=>x.open),'copy-ready answers visible by default');
check(el('main').innerHTML.includes('PR_Siap_Salin.pdf'),'dedicated copy PDF is linked');
check(body.querySelectorAll('.homework-item').length===8,'three new and five previous homework items available');
check(el('main').textContent.includes('belum yakin'),'uncertain PR3 instruction is visible');
check(body.querySelectorAll('.matrix').length>90,'all homework row-operation matrices rendered');
winListeners.beforeprint[0]();check(el('main').querySelectorAll('details:not([open])').length===0,'homework printing reveals every proof and step');winListeners.afterprint[0]();
ctx.location.hash='#homework';winListeners.hashchange[0]();check(run("route==='homework'"),'homework deep link');
for(let i=0;i<data.course.length;i++){run(`go('chapter',${i})`);check(body.querySelectorAll('.full-lesson').length===1,'full explanation appears without extra navigation '+i)}
for(let i=0;i<data.course.length;i++){
 run(`go('chapter',${i})`);
 const lesson=body.querySelectorAll('.full-lesson')[0];
 check(lesson.querySelectorAll('.lesson-part').length===data.course[i].guidedCount,'all guided sections visible '+i);
 check(lesson.textContent.includes(data.course[i].walkthrough[0].title),'concrete opening visible '+i);
 check(el('main').textContent.includes(data.course[i].helpQuestion)&&el('main').textContent.includes(data.course[i].helpAnswer.split('[[')[0]),'help answer available on same chapter '+i);
 check(body.querySelectorAll('.extra-lesson').length===1&&!body.querySelectorAll('.extra-lesson')[0].open,'advanced explanation separated '+i);
}
run("search('baris nol selalu')");check(el('search-results').textContent.includes('Bab 7'),'search includes help questions');
const restoreCtx=vm.createContext({...ctx,localStorage:{getItem:()=>JSON.stringify({current:0,done:[],notes:{},answers:{'0n':{value:'1/0',correct:true},'1n':{value:'999',correct:true}}}),setItem(){}}});
vm.runInContext(fs.readFileSync('final_app.js','utf8'),restoreCtx);
check(vm.runInContext("!state.answers['0n']",restoreCtx),'invalid stored fractions discarded');
check(vm.runInContext("state.answers['1n'].correct===false",restoreCtx),'stored answer is checked again rather than trusting old score');
check(vm.runInContext('validBackup(state)',restoreCtx),'restored state can be exported and imported again');
// No actual user's browser storage has been touched.
console.log(`PASS ${tests} application-logic assertions (DOM simulation, not a visual browser test).`);
fs.writeFileSync('verifikasi/hasil_aplikasi.json',JSON.stringify({assertions:tests,method:'DOM simulation, not visual browser test'}));
