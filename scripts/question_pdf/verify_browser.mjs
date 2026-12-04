import puppeteer from '/tmp/finance2-studio-work/node_modules/puppeteer-core/lib/esm/puppeteer/puppeteer-core.js';
import fs from 'node:fs';
import assert from 'node:assert/strict';
const fixture=JSON.parse(fs.readFileSync('/tmp/study-pdf-qa.json'));const base='http://127.0.0.1:8098';const errors=[];const checks=[];
const browser=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',headless:true,args:['--no-sandbox']});
async function login(p,user,pass){await p.goto(base+'/masuk');await p.type('#identity',user);await p.type('#password',pass);await Promise.all([p.waitForNavigation(),p.click('form[action$="/masuk"] button[type=submit]')]);assert(!p.url().endsWith('/masuk'),'login');}
async function visit(p,path){let r=await p.goto(base+path,{waitUntil:'networkidle0'});assert(r.status()<400,path+' HTTP '+r.status());assert(!/A PHP Error|Severity:|Fatal error/.test(await p.$eval('body',e=>e.innerText)),path+' PHP error');}
try{
const a=await browser.newPage();a.on('pageerror',e=>errors.push(String(e)));await login(a,'monitor1','Monitor-QA-Only-2026!');
for(const width of [1440,390,320]){
 await a.setViewport({width,height:900});
 for(const path of ['/kelola/bank-soal/impor','/kelola/bank-soal/'+fixture.questions[30],'/kelola/simulasi-ujian/'+fixture.browser_exam+'?langkah=pengaturan','/kelola/penilaian-uraian','/kelola/penilaian-uraian/'+fixture.attempts[0]]){
  await visit(a,path);const over=await a.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1);assert(!over,'overflow '+width+' '+path);checks.push({width,path});
 }
}
await a.setViewport({width:1440,height:1000});await visit(a,'/kelola/bank-soal/impor');
const download=await a.evaluate(async()=>{const r=await fetch('/kelola/bank-soal/template/pdf');const b=new Uint8Array(await r.arrayBuffer());return {status:r.status,type:r.headers.get('content-type'),size:b.length,magic:new TextDecoder().decode(b.slice(0,5))};});assert.equal(download.magic,'%PDF-');assert.equal(download.size,129441);
await a.select('[name=mapel]','matematika');await a.select('[name=kelas]','sd_1');await a.type('[name=source_note]','QA PDF sample supplied by owner');await (await a.$('#document')).uploadFile('/www/wwwroot/study/docs/source/MTK.pdf');
await Promise.all([a.waitForNavigation({waitUntil:'networkidle0'}),a.click('form[action*="/kelola/bank-soal/impor"] button[type=submit]')]);assert(/\/impor\/[a-f0-9]{64}/.test(a.url()),'upload redirects to preview '+a.url());
fixture.upload_tokens=[...(fixture.upload_tokens||[]),...(fixture.upload_token?[fixture.upload_token]:[])];fixture.upload_token=a.url().split('/').pop();fs.writeFileSync('/tmp/study-pdf-qa.json',JSON.stringify(fixture));
await a.$$eval('img[src*="/impor/"]',els=>Promise.all(els.map(async e=>{e.loading='eager';await e.decode();})));const imgs=await a.$$eval('img[src*="/impor/"]',els=>els.map(e=>({ok:e.complete&&e.naturalWidth>0,src:e.src})));assert(imgs.length>=2&&imgs.every(i=>i.ok),'PDF images load in preview');
await a.screenshot({path:'/tmp/pdf-import-preview.png',fullPage:false});await visit(a,'/kelola/bank-soal/impor/'+fixture.upload_token+'?halaman=2');const text=await a.$eval('body',e=>e.innerText);assert(text.includes('Mula-mula 6 stiker'),'Essay reference in preview');
const ctx=await browser.createBrowserContext();const p=await ctx.newPage();p.on('pageerror',e=>errors.push(String(e)));await login(p,fixture.username,'Pdf-QA-Only-2026!');
for(const width of [1440,390,320]){await p.setViewport({width,height:900});for(const path of ['/latihan/mandiri','/latihan/percobaan/'+fixture.browser_attempt,'/latihan/percobaan/'+fixture.attempts[0],'/latihan/percobaan/'+fixture.attempts[0]+'/pembahasan']){await visit(p,path);assert(!(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1)),'learner overflow '+width+path);checks.push({width,path});}}
await visit(p,'/latihan/percobaan/'+fixture.browser_attempt);assert.equal(await p.$$eval('[data-essay-answer]',e=>e.length),2);await p.type('[data-essay-answer]','Jawaban QA <script> aman & tersimpan.');await new Promise(r=>setTimeout(r,1800));await p.reload({waitUntil:'networkidle0'});assert((await p.$eval('[data-essay-answer]',e=>e.value)).includes('<script>'),'Autosave/reload text');assert.equal(await p.$$eval('input[type=radio]',e=>e.length),0);
await p.screenshot({path:'/tmp/pdf-essay-mobile.png',fullPage:false});
// Native submission with JS disabled also accepts essays and reaches pending state.
await p.setJavaScriptEnabled(false);await p.reload();await (await p.$$('[data-essay-answer]'))[1].type('Jawaban kedua untuk diperiksa.');await Promise.all([p.waitForNavigation(),p.click('button[name=action][value=finish]')]);assert((await p.$eval('body',e=>e.innerText)).includes('menunggu penilaian'),'Pending state');assert.equal(await p.$$eval('[data-essay-answer]',e=>e.length),0);
await p.setJavaScriptEnabled(true);await visit(a,'/kelola/penilaian-uraian/'+fixture.browser_attempt);await a.$$eval('input[name^="scores"]',els=>els.forEach(e=>e.value='75'));await a.$$eval('textarea[name^="feedback"]',els=>els.forEach(e=>e.value='Jelaskan langkah penyelesaiannya.'));await Promise.all([a.waitForNavigation(),a.click('form[action*="/kelola/penilaian-uraian/"] button[type=submit]')]);assert((await a.$eval('body',e=>e.innerText)).includes('Selesai dinilai'));
await visit(p,'/latihan/percobaan/'+fixture.browser_attempt);assert((await p.$eval('body',e=>e.innerText)).includes('75,00'));assert((await p.$eval('body',e=>e.innerText)).includes('Rata-rata nilai seluruh soal'));
assert.deepEqual(errors,[]);fs.writeFileSync('/tmp/pdf-browser-validation.json',JSON.stringify({checks,download,errors,passed:true},null,2));console.log('PASS',checks.length,'responsive routes, PDF upload/preview/images/download, essay autosave, no-JS finish, manual review and weighted result');
}finally{await browser.close();}
