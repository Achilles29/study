import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import {execFileSync} from 'node:child_process';
import puppeteer from '/tmp/finance2-studio-work/node_modules/puppeteer-core/lib/esm/puppeteer/puppeteer-core.js';
assert.equal(process.env.ENGLISH_COURSE_QA,'study_qa_monitor_sso039');
const base='http://127.0.0.1:8098',root='/www/wwwroot/study',out=root+'/docs/english-hack-v1/experience';
const fixture=mode=>JSON.parse(execFileSync('/www/server/php/84/bin/php',[root+'/scripts/english_hack/experience_fixture.php',mode],{encoding:'utf8'}));
const sql=q=>execFileSync('mysql',['--defaults-file=/etc/projectpintar/mariadb.cnf','--socket=/tmp/mysql-study.sock','-N','study_qa_monitor_sso039'],{input:q,encoding:'utf8'}).trim();
const browser=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',headless:true,args:['--no-sandbox']});let user;
const checks=[],errors=[];
async function login(page,username='monitor2',password='Monitor-QA-Only-2026!'){await page.goto(base+'/masuk');await page.type('#identity',username);await page.type('#password',password);await Promise.all([page.waitForNavigation(),page.click('form[action$="/masuk"] button[type=submit]')]);assert.ok(!page.url().endsWith('/masuk'));}
async function visit(page,path){const r=await page.goto(base+path);if(r)assert.equal(r.status(),200,path);const text=await page.$eval('body',e=>e.innerText);assert.ok(!/Severity:|Fatal error|Database Error|A PHP Error/.test(text),path);assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Horizontal overflow '+path);return text;}
async function pictures(page){await page.$$eval('.ec-learner img',imgs=>Promise.all(imgs.filter(i=>i.getBoundingClientRect().width>0).map(async i=>{if(i.loading==='lazy')i.loading='eager';await i.decode();})));}
try{
 const p=await browser.newPage();p.on('pageerror',e=>errors.push(String(e)));await login(p);
 const routes=['/belajar/kelas-inggris','/belajar/kelas-inggris?level=a2','/belajar/kelas-inggris?level=c2','/belajar/kelas-inggris/unit/F01','/belajar/kelas-inggris/unit/A201','/belajar/kelas-inggris/unit/B105','/belajar/kelas-inggris/unit/C208','/belajar/kelas-inggris/pendamping?jenis=quest','/belajar/kelas-inggris/riwayat','/belajar/kelas-inggris/tugas/writing/F01','/belajar/kelas-inggris/tugas/speaking/F01','/belajar/kelas-inggris/tugas/capstone/foundation'];
 for(const width of [1440,1024,768,390,320]){
  await p.setViewport({width,height:1000});
  for(const path of routes){await visit(p,path);await pictures(p);checks.push({width,path});}
  await visit(p,'/belajar/kelas-inggris/unit/A201');
  for(const [i,key] of ['konsep','dengarkan','latihan','terapkan'].entries()){
   await p.click('.ec-steps a[href="#'+key+'"]');await p.waitForFunction(()=>{const nav=document.querySelector('.ec-steps').getBoundingClientRect(),header=document.querySelector('.site-header-member').getBoundingClientRect();return nav.top>=header.bottom-2&&nav.top<innerHeight-30;},{timeout:5000});assert.equal(await p.$$eval('[data-lesson-step]',es=>es.filter(e=>!e.hidden).length),1);assert.equal(await p.$eval('.ec-steps a[aria-current=step]',e=>e.hash),'#'+key);assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
   if(i===1){assert.ok(await p.$eval('#dengarkan audio',e=>e.controls));assert.equal(await p.$eval('#dengarkan audio',e=>e.getAttribute('preload')),'none');}
  }
  await p.click('[data-ec-prev]');assert.equal(new URL(p.url()).hash,'#latihan');await p.goBack();assert.equal(await p.$eval('.ec-steps a[aria-current=step]',e=>e.hash),'#terapkan');
  await visit(p,'/belajar/kelas-inggris/unit/A201#konsep');await p.click('[data-ec-text="larger"]');await p.click('[data-ec-text="larger"]');assert.equal(await p.$eval('.eh-reading-block p',e=>getComputedStyle(e).fontSize),'22px');assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
  await p.reload();assert.equal(await p.$eval('.eh-reading-block p',e=>getComputedStyle(e).fontSize),'22px');await p.click('[data-ec-text="smaller"]');await p.click('[data-ec-text="smaller"]');assert.equal(await p.$eval('.eh-reading-block p',e=>getComputedStyle(e).fontSize),'18px');
  await p.focus('.ec-steps a[href="#dengarkan"]');await p.keyboard.press('Enter');assert.equal(await p.$eval('.ec-steps a[aria-current=step]',e=>e.hash),'#dengarkan');
 }
 // Maskot motion can be paused and respects the device setting.
 await visit(p,'/belajar/kelas-inggris');assert.equal(await p.$eval('.ec-welcome-art img',e=>getComputedStyle(e).animationName),'ec-gentle-float');await p.click('[data-ec-motion]');assert.equal(await p.$eval('.ec-welcome-art img',e=>getComputedStyle(e).animationName),'none');await p.reload();assert.equal(await p.$eval('[data-ec-motion]',e=>e.getAttribute('aria-pressed')),'false');await p.click('[data-ec-motion]');
 await p.emulateMediaFeatures([{name:'prefers-reduced-motion',value:'reduce'}]);await p.waitForFunction(()=>document.querySelector('[data-ec-motion]').disabled);assert.equal(await p.$eval('.ec-welcome-art img',e=>getComputedStyle(e).animationName),'none');await p.emulateMediaFeatures([{name:'prefers-reduced-motion',value:'no-preference'}]);
 // No-JavaScript mode keeps every section and form available.
 const nojs=await browser.newPage();await nojs.setJavaScriptEnabled(false);await nojs.goto(base+'/belajar/kelas-inggris/unit/A201');assert.equal(await nojs.$$eval('[data-lesson-step]',es=>es.filter(e=>getComputedStyle(e).display!=='none').length),4);assert.ok(await nojs.$eval('[data-ec-motion]',e=>e.hidden));assert.equal(await nojs.$$eval('form[action*="/mulai/"]',es=>es.length),2);await nojs.close();
 // Readable contrast for formulas, corrections, labels, audio heading and primary action.
 await visit(p,'/belajar/kelas-inggris/unit/A201');
 const contrast=await p.evaluate(()=>{
  const rgb=s=>(s.match(/[\d.]+/g)||[]).map(Number);const lum=c=>c.slice(0,3).map(n=>{n/=255;return n<=.04045?n/12.92:((n+.055)/1.055)**2.4}).reduce((s,v,i)=>s+v*[.2126,.7152,.0722][i],0);
  return ['.eh-reading-block p','.eh-key','.eh-pattern strong','.eh-pattern-label','.eh-wrong','.eh-correct','#dengarkan h2','.ec-primary'].map(sel=>{const e=document.querySelector(sel);let b=e,color;while(b){color=rgb(getComputedStyle(b).backgroundColor);if(color.length===3||color[3]>0)break;b=b.parentElement;}const a=lum(rgb(getComputedStyle(e).color)),bg=lum(color);return {selector:sel,ratio:(Math.max(a,bg)+.05)/(Math.min(a,bg)+.05)};});
 });for(const c of contrast)assert.ok(c.ratio>=4.5,c.selector+' contrast '+c.ratio);
 // Real form lifecycle on a disposable learner in the QA database.
 user=fixture('create');const ctx=await browser.createBrowserContext(),learner=await ctx.newPage();learner.on('pageerror',e=>errors.push(String(e)));await login(learner,user.username,user.password);await visit(learner,'/belajar/kelas-inggris/unit/F01#dengarkan');
 await Promise.all([learner.waitForNavigation(),learner.click('form[action$="/unit/F01"] button')]);assert.equal(new URL(learner.url()).hash,'#latihan');assert.equal(await learner.$eval('.ec-steps a[aria-current=step]',e=>e.hash),'#latihan');assert.equal(sql(`SELECT COUNT(*) FROM st_english_progress WHERE learner_user_id=${user.id} AND unit_id='F01' AND studied_at IS NOT NULL`),'1');
 await Promise.all([learner.waitForNavigation(),learner.click('form[action$="/mulai/practice/F01"] button')]);const runId=Number(learner.url().split('/').at(-1));assert.ok(runId>0);const snap=JSON.parse(sql('SELECT snapshot_json FROM st_english_attempts WHERE id='+runId));assert.equal(await learner.$eval('[data-ec-answer-status]',e=>e.textContent),'0 dari 6 soal terisi. Jawaban belum dikirim.');
 for(const q of snap.questions){const name='answers['+q.id+']';if(q.type==='choice')await learner.click(`input[name="${name}"][value="${q.answer_index}"]`);else await learner.type(`input[name="${name}"]`,q.answers[0]);}
 assert.equal(await learner.$eval('[data-ec-answer-status]',e=>e.textContent),'6 dari 6 soal terisi. Jawaban belum dikirim.');
 await Promise.all([learner.waitForNavigation(),learner.click('.ec-answer-form button[type=submit]')]);assert.ok((await learner.$eval('.ec-result',e=>e.innerText)).includes('100%'));assert.equal(sql(`SELECT score FROM st_english_attempts WHERE id=${runId}`),'100.00');
 for(const width of [1440,390]){await learner.setViewport({width,height:1000});await learner.screenshot({path:`${out}/result-${width}.png`,fullPage:true});}
 await visit(learner,'/belajar/kelas-inggris/tugas/writing/F01');await learner.type('#response_text','This is a fictional learning example. I can spell CAT and BAT. The first sound is different. I will practise both words again.');assert.ok((await learner.$eval('#ec-word-count',e=>e.textContent)).includes('kata'));await Promise.all([learner.waitForNavigation(),learner.click('.ec-answer-form button[type=submit]')]);assert.ok(learner.url().includes('/karya/'));assert.ok((await learner.$eval('body',e=>e.innerText)).includes('Menunggu penilaian'));await ctx.close();
 // Record the presentation after interactions, using normal reading size and reduced motion for stable images.
 await p.emulateMediaFeatures([{name:'prefers-reduced-motion',value:'reduce'}]);
 for(const width of [1440,390]){await p.setViewport({width,height:1000});for(const [name,path] of [['home','/belajar/kelas-inggris'],['unit','/belajar/kelas-inggris/unit/A201'],['audio','/belajar/kelas-inggris/unit/A201#dengarkan'],['practice','/belajar/kelas-inggris/unit/A201#latihan'],['tasks','/belajar/kelas-inggris/unit/A201#terapkan'],['companions','/belajar/kelas-inggris/pendamping?jenis=quest&topik=past'],['progress','/belajar/kelas-inggris/riwayat']]){await visit(p,path);await pictures(p);await p.evaluate(()=>{document.activeElement?.blur();window.scrollTo({top:0,behavior:'instant'});});await p.screenshot({path:`${out}/${name}-${width}.png`,fullPage:true});}}
 assert.deepEqual(errors,[]);await fs.writeFile(out+'/validation.json',JSON.stringify({date:'2026-11-01',responsive:checks,stepsKeyboardAndHistory:true,stickyHeaderClearance:true,readingSizes:[18,20,22],motionToggleAndReducedMotion:true,noJavaScriptFallback:true,contrast,realStudyPracticeAndWritingSubmit:true,assetsLoaded:true,noBrowserErrors:true},null,2));console.log('PASS 60 responsive pages, four-step flow, keyboard/back navigation, reading controls, reduced motion, no-JS fallback, contrast, live QA study/practice/writing submission.');
}finally{await browser.close();if(user)console.log(execFileSync('/www/server/php/84/bin/php',[root+'/scripts/english_hack/experience_fixture.php','clean',String(user.id)],{encoding:'utf8'}));}
