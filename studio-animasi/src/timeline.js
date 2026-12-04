export const GESTURES=['idle','wave','point','think','celebrate','walk'];
export const CAMERAS=['auto','wide','close','top','eye'];
export function shotAt(episode,time){
  const t=Math.max(0,Math.min(episode.duration-.0001,Number(time)||0));
  return episode.shots.find(s=>t>=s.start&&t<s.start+s.duration)||episode.shots.at(-1);
}
export function srt(episode){
  const stamp=t=>{const ms=Math.round(t*1000);return `${String(Math.floor(ms/3600000)).padStart(2,'0')}:${String(Math.floor(ms/60000)%60).padStart(2,'0')}:${String(Math.floor(ms/1000)%60).padStart(2,'0')},${String(ms%1000).padStart(3,'0')}`;};
  return episode.shots.map((s,i)=>`${i+1}\n${stamp(s.start)} --> ${stamp(s.start+s.duration)}\n${s.text}\n`).join('\n');
}
export function validateRecipe(input,episode){
  if(!input||input.version!==1||input.episode!==episode.id||!Array.isArray(input.shots)||input.shots.length!==episode.shots.length)throw new Error('Berkas bukan skenario episode Diskon versi 1.');
  if(!['sunset','night'].includes(input.lighting))throw new Error('Pilihan cahaya tidak valid.');
  if(!['landscape','portrait','square'].includes(input.format))throw new Error('Format video tidak valid.');
  const seen=new Set();
  const shots=input.shots.map(s=>{
    if(!s||!episode.shots.some(x=>x.id===s.id)||seen.has(s.id)||!GESTURES.includes(s.gesture)||!['wide','close','top','eye'].includes(s.camera))throw new Error('Pengaturan adegan tidak valid.');
    seen.add(s.id);return {id:s.id,gesture:s.gesture,camera:s.camera};
  });
  return {version:1,episode:episode.id,lighting:input.lighting,format:input.format,shots};
}
