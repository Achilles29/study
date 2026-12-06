import {CAST} from './characters.js';
import {cameraAt,counterAt,subtitleAt,ease,clamp} from './direction.js';
export function lines(ctx,text,maxWidth){
 const out=[];let line='';for(const word of String(text||'').split(' ')){const next=line?line+' '+word:word;if(ctx.measureText(next).width>maxWidth&&line){out.push(line);line=word}else line=next}if(line)out.push(line);return out;
}
function rounded(ctx,x,y,w,h,r,fill){ctx.fillStyle=fill;ctx.beginPath();ctx.roundRect(x,y,w,h,r);ctx.fill()}
export function compositionLayout(w,h){
 const ratio=w/h<.8?'portrait':w/h>1.3?'landscape':'square';
 return {ratio,pad:w*.055,subtitleTop:h*(ratio==='portrait'?.79:.78),font:ratio==='landscape'?h*.046:w*.043,board:{x:w*.065,y:h*.125,w:w*.87,h:h*(ratio==='portrait'?.60:.60)}};
}
function counter(ctx,state,shot,layout,w,h){
 const {board:b,ratio}=layout,landscape=ratio==='landscape';
 ctx.fillStyle='#102e25cc';ctx.fillRect(0,0,w,h);
 rounded(ctx,b.x,b.y,b.w,b.h,Math.min(w,h)*.025,'#f4f5e9');
 const px=b.x+b.w*.065,py=b.y+b.h*.09,unit=Math.min(w,h);
 ctx.fillStyle='#365950';ctx.font=`600 ${unit*.034}px sans-serif`;ctx.textAlign='left';ctx.fillText(shot.display?.heading||state.title,px,py);
 const money=n=>(state.prefix||'')+Math.round(n*state.unitValue).toLocaleString('id-ID');
 const priceX=landscape?b.x+b.w*.67:px,priceY=landscape?b.y+b.h*.36:b.y+b.h*.27;
 ctx.fillStyle='#164c43';ctx.font=`700 ${unit*(landscape?.10:.095)}px sans-serif`;ctx.fillText(money(state.count),priceX,priceY);
 const base=shot.display?.counterBase||state.total,cols=10,rows=Math.ceil(base/cols);
 const gx=px,gy=landscape?b.y+b.h*.21:b.y+b.h*.37,gw=b.w*(landscape?.48:.87),gh=b.h*(landscape?.63:.44),dx=gw/cols,dy=gh/rows,r=Math.min(dx,dy)*.34;
 for(let i=0;i<base;i++){
  const removed=i>=state.to&&i<state.from,absent=i>=state.from;
  const p=removed?ease(clamp((state.progress-(i-state.to)/Math.max(1,state.removed)*.12)/.88)):0;
  const x=gx+(i%cols+.5)*dx+p*dx*.7,y=gy+(Math.floor(i/cols)+.5)*dy+p*dy*.5;
  const highlight=i>=state.count-state.highlight&&i<state.count;
  ctx.globalAlpha=absent?.09:removed?.17+.83*(1-p):.99;ctx.fillStyle=highlight||removed?'#d98936':'#258b79';
  ctx.beginPath();ctx.arc(x,y,r*(1-p*.4),0,Math.PI*2);ctx.fill();
 }
 ctx.globalAlpha=1;ctx.fillStyle='#47645a';ctx.font=`500 ${unit*.029}px sans-serif`;
 const note=state.highlight?`${state.highlight} keping = ${money(state.highlight)}`:state.removed&&state.progress>=1?`${state.removed} keping dipotong · ${money(state.removed)}`:`1 keping = ${money(1)}`;
 ctx.fillText(note,landscape?priceX:px,b.y+b.h*(landscape?.55:.92));
 if(shot.display?.note){ctx.fillStyle='#294f43';ctx.font=`600 ${unit*.032}px sans-serif`;const a=lines(ctx,shot.display.note,landscape?b.w*.30:b.w*.87);a.forEach((l,i)=>ctx.fillText(l,landscape?priceX:px,b.y+b.h*(landscape?.72:.19)+i*unit*.043));}
}
export function composite(ctx,source,{time,shot,episode,explore,focus,welcome=false,subtitles=true}){
 const w=ctx.canvas.width,h=ctx.canvas.height,layout=compositionLayout(w,h),{ratio,pad}=layout,unit=Math.min(w,h);
 ctx.clearRect(0,0,w,h);ctx.drawImage(source,0,0,w,h);
 const gradient=ctx.createLinearGradient(0,0,0,h);gradient.addColorStop(0,'#0b2e1d22');gradient.addColorStop(.55,'#00000000');gradient.addColorStop(1,'#08291ccc');ctx.fillStyle=gradient;ctx.fillRect(0,0,w,h);
 const direction=cameraAt(shot,time,ratio);
 if(!welcome&&!explore&&direction.type==='detail'&&shot?.prop){const state=counterAt(episode,shot.prop,time);if(state)counter(ctx,state,shot,layout,w,h);}
 ctx.textAlign='left';ctx.fillStyle='#fff5d9';ctx.font=`600 ${unit*.026}px sans-serif`;ctx.fillText('✦ PROJECT PINTAR',pad,h*.065);
 if(welcome||explore){
  const character=CAST.find(c=>c.id===focus);ctx.fillStyle='#fff4d6';ctx.font=`${unit*.072}px Georgia`;ctx.fillText(character?.name||'Rumah Pintar.',pad,h*.81);
  ctx.font=`${unit*.032}px sans-serif`;ctx.fillText(character?.trait||'Satu dunia, banyak kemungkinan.',pad,h*.87);return;
 }
 if(!shot)return;
 if(direction.type!=='detail'&&shot.display?.note){
  ctx.font=`600 ${unit*.04}px sans-serif`;const list=lines(ctx,shot.display.note,w-pad*3),lh=unit*.052;
  const noteTop=h*(shot.display.notePlacement==='lower'?.65:.11);
  rounded(ctx,pad,noteTop,w-pad*2,lh*(list.length+.6),unit*.02,'#153f35f2');ctx.fillStyle='#e6efb2';ctx.textAlign='center';list.forEach((s,i)=>ctx.fillText(s,w/2,noteTop+lh*(i+1)));ctx.textAlign='left';
 }
 if(shot.display?.footer){
  ctx.font=`600 ${unit*.05}px sans-serif`;const text=shot.display.footer,tw=ctx.measureText(text).width;
  rounded(ctx,(w-tw)/2-unit*.035,h*.68,tw+unit*.07,unit*.085,unit*.02,'#153f35f2');ctx.textAlign='center';ctx.fillStyle='#e5efb3';ctx.fillText(text,w/2,h*.68+unit*.058);ctx.textAlign='left';
 }
 if(!subtitles)return;
 const text=subtitleAt(shot,time);if(!text)return;
 const cast=CAST.find(c=>c.id===shot.speaker),fs=layout.font;
 ctx.font=`500 ${fs}px sans-serif`;const list=lines(ctx,text,w-pad*3),lh=fs*1.35,bh=lh*list.length+fs*2.05;
 const y=layout.subtitleTop;
 rounded(ctx,pad,y,w-pad*2,bh,unit*.018,'#102e25f7');
 ctx.font=`700 ${fs*.7}px sans-serif`;ctx.fillStyle=cast?.color||'#e5efb3';ctx.fillText((cast?.name||'').toUpperCase(),pad*1.5,y+fs*1.08);
 ctx.font=`500 ${fs}px sans-serif`;ctx.fillStyle='#fff9eb';list.forEach((l,i)=>ctx.fillText(l,pad*1.5,y+fs*2.35+i*lh));
}
