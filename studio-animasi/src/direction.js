// Data-only direction: absolute-time evaluation shared by preview, seeking and export.
export const EXPRESSIONS=['neutral','curious','doubt','surprised','thinking','understood','happy','disappointed'];
export const SHOT_TYPES=['directed','wide','two','close','reaction','detail','top','eye'];
export const FORMATS=['portrait','landscape','square'];
export const ACTOR_IDS=['pijar','cipta','tegar','rukun','waskita','bima','nara'];
const finite=x=>typeof x==='number'&&Number.isFinite(x);
const textKey=s=>String(s).toLowerCase().replace(/[^\p{L}\p{N}]/gu,'');
const safeAsset=p=>typeof p==='string'&&/^assets\/audio\/[a-zA-Z0-9_-]+\.wav$/.test(p);
export const clamp=(n,a=0,b=1)=>Math.max(a,Math.min(b,n));
export const ease=n=>{n=clamp(n);return n*n*(3-2*n)};
export function cueTime(shot,at=0){
 if(finite(at))return at;
 if(at?.end)return shot.voiceOffset+shot.voiceDuration+(at.offset||0);
 const hits=(shot.words||[]).filter(w=>textKey(w.text)===textKey(at?.word));
 const word=hits[(at?.occurrence||1)-1];
 if(!word)throw new Error(`Kata cue tidak ditemukan: ${shot.id} / ${at?.word}`);
 return shot.voiceOffset+word.start+(at.offset||0);
}
function vector(v){return Array.isArray(v)&&v.length===3&&v.every(n=>finite(n)&&Math.abs(n)<50)}
export function normalizeEpisode(input){
 if(!input||!Array.isArray(input.shots)||!input.shots.length||input.shots.length>100)throw new Error('Episode tidak memiliki adegan yang valid.');
 const e=structuredClone(input);if(![undefined,1,2].includes(e.schemaVersion))throw new Error('Versi episode belum didukung.');
 const legacy=e.schemaVersion!==2;e.schemaVersion=2;e.props||=[];e.staging||={};
 if(e.voiceCast){
  const voices=new Set();
  for(const [id,c] of Object.entries(e.voiceCast)){
   if(!ACTOR_IDS.includes(id)||!c||typeof c.voiceId!=='string'||!c.voiceId.match(/^[a-z]{2}-[A-Z]{2}-[A-Za-z]+Neural$/)||voices.has(c.voiceId))throw new Error('Setiap karakter harus mempunyai identitas suara berbeda.');
   voices.add(c.voiceId);const s=c.sample;
   if(!s||s.speaker!==id||s.voiceId!==c.voiceId||!safeAsset(s.audio))throw new Error('Contoh suara karakter tidak valid.');
   normalizeEpisode({schemaVersion:2,id:'voice-sample',duration:s.duration,shots:[{...s,start:0}]});
  }
  for(const s of e.shots)if(!e.voiceCast[s.speaker]||s.voiceId!==e.voiceCast[s.speaker].voiceId)throw new Error('Suara dialog tidak cocok dengan identitas karakter.');
 }
 if(e.music&&!safeAsset(e.music))throw new Error('Aset musik harus berupa rekaman lokal.');
 for(const [id,p] of Object.entries(e.staging))if(!ACTOR_IDS.includes(id)||!vector(p))throw new Error('Posisi karakter tidak valid.');
 if(legacy&&e.shots.some(s=>s.demo))e.props.push({id:'legacy-counter',type:'counter',total:Math.max(...e.shots.map(s=>s.demo||0)),initial:Math.max(...e.shots.map(s=>s.demo||0)),unitValue:1000,prefix:'Rp',title:'Harga'});
 for(const range of [e.previewRange,e.openingRange])if(range&&(!finite(range.start)||!finite(range.duration)||range.start<0||range.duration<=0||range.start+range.duration>e.duration+.001))throw new Error('Potongan preview tidak valid.');
 for(const effect of e.sfx||[])if(!safeAsset(effect.audio)||!finite(effect.at)||effect.at<0||effect.at>=e.duration||effect.gain!==undefined&&(!finite(effect.gain)||effect.gain<0||effect.gain>1))throw new Error('Efek suara tidak valid.');
 const props=new Map();for(const p of e.props){if(props.has(p.id)||p.type!=='counter'||!Number.isInteger(p.total)||p.total<1||p.total>200||!finite(p.initial)||p.initial<0||p.initial>p.total||!finite(p.unitValue)||p.unitValue<=0)throw new Error('Properti penghitung tidak valid.');props.set(p.id,p);}
 let cursor=0,legacyCount=e.props[0]?.initial;const ids=new Set();
 for(const s of e.shots){
  if(!s.id||ids.has(s.id)||!ACTOR_IDS.includes(s.speaker)||!finite(s.duration)||s.duration<=0||s.duration>60||!finite(s.start)||Math.abs(s.start-cursor)>.003)throw new Error('Urutan/waktu adegan tidak valid.');ids.add(s.id);cursor+=s.duration;
  if(s.listener&&!ACTOR_IDS.includes(s.listener))throw new Error('Pendengar tidak dikenal.');
  s.voiceOffset??=.18;s.voiceDuration??=0;s.words||=[];s.envelope||=[];
  if(s.audio&&!safeAsset(s.audio))throw new Error('Audio harus berupa rekaman lokal.');
  if(!finite(s.voiceOffset)||!finite(s.voiceDuration)||s.voiceOffset<0||s.voiceDuration<0||s.voiceOffset+s.voiceDuration>s.duration+.005)throw new Error('Rekaman melampaui durasi adegan.');
  if(s.envelope.some(x=>!finite(x)||x<0||x>1)||s.words.some(w=>!finite(w.start)||!finite(w.end)||w.start<0||w.end<w.start||w.end>s.voiceDuration+.02))throw new Error('Penanda suara tidak valid.');
  s.actors||={};s.acting||=[];s.events||=[];s.camera||='wide';s.transition||={type:'cut'};s.display||={};
  if(!SHOT_TYPES.includes(s.camera)||!['cut','move'].includes(s.transition.type))throw new Error('Jenis kamera/transisi tidak valid.');
  if(s.transition.type==='move'&&(!finite(s.transition.duration)||s.transition.duration<=0||s.transition.duration>s.duration))throw new Error('Durasi transisi tidak valid.');
  if(legacy){
   s.display={...s.display,note:s.demo?s.caption:'',footer:s===e.shots.at(-1)?(e.website||'projectpintar.com'):''};
   if(s.demo){s.camera='detail';s.prop='legacy-counter';if(s.demo!==legacyCount)s.events.push({type:'remove',prop:s.prop,from:legacyCount,to:s.demo,at:.3,duration:1,label:s.caption});legacyCount=s.demo;}
  }
  for(const [id,a] of Object.entries(s.actors)){
   if(!ACTOR_IDS.includes(id)||a.position&&!vector(a.position)||a.expression&&!EXPRESSIONS.includes(a.expression)||a.lookAt&&!ACTOR_IDS.includes(a.lookAt)&&!props.has(a.lookAt)&&a.lookAt!=='camera')throw new Error('Arahan karakter tidak valid.');
   if(a.position&&s.transition.type!=='cut')throw new Error('Perubahan posisi memerlukan cut; belum tersedia locomotion.');
  }
  for(const a of s.acting){
   a.time=cueTime(s,a.at);a.duration??=.8;a.intensity??=.7;
   if(!ACTOR_IDS.includes(a.actor)||!finite(a.time)||a.time<0||a.time>=s.duration||!finite(a.duration)||a.duration<=0||a.duration>10||!finite(a.intensity)||a.intensity<0||a.intensity>1||a.expression&&!EXPRESSIONS.includes(a.expression)||a.gesture&&!['idle','wave','point','think','celebrate','beat'].includes(a.gesture)||a.lookAt&&!ACTOR_IDS.includes(a.lookAt)&&!props.has(a.lookAt)&&a.lookAt!=='camera')throw new Error('Cue akting tidak valid.');
  }
  for(const event of s.events){
   const p=props.get(event.prop);event.time=cueTime(s,event.at);
   if(!p||!['remove','highlight','reset'].includes(event.type)||!finite(event.time)||event.time<0||event.time>s.duration||!finite(event.duration)||event.duration<=0||event.time+event.duration>s.duration+.02)throw new Error('Kejadian visual melampaui adegan.');
   if(event.type==='remove'&&(!Number.isInteger(event.from)||!Number.isInteger(event.to)||event.to<0||event.from>p.total||event.from<event.to))throw new Error('Jumlah pengurangan tidak valid.');
   if(event.type==='highlight'&&(!Number.isInteger(event.count)||event.count<0||event.count>p.total))throw new Error('Sorotan penghitung tidak valid.');
   if(event.type==='reset'&&(!Number.isInteger(event.count)||event.count<0||event.count>p.total))throw new Error('Reset penghitung tidak valid.');
  }
  for(const c of s.subtitles||[])if(typeof c.text!=='string'||c.text.length>200||!finite(c.start)||!finite(c.end)||c.start<0||c.end<=c.start||c.end>s.duration+.001)throw new Error('Subtitle tidak valid.');
  s.cameraPlan||=[];
  for(const c of s.cameraPlan){
   c.time=cueTime(s,c.at);c.transition??='cut';
   if(!SHOT_TYPES.includes(c.type)||c.type==='directed'||!finite(c.time)||c.time<0||c.time>s.duration||!['cut','move'].includes(c.transition)||c.focus&&!ACTOR_IDS.includes(c.focus)||c.cast&&(!Array.isArray(c.cast)||c.cast.some(id=>!ACTOR_IDS.includes(id))))throw new Error('Rencana kamera tidak valid.');
   if(c.transition==='move'&&(!finite(c.duration)||c.duration<=0||c.time+c.duration>s.duration))throw new Error('Gerak kamera melampaui adegan.');
   for(const [ratio,f] of Object.entries(c.framing||{}))if(!FORMATS.includes(ratio)||f.position&&!vector(f.position)||f.target&&!vector(f.target)||f.lens!==undefined&&(!finite(f.lens)||f.lens<18||f.lens>85))throw new Error('Framing tidak valid.');
  }
  s.cameraPlan.sort((a,b)=>a.time-b.time);s.events.sort((a,b)=>a.time-b.time);
  if(s.prop&&!props.has(s.prop))throw new Error('Properti adegan tidak dikenal.');
 }
 const counts=new Map(e.props.map(p=>[p.id,p.initial]));
 for(const s of e.shots)for(const event of s.events){const n=counts.get(event.prop);if(event.type==='remove'){if(event.from!==n)throw new Error('Jumlah awal kejadian tidak cocok dengan keadaan properti.');counts.set(event.prop,event.to);}if(event.type==='highlight'&&event.count>n)throw new Error('Sorotan melebihi jumlah yang tersisa.');if(event.type==='reset')counts.set(event.prop,event.count);}
 if(!finite(e.duration)||Math.abs(cursor-e.duration)>.005)throw new Error('Durasi episode tidak cocok.');
 return e;
}
export function cameraAt(shot,time,format='landscape',override='auto'){
 const mode=override==='auto'?(shot?.camera||'wide'):override;
 const plan=mode==='directed'?shot.cameraPlan.filter(c=>c.time<=time-shot.start+.00001):[];
 const c=plan.at(-1)||{type:mode==='directed'?'two':mode};
 return {...c,...c.framing?.[format],focus:c.focus||shot?.speaker,atTime:c.time??0};
}
export function counterAt(episode,propId,time){
 const p=episode.props?.find(p=>p.id===propId);if(!p)return null;
 const state={...p,count:p.initial,from:p.initial,to:p.initial,progress:1,highlight:0,label:p.title||'',removed:0};
 for(const shot of episode.shots)for(const event of shot.events||[]){
  if(event.prop!==propId||time<shot.start+event.time)continue;
  const elapsed=time-shot.start-event.time,progress=ease(elapsed/event.duration);
  if(event.type==='remove')Object.assign(state,{from:event.from,to:event.to,count:progress>=1?event.to:event.from,progress,removed:event.from-event.to,highlight:0,label:event.label||''});
  if(event.type==='highlight')Object.assign(state,{highlight:event.count,label:event.label||state.label});
  if(event.type==='reset')Object.assign(state,{from:event.count,to:event.count,count:event.count,progress:1,highlight:0,label:event.label||state.label});
 }
 return state;
}
export function subtitleAt(shot,time){
 const cues=shot.subtitles;if(!cues?.length)return shot.text||'';
 const local=time-shot.start;return cues.find(c=>local>=c.start&&local<c.end)?.text||'';
}
