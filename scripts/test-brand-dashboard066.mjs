import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import puppeteer from '/tmp/finance2-studio-work/node_modules/puppeteer-core/lib/esm/puppeteer/puppeteer-core.js';
assert.equal(process.env.STUDY_MONITOR_TEST_DB,'study_qa_monitor_sso039');
const browser=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',headless:true,args:['--no-sandbox']});
try{
 const p=await browser.newPage();await p.goto('http://127.0.0.1:8098/masuk');await p.type('#identity','monitor2');await p.type('#password','Monitor-QA-Only-2026!');await Promise.all([p.waitForNavigation(),p.click('form[action$="/masuk"] button[type=submit]')]);
 const checks=[];
 for(const width of [1440,390,320]){
  await p.setViewport({width,height:1000});await p.goto('http://127.0.0.1:8098/beranda');await p.$eval('.brand-dashboard-companion img',i=>i.decode());assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
  for(const theme of ['theme-parent','theme-child-early','theme-child-primary','theme-child-secondary','theme-adult']){
   const contrast=await p.evaluate(theme=>{
    document.body.className=theme;
    const rgb=s=>s.match(/[\d.]+/g).slice(0,3).map(Number);
    const lum=c=>c.map(n=>{n/=255;return n<=.04045?n/12.92:((n+.055)/1.055)**2.4}).reduce((v,n,i)=>v+n*[.2126,.7152,.0722][i],0);
    const backgrounds=[...getComputedStyle(document.querySelector('.dashboard-welcome')).backgroundImage.matchAll(/rgb\([^)]+\)/g)].map(m=>rgb(m[0]));
    const colors=['.brand-dashboard-companion p','.brand-dashboard-companion strong'].map(sel=>rgb(getComputedStyle(document.querySelector(sel)).color));
    return Math.min(...colors.flatMap(c=>backgrounds.map(b=>(Math.max(lum(c),lum(b))+.05)/(Math.min(lum(c),lum(b))+.05))));
   },theme);
   assert.ok(Number.isFinite(contrast)&&contrast>=4.5,theme+' contrast '+contrast);checks.push({width,theme,minimumContrast:contrast});
  }
  await p.evaluate(()=>document.body.className='theme-parent');await p.screenshot({path:`/www/wwwroot/study/docs/branding/dashboard-${width}.png`,fullPage:true});await (await p.$('.dashboard-welcome')).screenshot({path:`/www/wwwroot/study/docs/branding/dashboard-banner-${width}.png`});
 }
 await fs.writeFile('/www/wwwroot/study/docs/branding/dashboard-contrast066.json',JSON.stringify(checks,null,2));console.log('PASS dashboard: 15 theme/viewport checks; caption contrast >= 4.5:1; no horizontal overflow.');
}finally{await browser.close();}
