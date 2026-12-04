import {CAST} from './characters.js';
function lines(ctx,text,maxWidth){
  const out=[];let line='';for(const word of text.split(' ')){const next=line?line+' '+word:word;if(ctx.measureText(next).width>maxWidth&&line){out.push(line);line=word;}else line=next;}if(line)out.push(line);return out;
}
function rounded(ctx,x,y,w,h,r,fill){ctx.fillStyle=fill;ctx.beginPath();ctx.roundRect(x,y,w,h,r);ctx.fill();}
export function composite(ctx,source,{time,shot,episode,explore,focus,welcome=false,subtitles=true}){
  const w=ctx.canvas.width,h=ctx.canvas.height,portrait=w/h<.8,u=Math.min(w/1280,h/720),pad=w*.045;
  ctx.clearRect(0,0,w,h);ctx.drawImage(source,0,0,w,h);
  const gradient=ctx.createLinearGradient(0,0,0,h);gradient.addColorStop(0,'#0b2e1d44');gradient.addColorStop(.25,'#00000000');gradient.addColorStop(.6,'#00000000');gradient.addColorStop(1,'#08291cbb');ctx.fillStyle=gradient;ctx.fillRect(0,0,w,h);
  ctx.textAlign='left';ctx.textBaseline='alphabetic';
  const font=portrait?w*.025:14*u;ctx.font=`600 ${font}px sans-serif`;ctx.fillStyle='#fff4d4';ctx.fillText('✦  PROJECT PINTAR',pad,h*.07);
  ctx.textAlign='right';ctx.font=`${font*.78}px sans-serif`;ctx.fillStyle='#fff6dabb';ctx.fillText('STUDIO CERITA',w-pad,h*.07);ctx.textAlign='left';
  if(welcome){
    const fontSize=portrait?w*.105:57*u;
    ctx.fillStyle='#fff4d6';ctx.font=`${fontSize}px Georgia`;ctx.fillText('Rumah Pintar.',pad,h*.81);
    ctx.font=`${portrait?w*.034:18*u}px sans-serif`;ctx.fillStyle='#ecedc6';ctx.fillText('Satu dunia, banyak kemungkinan.',pad,h*.87);
    return;
  }
  if(explore){
    const character=CAST.find(c=>c.id===focus);
    if(character){ctx.fillStyle=character.color;ctx.font=`${portrait?w*.09:48*u}px Georgia`;ctx.fillText(character.name,pad,h*.81);ctx.fillStyle='#fff1d0';ctx.font=`${portrait?w*.035:18*u}px sans-serif`;ctx.fillText(character.trait,pad,h*.87);}
    else{ctx.font=`${portrait?w*.05:25*u}px Georgia`;ctx.fillStyle='#fff5dc';ctx.fillText('Tempat tumbuhnya rasa ingin tahu.',pad,h*.86);}
    return;
  }
  if(!shot)return;
  const cast=CAST.find(c=>c.id===shot.speaker),math=!!shot.demo;
  // Mathematical working is composited as crisp text, independent of 3D lighting.
  if(math||shot.id==='shot-7'){
    const fs=portrait?w*.048:29*u;ctx.font=`600 ${fs}px sans-serif`;
    const textLines=lines(ctx,shot.caption,w-pad*3);const lh=fs*1.35,boxHeight=textLines.length*lh+pad*.55;
    rounded(ctx,pad,h*.11,w-pad*2,boxHeight,12*u,'#123b31ed');ctx.fillStyle='#e9e9ab';ctx.textAlign='center';textLines.forEach((line,i)=>ctx.fillText(line,w/2,h*.11+pad*.27+fs+i*lh));ctx.textAlign='left';
  }
  if(!subtitles)return;
  const fontSize=portrait?w*.037:21*u;ctx.font=`500 ${fontSize}px sans-serif`;
  const contentWidth=portrait?w-pad*3:w*.78,textLines=lines(ctx,shot.text,contentWidth),lineHeight=fontSize*1.42;
  const cardWidth=portrait?w-pad*2:Math.min(w-pad*2,contentWidth+pad*1.1),cardHeight=textLines.length*lineHeight+fontSize*2.2;
  const x=(w-cardWidth)/2,y=h-(portrait?h*.12:h*.055)-cardHeight;
  rounded(ctx,x,y,cardWidth,cardHeight,12*u,'#102e25ed');
  ctx.fillStyle=cast.color;ctx.font=`700 ${fontSize*.70}px sans-serif`;ctx.fillText(cast.name.toUpperCase(),x+pad*.5,y+fontSize*1.25);
  ctx.font=`500 ${fontSize}px sans-serif`;ctx.fillStyle='#fff7e1';textLines.forEach((line,i)=>ctx.fillText(line,x+pad*.5,y+fontSize*2.5+i*lineHeight));
  if(shot.id==='shot-9'){
    ctx.textAlign='center';ctx.font=`${portrait?w*.05:32*u}px Georgia`;ctx.fillStyle='#fff5ce';ctx.fillText('projectpintar.com',w/2,portrait?h*.64:h*.60);ctx.textAlign='left';
  }
}
