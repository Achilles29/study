// Exercise the real studio export UI; this is not a separate video renderer.
import {mkdir,writeFile} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
const {default:puppeteer}=await import(process.env.PUPPETEER_MODULE||'/tmp/finance2-studio-work/node_modules/puppeteer-core/lib/esm/puppeteer/puppeteer-core.js');
const output=fileURLToPath(new URL('../../docs/studio-animasi/',import.meta.url));await mkdir(output,{recursive:true});
const browser=await puppeteer.launch({executablePath:process.env.CHROME_BIN||'/usr/bin/google-chrome',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--disable-gpu-watchdog','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'],protocolTimeout:180000});
try{
 const p=await browser.newPage();await p.setViewport({width:1280,height:900});p.on('pageerror',e=>console.error(e.message));
 p.on('error',e=>console.error('Browser page failed:',e.message));
 await p.goto(process.env.STUDIO_TEST_URL||'http://127.0.0.1:8126/studio-animasi/',{waitUntil:'networkidle0'});await p.waitForFunction(()=>window.pintarStudio?.ready,{timeout:60000});
 await p.click('[data-format=portrait]');await p.click('#export');await p.select('#export-quality',process.env.STUDIO_RENDER_QUALITY||'720');if(process.env.STUDIO_RENDER_RANGE)await p.select('#export-range',process.env.STUDIO_RENDER_RANGE);await p.click('#start-export');
 let previous='';const started=Date.now();
 for(;;){
  await new Promise(r=>setTimeout(r,5000));
  const info=await p.evaluate(()=>({status:document.querySelector('#export-status').textContent,done:!document.querySelector('#download-video').hidden,busy:pintarStudio.state.exporting,href:document.querySelector('#download-video').href,name:document.querySelector('#download-video').download}));
  if(info.status!==previous){console.log(info.status);previous=info.status;}
  if(info.done){
   const b64=await p.evaluate(async url=>{const blob=await(await fetch(url)).blob();return await new Promise(resolve=>{const r=new FileReader();r.onload=()=>resolve(r.result.split(',')[1]);r.readAsDataURL(blob);});},info.href);
   const bytes=Buffer.from(b64,'base64');await writeFile(output+info.name,bytes);console.log(JSON.stringify({file:output+info.name,bytes:bytes.length,elapsedSeconds:(Date.now()-started)/1000}));break;
  }
  if(!info.busy)throw new Error(info.status);
  if(Date.now()-started>40*60*1000)throw new Error('Render acceptance timeout');
 }
}finally{await browser.close();}
