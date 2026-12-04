// Render the actual rigs for UI portraits and review angles.
import {mkdir,writeFile} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
const {default:puppeteer}=await import(process.env.PUPPETEER_MODULE||'/tmp/finance2-studio-work/node_modules/puppeteer-core/lib/esm/puppeteer/puppeteer-core.js');
const out=fileURLToPath(new URL('../assets/portraits/',import.meta.url)),review=fileURLToPath(new URL('../../docs/studio-animasi/revision-2/',import.meta.url));await mkdir(out,{recursive:true});
const b=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'],protocolTimeout:180000});
try{
 const p=await b.newPage();p.on('pageerror',e=>console.error(e.message));await p.goto(process.env.STUDIO_TEST_URL||'https://www.projectpintar.com/studio/',{waitUntil:'networkidle0'});await p.waitForFunction(()=>window.pintarStudio?.ready,{timeout:60000});
 for(const id of ['pijar','cipta','tegar','rukun','waskita','bima','nara']){
  for(const [angle,yaw] of [['front',0],['quarter',.65],['side',1.3]]){
   const data=await p.evaluate(({id,yaw})=>{const s=pintarStudio;s.chooseCast(id);s.state.gesture='idle';s.world.orbit.yaw=yaw;s.renderAt(1.3);return document.querySelector('#stage').toDataURL();},{id,yaw});
   await writeFile(review+id+'-'+angle+'.png',Buffer.from(data.split(',')[1],'base64'));
  }
  const thumb=await p.evaluate(id=>{
   const s=pintarStudio,w=s.world,a=w.actors.get(id);s.chooseCast(id);s.state.gesture='idle';w.render(1.3,{explore:true,focus:id});
   const visible=w.scene.children.map(c=>c.visible),bg=w.scene.background.clone(),fog=w.scene.fog,pos=a.root.position.clone();
   w.scene.children.forEach(c=>c.visible=c.isLight||c===a.root);a.root.position.set(0,0,0);w.scene.background.set('#f0e7cc');w.scene.fog=null;w.resize(240,240);
   const h=a.headHome.y;w.camera.position.set(.55,h+.20,3.6);w.camera.fov=33;w.camera.lookAt(0,h-.18,id==='tegar'?.45:0);w.camera.updateProjectionMatrix();w.renderer.render(w.scene,w.camera);
   const data=w.renderer.domElement.toDataURL();w.scene.children.forEach((c,i)=>c.visible=visible[i]);w.scene.background.copy(bg);w.scene.fog=fog;a.root.position.copy(pos);w.resize(960,540);s.renderAt(1.3);return data;
  },id);
  await writeFile(out+id+'-v2.png',Buffer.from(thumb.split(',')[1],'base64'));
 }
 console.log('7 actual-rig portraits and 21 review angles written.');
}finally{await b.close();}
