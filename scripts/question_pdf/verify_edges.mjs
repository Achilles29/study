import puppeteer from '/tmp/finance2-studio-work/node_modules/puppeteer-core/lib/esm/puppeteer/puppeteer-core.js';
import fs from 'node:fs';import assert from 'node:assert/strict';
const f=JSON.parse(fs.readFileSync('/tmp/study-pdf-qa.json'));const base='http://127.0.0.1:8098';
const browser=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',headless:true,args:['--no-sandbox']});const errors=[];
async function login(p,u,pw){await p.goto(base+'/masuk');await p.type('#identity',u);await p.type('#password',pw);await Promise.all([p.waitForNavigation(),p.click('form[action$="/masuk"] button[type=submit]')]);}
async function visit(p,path){const r=await p.goto(base+path,{waitUntil:'networkidle0'});assert(r.status()<400,path);assert(!/A PHP Error|Severity:|Fatal error/.test(await p.$eval('body',e=>e.innerText)));}
try{
const a=await browser.newPage();a.on('pageerror',e=>errors.push(String(e)));await login(a,'monitor1','Monitor-QA-Only-2026!');
for(const width of [1440,390,320]){await a.setViewport({width,height:900});for(const path of ['/kelola/bank-soal?jenis=essay','/kelola/kursus/'+f.course_id+'/soal?edit='+f.course_edit_question]){await visit(a,path);if(await a.evaluate(()=>document.body.scrollWidth>innerWidth+1)){console.log('OVERFLOW',width,path,await a.evaluate(()=>[...document.querySelectorAll('body *')].filter(e=>e.getBoundingClientRect().right>innerWidth+2).slice(-12).map(e=>({tag:e.tagName,cls:e.className,w:e.getBoundingClientRect().width,text:e.textContent.slice(0,65)}))));await a.screenshot({path:'/tmp/pdf-overflow.png'});throw new Error('overflow');}}}
await a.select('#course-question-type','essay');await a.type('#course-answer-key','4, karena dua kelompok berisi dua.');assert.equal(await a.$eval('#correct',e=>e.required),false);assert.equal(await a.$eval('#course-answer-key',e=>e.required),true);
// This question has not been attempted; the referenced essay remains immutable.
await Promise.all([a.waitForNavigation(),a.click('form[action*="/soal"] button[type=submit]:not([aria-label])')]);assert((await a.$eval('body',e=>e.innerText)).includes('4, karena dua kelompok berisi dua.'));
const ctx=await browser.createBrowserContext();const p=await ctx.newPage();p.on('pageerror',e=>errors.push(String(e)));await login(p,f.username,'Pdf-QA-Only-2026!');
await visit(p,'/latihan/mandiri');await p.select('#grade_id','3');const options=await p.$$eval('#subject_id option',es=>es.map(e=>({v:e.value,t:e.textContent})));await p.select('#subject_id',options.find(e=>e.t==='Matematika').v);await p.select('#question_kind','essay');assert.equal(await p.$eval('#count',e=>e.max),'2');assert((await p.$eval('#count-help',e=>e.textContent)).includes('2 soal'));
const denied=await p.goto(base+'/kelola/penilaian-uraian/'+f.attempts[0]);assert([403,404].includes(denied.status()),'Learner cannot open admin review');
assert.deepEqual(errors,[]);console.log('PASS bank kind filter, responsive course editor, HTTP essay authoring, availability count and admin authorization');
}finally{await browser.close();}
