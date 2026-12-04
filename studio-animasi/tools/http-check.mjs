import assert from 'node:assert/strict';
const base=process.env.STUDIO_HTTP_URL||'https://www.projectpintar.com/studio/';
const checks=[];const episode=await(await fetch(new URL('episodes/diskon.json',base))).json();
for(const [path,type] of [['','text/html'],['style.css','text/css'],['assets/studio.js','application/javascript'],['episodes/diskon.json','application/json'],[episode.shots[0].audio,'audio/wav'],['assets/portraits/tegar-v2.png','image/png']]){
 const r=await fetch(new URL(path,base),{method:'HEAD'});assert.equal(r.status,200,path);assert.ok(r.headers.get('content-type').startsWith(type),path);assert.match(r.headers.get('x-robots-tag'),/noindex/);checks.push(path||'index');
}
for(const path of ['tools/generate_audio.py','src/main.js','package.json','node_modules/three/package.json','assets/unknown.js']){
 const r=await fetch(new URL(path,base),{method:'HEAD'});assert.equal(r.status,404,path);
}
for(const path of ['/','/masuk'])assert.equal((await fetch(new URL(path,base),{method:'HEAD'})).status,200);
if(process.argv.includes('--video')){
 const url=new URL('assets/video/project-pintar-diskon-portrait.mp4',base);
 const r=await fetch(url,{headers:{Range:'bytes=0-31'}});assert.equal(r.status,206);assert.match(r.headers.get('content-range'),/^bytes 0-31\/\d+$/);assert.equal((await r.arrayBuffer()).byteLength,32);
 const suffix=await fetch(url,{headers:{Range:'bytes=-16'}});assert.equal(suffix.status,206);assert.equal((await suffix.arrayBuffer()).byteLength,16);
 assert.equal((await fetch(url,{headers:{Range:'bytes=999999999999-'}})).status,416);checks.push('video ranges and bounds');
}
console.log(JSON.stringify({checks,sourceExposure:'blocked',learningHome:200,learningLogin:200}));
