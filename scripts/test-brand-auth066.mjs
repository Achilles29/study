import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import puppeteer from '/tmp/finance2-studio-work/node_modules/puppeteer-core/lib/esm/puppeteer/puppeteer-core.js';
assert.equal(process.env.STUDY_MONITOR_TEST_DB,'study_qa_monitor_sso039');
const base='http://127.0.0.1:8098';
const browser=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',headless:true,args:['--no-sandbox']});
const errors=[],failedAssets=[],results=[];
try{
 const context=await browser.createBrowserContext();const page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));page.on('response',r=>{if(r.url().includes('/profil/poses/')&&r.status()>=400)failedAssets.push(r.url());});
 const paths=['/daftar','/masuk','/lupa-sandi','/pulihkan-sandi','/akun/verifikasi','/'];
 for(const width of [1440,1024,768,390,320]){
  await page.setViewport({width,height:1000});
  for(const path of paths){
   const r=await page.goto(base+path);assert.equal(r.status(),200,path);
   await page.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.querySelectorAll('img[src*="/profil/poses/"]')].map(i=>i.decode()));});
   assert.ok(!/A PHP Error|Fatal error|Severity:/.test(await page.content()),path);
   const dims=await page.evaluate(()=>({scroll:document.documentElement.scrollWidth,view:innerWidth}));assert.ok(dims.scroll<=dims.view+1,`${path} at ${width}: overflow ${JSON.stringify(dims)}`);
   if(path!=='/'){
    assert.equal(await page.$$eval('h1',es=>es.length),1,'One page heading');
    assert.equal(await page.$$eval('[data-story-choice]',es=>es.length),6);
    assert.equal(await page.$$eval('[data-story-choice]:disabled',es=>es.length),0);
    assert.ok(await page.$$eval('.pp-auth-card input:not([type=hidden]):not(#website)',es=>es.every(e=>e.id&&document.querySelector(`label[for="${e.id}"]`)||e.closest('label'))),'Visible inputs labelled');
    assert.ok(await page.$$eval('.pp-auth-card .form-control',es=>es.every(e=>parseFloat(getComputedStyle(e).fontSize)>=16)),'Input font avoids phone zoom');
   }
   results.push({path,width,status:r.status()});
   if([1440,390,320].includes(width)&&['/daftar','/masuk','/lupa-sandi','/'].includes(path))await page.screenshot({path:`docs/branding/${path==='/'?'home':path.slice(1)}-${width}.png`,fullPage:true});
  }
 }
 await page.goto(base+'/daftar');
 for(const name of ['pijar','cipta','tegar','rukun','waskita','all']){
  await page.click(`[data-story-choice="${name}"]`);await page.waitForFunction(name=>document.querySelector(`[data-story-choice="${name}"]`).getAttribute('aria-pressed')==='true',{},name);
  assert.equal(await page.$$eval('[data-story-choice][aria-pressed=true]',es=>es.length),1);
  assert.ok(await page.$eval('[data-story-art]',e=>e.complete&&e.naturalWidth>0));
 }
 // Keyboard operation and rapid changes keep the selected image and caption in sync.
 await page.focus('[data-story-choice="cipta"]');await page.keyboard.press('Enter');await page.waitForFunction(()=>document.querySelector('[data-story-title]').textContent.startsWith('Cipta'));
 await page.evaluate(()=>{document.querySelector('[data-story-choice="pijar"]').click();document.querySelector('[data-story-choice="tegar"]').click();document.querySelector('[data-story-choice="waskita"]').click();});await page.waitForFunction(()=>document.querySelector('[data-story-title]').textContent.startsWith('Waskita'));
 // Error state: keep fields editable, consent error readable and passwords private.
 const result=await page.evaluate(async()=>{const f=new FormData(document.querySelector('#email-signup-form'));f.set('account_kind','adult');f.set('display_name','QA Form State');f.set('username','qaform066');f.set('email','qaform066@example.test');f.set('password','QA-test-password-2026!');f.set('password_confirm','QA-test-password-2026!');f.delete('agree_terms');const r=await fetch('/daftar',{method:'POST',body:f});return r.text();});
 assert.match(result,/agree-terms-error/);assert.ok(!result.includes('value="QA-test-password-2026!"'));assert.match(result,/value="QA Form State"/);
 await page.goto(base+'/masuk');await page.type('#password','Visibility-test');const toggle=await page.$('[aria-label="Tampilkan Kata sandi"]');assert.ok(toggle);await toggle.click();assert.equal(await page.$eval('#password',e=>e.type),'text');await toggle.click();assert.equal(await page.$eval('#password',e=>e.type),'password');
 // Account dashboard uses a member-specific daily companion.
 await page.type('#identity','monitor2');await page.$eval('#password',e=>e.value='');await page.type('#password','Monitor-QA-Only-2026!');await Promise.all([page.waitForNavigation(),page.click('form[action$="/masuk"] button[type=submit]')]);
 for(const width of [1440,390,320]){await page.setViewport({width,height:1000});await page.goto(base+'/beranda');await page.$eval('.brand-dashboard-companion img',i=>i.decode());assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));await page.screenshot({path:`docs/branding/dashboard-${width}.png`,fullPage:true});results.push({path:'/beranda',width,status:200});}
 // No-JS fallback remains usable; decoration does not control authentication.
 const nojs=await browser.newPage();await nojs.setJavaScriptEnabled(false);await nojs.setViewport({width:390,height:1000});await nojs.goto(base+'/daftar');assert.ok(await nojs.$('#email-signup-form button[type=submit]:not([disabled])'));assert.ok(await nojs.$('.google-signin-button:not([disabled])'));assert.equal(await nojs.$$eval('[data-story-choice]:disabled',es=>es.length),6);await nojs.close();
 assert.deepEqual(errors,[]);assert.deepEqual(failedAssets,[]);const report={views:results.length,results,characters:'all five solos + group; keyboard and rapid switch PASS',forms:'labels, retained error values, hidden passwords and password toggle PASS',noJavaScript:'email and Google forms remain available',brokenAssets:failedAssets,browserErrors:errors};await fs.writeFile('docs/branding/validation066.json',JSON.stringify(report,null,2));console.log(JSON.stringify({...report,results:undefined}));
}finally{await browser.close();}
