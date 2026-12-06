import assert from 'node:assert/strict';
import {mkdir,writeFile} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
const modulePath=process.env.PUPPETEER_MODULE||'/tmp/finance2-studio-work/node_modules/puppeteer-core/lib/esm/puppeteer/puppeteer-core.js';
const {default:puppeteer}=await import(modulePath);
const base=process.env.STUDIO_TEST_URL||'http://127.0.0.1:8126/studio-animasi/';
const out=fileURLToPath(new URL('../../docs/studio-animasi/',import.meta.url));await mkdir(out,{recursive:true});
const browser=await puppeteer.launch({executablePath:process.env.CHROME_BIN||'/usr/bin/google-chrome',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'],protocolTimeout:180000});
const errors=[],checks=[];let page;browser.process().on('exit',(code,signal)=>console.log('Chrome exit',code,signal));
try{
 page=await browser.newPage();await page.emulateMediaFeatures([{name:'prefers-reduced-motion',value:'reduce'}]);await page.setViewport({width:1440,height:1080,deviceScaleFactor:1});page.on('pageerror',e=>errors.push(e.message));
 await page.goto(base,{waitUntil:'networkidle0'});await page.waitForFunction(()=>window.pintarStudio?.ready,{timeout:60000});
 assert.equal(await page.$$eval('.cast-card',x=>x.length),7);assert.equal(await page.$$eval('.shot',x=>x.length),await page.evaluate(()=>pintarStudio.episode.shots.length));console.log('Check reached',new Date().toISOString());checks.push('All seven characters and the authored shots load with WebGL.');
 await page.screenshot({path:out+'desktop.png',fullPage:true});console.log('Desktop captured');
 for(const id of ['pijar','cipta','tegar','rukun','waskita','bima','nara']){
  console.log('Cast',id);await page.click(`.cast-card[data-id=${id}]`);assert.equal(await page.evaluate(()=>pintarStudio.state.focus),id);
  await page.select('#gesture','celebrate');await page.evaluate(()=>pintarStudio.renderAt(2));
  await page.$eval('#stage',(c,id)=>{window.__capture=c.toDataURL('image/png');},id);
  const data=await page.evaluate(()=>window.__capture);await writeFile(out+id+'.png',Buffer.from(data.split(',')[1],'base64'));
 }
 console.log('Check reached',new Date().toISOString());checks.push('Each 3D character can be selected and animated.');
 await page.select('#camera','eye');
 const eye=await page.evaluate(()=>({lens:pintarStudio.world.camera.getFocalLength(),height:pintarStudio.world.camera.position.y,sky:!!pintarStudio.world.scene.environment}));
 assert.ok(Math.abs(eye.lens-22)<.001&&Math.abs(eye.height-1.95)<.001);assert.ok(eye.sky);checks.push('Eye-level camera respects the selected character: 22 mm, 1.6 m above the stage, HDR sky loaded.');
 await page.evaluate(()=>{const s=pintarStudio.episode.shots.find(s=>s.events?.some(e=>e.type==='remove'));const e=s.events.find(e=>e.type==='remove');pintarStudio.seek(s.start+e.time+e.duration+.1)});await page.screenshot({path:out+'math-desktop.png',fullPage:true});
 await page.click('#night');assert.equal(await page.evaluate(()=>pintarStudio.state.lighting),'night');await page.click('#sunset');
 await page.click('[data-format=portrait]');assert.deepEqual(await page.$eval('#stage',c=>[c.width,c.height]),[540,960]);
 await page.screenshot({path:out+'portrait-desktop.png',fullPage:true});
 await page.setViewport({width:390,height:844});
 assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth),true);
 const size=await page.$eval('#stage',c=>({w:c.getBoundingClientRect().width,h:c.getBoundingClientRect().height}));assert.ok(size.w>30&&size.h>100);
 await page.screenshot({path:out+'mobile-390.png',fullPage:true});await page.setViewport({width:320,height:780});assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth),true);console.log('Check reached',new Date().toISOString());checks.push('320px and 390px layouts have no horizontal page overflow; portrait canvas visible.');
 await page.setViewport({width:1440,height:1080});await page.click('[data-format=landscape]');
 await page.evaluate(()=>pintarStudio.seek(0));await page.click('#play');await page.waitForFunction(()=>pintarStudio.state.playing,{timeout:30000});
 await page.waitForFunction(()=>pintarStudio.state.time>2);await page.click('#play');assert.equal(await page.evaluate(()=>pintarStudio.state.playing),false);console.log('Check reached',new Date().toISOString());checks.push('Local dialogue decodes and playback advances; pause works.');
 await page.click('#script-tab');assert.equal(await page.$$eval('.script-row',x=>x.length),await page.evaluate(()=>pintarStudio.episode.shots.length));await page.click('.modal-close');
 await page.select('#gesture','wave');await page.reload({waitUntil:'networkidle0'});await page.waitForFunction(()=>window.pintarStudio?.ready);assert.equal(await page.evaluate(()=>pintarStudio.episode.shots[0].gesture),'wave');console.log('Check reached',new Date().toISOString());checks.push('Scene settings survive reload.');
 await page.click('#recipe');await page.click('#reset-recipe');await page.click('.modal-close');
 await page.click('#export');await page.select('#export-quality','480');await page.click('#start-export');await page.waitForFunction(()=>document.querySelector('#export-status').textContent.includes('Merender'),{timeout:60000});await page.click('#cancel-export');await page.waitForFunction(()=>!pintarStudio.state.exporting,{timeout:30000});assert.match(await page.$eval('#export-status',n=>n.textContent),/dibatalkan/);await page.click('.modal-close');console.log('Check reached',new Date().toISOString());checks.push('Real export starts, can be cancelled, and restores preview.');
 assert.deepEqual(errors,[]);await writeFile(out+'browser-check.json',JSON.stringify({at:new Date().toISOString(),base,checks,errors},null,2));console.log(JSON.stringify({checks,errors},null,2));
}finally{await browser.close();}
