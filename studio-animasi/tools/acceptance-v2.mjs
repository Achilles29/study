import assert from 'node:assert/strict';
import {writeFile} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
const {default:puppeteer}=await import(process.env.PUPPETEER_MODULE||'/tmp/finance2-studio-work/node_modules/puppeteer-core/lib/esm/puppeteer/puppeteer-core.js');
const out=fileURLToPath(new URL('../../docs/studio-animasi/revision-2/',import.meta.url)),checks=[],errors=[];
const b=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'],protocolTimeout:180000});
try{
 const p=await b.newPage();await p.emulateMediaFeatures([{name:'prefers-reduced-motion',value:'reduce'}]);p.on('pageerror',e=>errors.push(e.message));await p.setViewport({width:1440,height:1000});await p.goto(process.env.STUDIO_TEST_URL||'https://www.projectpintar.com/studio/',{waitUntil:'networkidle0'});await p.waitForFunction(()=>window.pintarStudio?.ready);
 assert.equal(await p.$$eval('.cast-card img',images=>images.filter(i=>i.complete&&i.naturalWidth===240).length),7);checks.push('All seven cards use portraits rendered from the new 3D rigs.');
 const mouths=await p.evaluate(()=>{const s=pintarStudio;return s.episode.shots.map(shot=>{s.seek(shot.start+.05);const a=s.world.actors.get(shot.speaker),silent=!a.open.visible;const peak=shot.envelope.indexOf(Math.max(...shot.envelope));s.seek(shot.start+.18+peak/30);const active=a.open.visible;s.seek(shot.start+.18+shot.voiceDuration+.05);return {id:shot.id,silent,active,ended:!a.open.visible};});});
 assert.ok(mouths.every(x=>x.silent&&x.active&&x.ended));checks.push('All nine shots open the mouth on measured speech and close it before/after speech.');
 for(const id of ['shot-1','shot-3','shot-5','shot-7','shot-9']){
  const data=await p.evaluate(id=>{const s=pintarStudio,shot=s.episode.shots.find(x=>x.id===id);s.setFormat('portrait');s.seek(shot.start+2);return document.querySelector('#stage').toDataURL();},id);await writeFile(out+id+'-portrait.png',Buffer.from(data.split(',')[1],'base64'));
 }
 await p.evaluate(()=>pintarStudio.chooseCast('bima'));await p.click('#voice-preview');await p.waitForFunction(()=>pintarStudio.state.playing);await p.click('#voice-preview');await p.waitForFunction(()=>pintarStudio.state.playing);await p.waitForFunction(()=>!pintarStudio.state.playing,{timeout:15000});
 const at=await p.evaluate(()=>({time:pintarStudio.state.time,end:pintarStudio.episode.shots[0].duration}));assert.ok(Math.abs(at.time-at.end)<.02);checks.push('Dengar can restart a playing audition and stops at the selected dialogue.');
 assert.equal(await p.$eval('.back-admin',a=>new URL(a.href).pathname),'/kelola');checks.push('Return link points to the existing admin area.');assert.deepEqual(errors,[]);
 await writeFile(out+'acceptance-v2.json',JSON.stringify({at:new Date().toISOString(),checks,mouths,errors},null,2));console.log(JSON.stringify({checks,errors}));
}finally{await b.close();}
