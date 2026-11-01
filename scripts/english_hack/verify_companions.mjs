import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import puppeteer from '/tmp/finance2-studio-work/node_modules/puppeteer-core/lib/esm/puppeteer/puppeteer-core.js';
assert.equal(process.env.ENGLISH_COURSE_QA,'study_qa_monitor_sso039');
const base='http://127.0.0.1:8098',out='/www/wwwroot/study/docs/english-hack-v1/companions';
const browser=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',headless:true,args:['--no-sandbox']});
try{
 const p=await browser.newPage(),errors=[];p.on('pageerror',e=>errors.push(String(e)));
 const anon=await p.goto(base+'/belajar/kelas-inggris/pendamping');assert.ok(p.url().includes('/masuk'));
 await p.type('#identity','monitor2');await p.type('#password','Monitor-QA-Only-2026!');await Promise.all([p.waitForNavigation(),p.click('form[action$="/masuk"] button[type=submit]')]);
 const paths=['/belajar/arena','/belajar/kelas-inggris','/belajar/kelas-inggris/pendamping','/belajar/kelas-inggris/unit/A201','/belajar/arena/game/english-quest','/belajar/arena/game/kelas-inggris?versi=lama','/belajar/kelas-inggris/riwayat','/belajar/arena/riwayat','/belajar/arena/pilih/quest-lost-library','/belajar/arena/pilih/inggris-hello-english-grammar'];
 const checks=[];
 for(const width of [1440,768,390,320]){
  await p.setViewport({width,height:1000});
  for(const path of paths){const r=await p.goto(base+path);assert.equal(r.status(),200,path);const body=await p.$eval('body',e=>e.innerText);assert.ok(!/Severity:|Fatal error|A PHP Error|Database Error/.test(body),path+body.slice(-500));assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow '+width+' '+path);checks.push({width,path,status:r.status()});}
 }
 await p.goto(base+'/belajar/arena');assert.equal(await p.$eval('[data-arena-game="english"] h2',e=>e.textContent),'English Hack');assert.ok((await p.$eval('[data-arena-game="english"]',e=>e.textContent)).includes('Buka kelas utama'));
 await p.goto(base+'/belajar/kelas-inggris/pendamping');assert.equal(await p.$$eval('[data-companion]',e=>e.length),39);
 await p.select('select[name="jenis"]','quest');await p.select('select[name="topik"]','past');await Promise.all([p.waitForNavigation(),p.click('.ec-companion-filters button')]);assert.equal(await p.$$eval('[data-companion]',e=>e.length),6);assert.ok((await p.$eval('body',e=>e.innerText)).includes('Night at the Haunted Museum'));
 await p.goto(base+'/belajar/kelas-inggris/pendamping?level=c2');assert.ok((await p.$eval('body',e=>e.innerText)).includes('Belum ada pendamping'));assert.equal(await p.$$eval('[data-companion]',e=>e.length),0);
 await p.goto(base+'/belajar/kelas-inggris/unit/A201');await p.click('#pendamping > details > summary');assert.ok((await p.$eval('#pendamping',e=>e.innerText)).includes('Night at the Haunted Museum'));assert.ok((await p.$eval('#pendamping',e=>e.innerText)).includes('Selesaikan aktivitas prasyarat'));
 await p.goto(base+'/belajar/arena/game/english-quest?topik=past');assert.equal(await p.$$eval('.row.g-3 > div > article',e=>e.length),6);assert.ok(await p.$('a[href$="/unit/A201"]'));
 await p.goto(base+'/belajar/arena/game/kelas-inggris?versi=lama');await Promise.all([p.waitForNavigation(),p.click('.grade-filter button')]);assert.ok(p.url().includes('versi=lama'));assert.ok((await p.$eval('h1',e=>e.textContent)).includes('Latihan tambahan'));
 for(const path of ['/belajar/kelas-inggris/pendamping?level=unknown','/belajar/arena/game/english-quest?topik=unknown'])assert.equal((await p.goto(base+path)).status(),400);
 for(const [name,path] of [['companions','/belajar/kelas-inggris/pendamping?jenis=quest&topik=past'],['quest','/belajar/arena/game/english-quest?topik=past'],['progress','/belajar/kelas-inggris/riwayat']]){
  for(const width of [1440,390]){await p.setViewport({width,height:1000});await p.goto(base+path);await p.screenshot({path:`${out}/${name}-${width}.png`,fullPage:true});}
 }
 const family=await p.goto(base+'/keluarga/anak/3/kelas-inggris');assert.equal(family.status(),200);assert.ok((await p.$eval('body',e=>e.innerText)).includes('Aktivitas pendamping'));
 assert.equal((await p.goto(base+'/keluarga/anak/14/kelas-inggris')).status(),404,'Foreign child denied');
 const diaryContext=await browser.createBrowserContext();const diary=await diaryContext.newPage();await diary.goto(base+'/masuk');await diary.type('#identity','monitor14');await diary.type('#password','Monitor-QA-Only-2026!');await Promise.all([diary.waitForNavigation(),diary.click('form[action$="/masuk"] button[type=submit]')]);
 const journal=await diary.goto(base+'/belajar/arena/main/179');assert.equal(journal.status(),200);assert.ok(await diary.$('aside[aria-label="Materi English Hack terkait"] a[href$="/unit/A107"]'));assert.ok((await diary.$eval('body',e=>e.innerText)).includes('Jurnal petualangan'));await diaryContext.close();
 assert.deepEqual(errors,[]);await fs.writeFile(out+'/browser-validation.json',JSON.stringify({checks,filters:true,legacyFilterPreserved:true,links:true,familyAccess:true,foreignChildDenied:true,completedJournalLinked:true,noJavaScriptErrors:true},null,2));console.log('PASS 40 responsive pages, 39 mapped activities, level/topic/type filters, invalid filters, links, legacy filter preservation, no overflow or JavaScript errors.');
}finally{await browser.close();}
