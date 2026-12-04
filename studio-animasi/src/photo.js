export async function tracePhoto(world,{samples=32,signal,onProgress=()=>{}}={}){
  const {WebGLPathTracer}=await import('three-gpu-pathtracer');
  if(!world.scene.environment)throw new Error('Langit belum berhasil dimuat. Muat ulang studio sebelum membuat foto sinematik.');
  const {renderer,scene,camera}=world,lights=[],fog=scene.fog;
  scene.traverse(o=>{if(o.isLight){lights.push([o,o.intensity]);o.intensity=0;}});
  scene.fog=null;
  let tracer;
  try{
    if(signal?.aborted)throw new DOMException('Dibatalkan','AbortError');
    tracer=new WebGLPathTracer(renderer);tracer.bounces=3;tracer.tiles.set(2,2);tracer.textureSize.set(256,256);
    tracer.renderDelay=0;tracer.minSamples=1;tracer.fadeDuration=0;tracer.rasterizeScene=false;tracer.dynamicLowRes=false;
    // The photographed HDR contains the sun: do not introduce a second sun light.
    scene.updateMatrixWorld(true);camera.updateMatrixWorld(true);tracer.setScene(scene,camera);
    while(tracer.samples<samples){
      if(signal?.aborted)throw new DOMException('Dibatalkan','AbortError');
      tracer.renderSample();onProgress(Math.min(1,tracer.samples/samples),tracer.samples);
      await new Promise(requestAnimationFrame);
    }
    const result=document.createElement('canvas');result.width=renderer.domElement.width;result.height=renderer.domElement.height;
    result.getContext('2d').drawImage(renderer.domElement,0,0);return result;
  }finally{
    tracer?.dispose();scene.fog=fog;for(const [light,intensity] of lights)light.intensity=intensity;renderer.resetState();
  }
}
