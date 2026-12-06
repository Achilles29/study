import {build} from 'esbuild';
import {mkdir,readFile,writeFile} from 'node:fs/promises';
await mkdir('assets',{recursive:true});
// Keep content-hashed chunks so already-open tabs can still load their encoder.
await build({entryPoints:['src/main.js'],bundle:true,format:'esm',outdir:'assets',entryNames:'studio-v5',chunkNames:'chunks/[name]-[hash]',splitting:true,minify:true,sourcemap:false,target:['chrome110','firefox115','safari17'],loader:{'.wasm':'file'}});
for(const pkg of ['three','mediabunny','@mediabunny/aac-encoder','three-gpu-pathtracer','three-mesh-bvh','xatlas-web']){
  const path=`node_modules/${pkg}`;
  const license=await readFile(`${path}/LICENSE`,'utf8').catch(()=>readFile(`${path}/LICENSE.md`,'utf8'));
  await writeFile(`assets/${pkg.replaceAll('/','-').replace('@','')}-LICENSE.txt`,license);
}
console.log('Studio bundle built. Learning controllers and application dependencies are unchanged.');
