import {clamp,ease} from './direction.js';
export {clamp,ease};
export const pulse=(t,center,width)=>{const x=Math.abs((t-center)/width);return x<1?1-ease(x):0};
export function speechAt(shot,time){
 if(!shot)return {energy:0,speaking:false,mouthWidth:1};
 const local=time-shot.start-(shot.voiceOffset??.18),speaking=local>=0&&local<shot.voiceDuration;
 const at=local*30,i=Math.floor(at),f=at-i,env=shot.envelope||[];
 const energy=speaking?(env[i]||0)*(1-f)+(env[i+1]||0)*f:0;
 const word=shot.words?.find(w=>local>=w.start&&local<w.end);
 const letter=word?.text.toLowerCase()[Math.min(word.text.length-1,Math.floor(clamp((local-word.start)/(word.end-word.start||1))*word.text.length))];
 const mouthWidth=letter&&/[ou]/.test(letter)?.7:letter&&/[ei]/.test(letter)?1.15:1;
 return {energy,speaking,mouthWidth,local};
}
export function cueWeight(local,cue){
 const start=cue.time-(cue.anticipation??.16),end=cue.time+cue.duration;
 return ease((local-start)/Math.max(.05,cue.anticipation??.16))*(1-ease((local-(end-.32))/.32))*(cue.intensity??1);
}
export function actorPerformance(id,time,shot,previous=null,next=null){
 const active=id===shot?.speaker,local=shot?time-shot.start:0,voice=speechAt(shot,time),setting=shot?.actors?.[id]||{};
 const override=active&&shot.expression&&shot.expression!=='directed';
 const baseExpression=override?shot.expression:(setting.expression||'neutral');
 let lookAt=setting.lookAt||(active?shot?.listener:shot?.speaker),response=0,accent=0;
 const actions=[],expressions=[];
 for(const cue of shot?.acting||[]){
  if(cue.actor!==id)continue;const weight=cueWeight(local,cue);if(weight<=0)continue;
  if(cue.expression&&!override)expressions.push({name:cue.expression,weight});
  if(cue.lookAt&&weight>.25)lookAt=cue.lookAt;
  if(cue.gesture&&(!active||shot.gesture==='directed'))actions.push({gesture:cue.gesture,weight,time:local-cue.time,target:cue.target});
  if(cue.nod)response+=weight*pulse(local-cue.time,.2,.28);
  if(cue.accent)accent+=weight*pulse(local-cue.time,.1,.25);
 }
 if(active&&shot?.gesture&&shot.gesture!=='directed')actions.push({gesture:shot.gesture,weight:ease(local/.3)*(1-ease((local-shot.duration+.35)/.35)),time:local});
 const used=Math.min(1,expressions.reduce((n,c)=>n+c.weight,0));expressions.unshift({name:baseExpression,weight:1-used});
 return {speaking:active&&voice.speaking,energy:active?voice.energy:0,mouthWidth:active?voice.mouthWidth:1,actions,expressions,response,accent,lookAt,localTime:local,gesture:'idle'};
}
