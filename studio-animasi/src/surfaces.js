import * as T from 'three';

const maps=new Map();
const WOOD=new Set(['#774d37','#7c5a3e','#78644a','#c09c68','#73644b','#82745a','#d8c9a4','#ad9769','#e3b876']);
export function materialSurface(color){return WOOD.has(String(color).toLowerCase())?'wood':'clay';}
// Local, seeded material maps: identical in preview, seeking, and exported frames.
export function surfaceMaps(kind='clay'){
  if(typeof document==='undefined')return {};
  if(maps.has(kind))return maps.get(kind);
  const size=128,c=document.createElement('canvas'),r=document.createElement('canvas'),n=document.createElement('canvas');
  c.width=r.width=n.width=size;c.height=r.height=n.height=size;
  const ctx=c.getContext('2d'),rx=r.getContext('2d'),nx=n.getContext('2d');
  const image=ctx.createImageData(size,size),rough=rx.createImageData(size,size),normal=nx.createImageData(size,size);let seed=1729;
  const noise=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
  const heights=new Float32Array(size*size);
  for(let y=0;y<size;y++)for(let x=0;x<size;x++){
    const grain=kind==='wood'?Math.sin(x*.44+Math.sin(y*.038)*2.8)*.38+Math.sin(x*1.8+y*.012)*.1:0;
    heights[y*size+x]=noise()*.5+grain;
  }
  for(let y=0;y<size;y++)for(let x=0;x<size;x++){
    const i=(y*size+x)*4,h=heights[y*size+x],strength=kind==='wood'?17:8;
    const v=Math.round(T.MathUtils.clamp(246+h*strength,220,255));
    image.data.set([v,v,v,255],i);
    const rv=Math.round(T.MathUtils.clamp(224+h*28,190,255));rough.data.set([rv,rv,rv,255],i);
    const dx=heights[y*size+(x+1)%size]-h,dy=heights[((y+1)%size)*size+x]-h;
    const normalStrength=kind==='wood'?13:5;normal.data.set([128-dx*normalStrength,128-dy*normalStrength,255,255],i);
  }
  ctx.putImageData(image,0,0);rx.putImageData(rough,0,0);nx.putImageData(normal,0,0);
  const map=new T.CanvasTexture(c),roughnessMap=new T.CanvasTexture(r),normalMap=new T.CanvasTexture(n);
  map.colorSpace=T.SRGBColorSpace;
  for(const t of [map,roughnessMap,normalMap]){t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(kind==='wood'?3:2,kind==='wood'?1:2);}
  const result={map,roughnessMap,normalMap};maps.set(kind,result);return result;
}
