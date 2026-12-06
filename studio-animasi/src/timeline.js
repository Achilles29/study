import {EXPRESSIONS,SHOT_TYPES} from './direction.js';
export const GESTURES=['directed','idle','wave','point','think','celebrate','walk'];
export const CAMERAS=['auto',...SHOT_TYPES];
export function shotAt(episode,time){
  const t=Math.max(0,Math.min(episode.duration-.0001,Number(time)||0));
  return episode.shots.find(s=>t>=s.start&&t<s.start+s.duration)||episode.shots.at(-1);
}
export function srt(episode){
  const stamp=t=>{const ms=Math.round(t*1000);return `${String(Math.floor(ms/3600000)).padStart(2,'0')}:${String(Math.floor(ms/60000)%60).padStart(2,'0')}:${String(Math.floor(ms/1000)%60).padStart(2,'0')},${String(ms%1000).padStart(3,'0')}`;};
  const cues=episode.shots.flatMap(s=>s.subtitles?.length?s.subtitles.map(c=>({start:s.start+c.start,end:s.start+c.end,text:c.text})):[{start:s.start,end:s.start+s.duration,text:s.text}]);
  return cues.map((c,i)=>`${i+1}\n${stamp(c.start)} --> ${stamp(c.end)}\n${c.text}\n`).join('\n');
}
export function validateRecipe(input,episode){
  if(!input||![1,2].includes(input.version)||input.episode!==episode.id||!Array.isArray(input.shots)||input.shots.length>episode.shots.length)throw new Error('Skenario tidak cocok dengan episode ini.');
  if(!['sunset','night'].includes(input.lighting))throw new Error('Pilihan cahaya tidak valid.');
  if(!['landscape','portrait','square'].includes(input.format))throw new Error('Format video tidak valid.');
  const seen=new Set();
  const shots=input.shots.map(s=>{
    if(!s||!episode.shots.some(x=>x.id===s.id)||seen.has(s.id)||!GESTURES.includes(s.gesture)||!SHOT_TYPES.includes(s.camera)||s.expression!==undefined&&s.expression!=='directed'&&!EXPRESSIONS.includes(s.expression))throw new Error('Pengaturan adegan tidak valid.');
    seen.add(s.id);return {id:s.id,gesture:s.gesture,camera:s.camera,expression:s.expression||'directed'};
  });
  for(const shot of episode.shots)if(!seen.has(shot.id)){
    if(!shot.optionalInRecipe)throw new Error('Skenario kehilangan adegan yang diperlukan.');
    shots.push({id:shot.id,camera:shot.camera,gesture:shot.gesture,expression:shot.expression||'directed'});
  }
  return {version:2,episode:episode.id,lighting:input.lighting,format:input.format,shots};
}
