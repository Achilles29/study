export const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
export const ease=x=>{x=clamp(x);return x*x*(3-2*x);};
export const pulse=(t,center,width)=>{const x=Math.abs((t-center)/width);return x<1?1-ease(x):0;};
export function speechAt(shot,time){
  if(!shot)return {energy:0,speaking:false,mouthWidth:1};
  const local=time-shot.start-(shot.voiceOffset??.18),speaking=local>=0&&local<shot.voiceDuration;
  const at=local*30,i=Math.floor(at),f=at-i,env=shot.envelope||[];
  const energy=speaking?(env[i]||0)*(1-f)+(env[i+1]||0)*f:0;
  const word=shot.words?.find(w=>local>=w.start&&local<w.end);
  const letter=word?.text.toLowerCase()[Math.min(word.text.length-1,Math.floor(clamp((local-word.start)/(word.end-word.start||1))*word.text.length))];
  const mouthWidth=letter&&/[ou]/.test(letter)?.68:letter&&/[ei]/.test(letter)?1.2:1;
  return {energy,speaking,mouthWidth,local};
}
// Performance is a function of timeline time, never accumulated frame state.
export function actorPerformance(id,time,shot,previous=null,next=null){
  const active=id===shot?.speaker,local=shot?time-shot.start:0,remaining=shot?shot.start+shot.duration-time:0;
  const voice=speechAt(shot,time),actions=[];
  if(active)actions.push({gesture:shot.gesture,weight:ease(local/.32),time:local});
  if(previous?.speaker===id&&local<.45)actions.push({gesture:previous.gesture,weight:1-ease(local/.45),time:time-previous.start});
  const preparing=next?.speaker===id?ease(1-remaining/.32):0;
  const listener=shot?.listener||(['bima','nara'].includes(shot?.speaker)?(shot.speaker==='bima'?'nara':'bima'):'bima');
  const involved=active||id===listener;
  const response=!active&&id===listener?pulse(local,Math.min(shot.duration*.55,1.8),.55):0;
  return {speaking:active&&voice.speaking,energy:active?voice.energy:0,mouthWidth:voice.mouthWidth,actions,preparing,response,
    attention:involved?1:.45,lookAt:active?listener:shot?.speaker,gesture:active?shot.gesture:'idle',localTime:local};
}
