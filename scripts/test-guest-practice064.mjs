import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import fs from 'node:fs/promises';
import {existsSync} from 'node:fs';
import puppeteer from '/tmp/finance2-studio-work/node_modules/puppeteer-core/lib/esm/puppeteer/puppeteer-core.js';
assert.equal(process.env.STUDY_MONITOR_TEST_DB,'study_qa_monitor_sso039');
const base='http://127.0.0.1:8098';
const sql=q=>execFileSync('mysql',['--defaults-file=/etc/projectpintar/mariadb.cnf','--socket=/tmp/mysql-study.sock','--raw','-N','-B','study_qa_monitor_sso039'],{input:q,encoding:'utf8'}).trim();
assert.equal(sql('SELECT COUNT(*) FROM st_guest_practice'),'0');
const browser=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',headless:true,args:['--no-sandbox']});
const errors=[];let ownedKey;const attemptIds=[];
try{
 const context=await browser.createBrowserContext();const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
 for(const width of [1440,390,320]){
  await page.setViewport({width,height:1000});assert.equal((await page.goto(base+'/')).status(),200);
  assert.ok(await page.$('#guest-grade'));assert.ok(await page.$eval('#guest-subject',e=>e.disabled));assert.ok(await page.$eval('#guest-count',e=>e.disabled));
  await page.select('#guest-grade','7');assert.ok(!await page.$eval('#guest-subject',e=>e.disabled));
  await page.select('#guest-subject','3');assert.equal(await page.$$eval('#guest-count option',es=>es.length),26);
  await page.select('#guest-count','10');await page.select('#guest-grade','3');assert.equal(await page.$eval('#guest-subject',e=>e.value),'');assert.ok(await page.$eval('#guest-count',e=>e.disabled),'Changing grade clears descendants');
  await page.select('#guest-grade','7');await page.select('#guest-subject','3');
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));await page.$eval('#coba-latihan',e=>e.scrollIntoView({behavior:'instant'}));await page.screenshot({path:`docs/guest-practice/landing-${width}.png`});
 }
 await page.setViewport({width:390,height:1000});
 const otherCtx=await browser.createBrowserContext();const other=await otherCtx.newPage();await other.setExtraHTTPHeaders({'X-Forwarded-For':'198.18.64.9','CF-Connecting-IP':'198.18.64.9'});
 for(const [index,count] of [3,10,1].entries()){
  await page.goto(base+'/coba-latihan');await page.select('#guest-grade','7');await page.select('#guest-subject','3');await page.select('#guest-count',String(count));
  if(index===0){const bad=await page.evaluate(async()=>{const form=new FormData(document.querySelector('#guest-start-form'));form.set('study_csrf_token','invalid');return (await fetch('/coba-latihan',{method:'POST',body:form})).status;});assert.equal(bad,403);await page.reload();await page.select('#guest-grade','7');await page.select('#guest-subject','3');await page.select('#guest-count',String(count));}
  await Promise.all([page.waitForNavigation(),page.click('#guest-start')]);assert.match(page.url(),/\/coba-latihan\/sesi\/\d+$/);const id=Number(page.url().split('/').at(-1));attemptIds.push(id);
  assert.equal(await page.$$eval('fieldset',els=>els.length),count);assert.ok(!/"correct"\s*:|"is_correct"\s*:|"snapshot_json"\s*:/.test(await page.content()));
  if(!ownedKey)ownedKey=sql('SELECT ip_key FROM st_guest_practice LIMIT 1');
  assert.equal(Number(sql('SELECT used_count FROM st_guest_practice LIMIT 1')),index+1);
  let questions=JSON.parse(sql(`SELECT snapshot_json FROM st_guest_practice_attempts WHERE id=${id}`));assert.ok(Object.values(questions).every(q=>q.explanation===''),'Published questions without explanation still playable');
  if(index===0){
   const cookies=await page.cookies();const resume=cookies.find(c=>c.name==='study_guest_trial');assert.ok(resume?.httpOnly&&resume.sameSite==='Lax'&&resume.expires>Date.now()/1000+85000);await page.deleteCookie(...cookies.filter(c=>c.name==='study_session'));await page.reload();assert.ok(await page.$('#guest-practice-form'));
   const images=JSON.parse(sql("SELECT JSON_ARRAYAGG(JSON_OBJECT('image',image_json)) FROM st_bank_questions WHERE image_json IS NOT NULL"));const image=images.map(x=>JSON.parse(x.image)).find(x=>x&&existsSync('/www/study-media-qa047-ZPze1qZD/'+x.storage_key));assert.ok(image);delete image.additional_images;delete image.text_markers_version;
   const qid=Object.keys(questions)[0];questions[qid].image=image;sql(`UPDATE st_guest_practice_attempts SET snapshot_json=CONVERT(0x${Buffer.from(JSON.stringify(questions)).toString('hex')} USING utf8mb4) WHERE id=${id}`);
   const path=`/coba-latihan/sesi/${id}/gambar/${qid}/0`;assert.equal((await page.goto(base+path)).status(),200);assert.equal((await other.goto(base+path)).status(),404);
   await other.goto(base+'/coba-latihan');assert.equal(await other.$('#guest-grade'),null);assert.match(await other.content(),/Ada latihan yang sedang berlangsung/);
   const r=await page.goto(base+`/coba-latihan/sesi/${id}`);assert.match(r.headers()['cache-control'],/no-store/);
  }
  for(const [qid,q] of Object.entries(questions))await page.click(`input[name="answers[${qid}]"][value="${q.options.findIndex(o=>o.correct)}"]`);
  await Promise.all([page.waitForNavigation(),page.click('#guest-practice-form button[type=submit]')]);assert.equal(Number(sql(`SELECT score FROM st_guest_practice_attempts WHERE id=${id}`)),100);assert.match(await page.content(),/Pembahasan tertulis belum tersedia/);assert.match(await page.content(),/Jawaban benar/);assert.equal(await page.$('#guest-practice-form'),null);
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
  if(index===0)await page.screenshot({path:'docs/guest-practice/result-mobile.png'});
 }
 await page.goto(base+'/coba-latihan');assert.equal(await page.$('#guest-grade'),null);assert.match(await page.content(),/Tiga kesempatan sudah digunakan/);assert.ok(await page.$('a[href$="/daftar"]'));
 await other.goto(base+'/coba-latihan');assert.match(await other.content(),/Tiga kesempatan sudah digunakan/,'Other browser and forged headers cannot reset IP quota');
 await page.goto(base+`/coba-latihan/sesi/${attemptIds[0]}`);assert.match(await page.content(),/3 SOAL/);assert.equal(Number(sql('SELECT COUNT(*) FROM st_guest_practice_attempts')),3);assert.deepEqual(errors,[]);
 const report={viewports:[1440,390,320],cascade:'class resets subject and count; subject limits count to stock and 50',sessionCounts:[3,10,1],quota:'three per IP across browsers, forwarding header spoof ignored',result:'score 100, correct answers and honest missing-explanation message',images:'owner 200; different browser 404',answerLeak:'none before completion',csrf:'invalid token 403',resumeCookie:'24h HttpOnly SameSite=Lax; regular session removal does not lose practice',browserErrors:errors};await fs.writeFile('docs/guest-practice/validation064.json',JSON.stringify(report,null,2));console.log(report);
}finally{await browser.close();if(ownedKey)sql(`DELETE FROM st_guest_practice_attempts WHERE ip_key='${ownedKey}'; DELETE FROM st_guest_practice WHERE ip_key='${ownedKey}';`);}
