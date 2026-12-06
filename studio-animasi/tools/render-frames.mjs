// Checkpoint the same studio/compositor frames; encode with FFmpeg separately.
import {mkdir,readFile,writeFile,access} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
const {default:puppeteer}=await import(process.env.PUPPETEER_MODULE||'/tmp/finance2-studio-work/node_modules/puppeteer-core/lib/esm/puppeteer/puppeteer-core.js');
const root=fileURLToPath(new URL('../',import.meta.url)),folder=process.env.STUDIO_FRAMES_DIR||'/tmp/project-pintar-studio-frames-v3';
const episode=JSON.parse(await readFile(root+'episodes/diskon.json','utf8')),quality=Number(process.env.STUDIO_RENDER_QUALITY||480),height=Math.round(quality*16/9/2)*2;
const entry=(await readFile(root+'index.html','utf8')).match(/type="module" src="(assets\/[a-zA-Z0-9_-]+\.js)"/)[1];
const fingerprint=createHash('sha256').update(await readFile(root+entry)).update(JSON.stringify(episode)).update(String(quality)).digest('hex');
await mkdir(folder,{recursive:true});const manifest=folder+'/manifest.json';
const prior=await readFile(manifest,'utf8').then(JSON.parse).catch(()=>null);if(prior&&prior.fingerprint!==fingerprint)throw new Error('Use a new STUDIO_FRAMES_DIR: cached frames belong to a different build.');
const frames=Math.ceil(episode.duration*30);await writeFile(manifest,JSON.stringify({fingerprint,frames,width:quality,height,duration:episode.duration,fps:30,revision:episode.revision},null,2));
let browser,page,used=0;
async function start(){
 if(browser)await browser.close().catch(()=>{});
 browser=await puppeteer.launch({executablePath:process.env.CHROME_BIN||'/usr/bin/google-chrome',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--disable-gpu-watchdog','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'],protocolTimeout:180000});
 page=await browser.newPage();await page.emulateMediaFeatures([{name:'prefers-reduced-motion',value:'reduce'}]);
 await page.goto(process.env.STUDIO_TEST_URL||'http://127.0.0.1:8128/studio-animasi/',{waitUntil:'networkidle0'});await page.waitForFunction(()=>window.pintarStudio?.ready,{timeout:60000});
 await page.evaluate(({width,height})=>{const s=pintarStudio;s.setFormat('portrait');s.state.started=true;s.state.exporting=true;s.world.resize(width,height);const c=document.querySelector('#stage');c.width=width;c.height=height;window.__renderContextLost=false;s.world.renderer.domElement.addEventListener('webglcontextlost',()=>window.__renderContextLost=true);},{width:quality,height});used=0;
}
try{
 for(let n=0;n<frames;n++){
  const file=folder+`/frame-${String(n).padStart(5,'0')}.png`;if(await access(file).then(()=>true,()=>false))continue;
  for(let attempt=0;;attempt++){
   try{
    if(!browser||used>=120)await start();
    const png=await page.evaluate(n=>{const s=pintarStudio,gl=s.world.renderer.getContext();if(window.__renderContextLost||gl.isContextLost())throw new Error('Render context lost');s.renderAt(n/30,{forceStory:true});const result=document.querySelector('#stage').toDataURL('image/png').split(',')[1];if(window.__renderContextLost||gl.isContextLost())throw new Error('Render context lost');return result;},n);
    await writeFile(file,Buffer.from(png,'base64'));used++;break;
   }catch(error){if(attempt>=2)throw error;console.log(`Retry frame ${n}: ${error.message}`);await start();}
  }
  if(n%30===0||n===frames-1)console.log(JSON.stringify({frame:n+1,frames,percent:Math.round((n+1)/frames*100)}));
 }
 console.log(JSON.stringify({complete:true,folder,frames}));
}finally{await browser?.close();}
