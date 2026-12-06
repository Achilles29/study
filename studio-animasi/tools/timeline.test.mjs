import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {shotAt,srt,validateRecipe} from '../src/timeline.js';
import {normalizeEpisode,cueTime,cameraAt,counterAt} from '../src/direction.js';
const raw=JSON.parse(readFileSync(new URL('../episodes/diskon.json',import.meta.url)));const e=normalizeEpisode(raw);
test('conversation has a continuous timeline and all seven characters remain available',async()=>{
 const {CAST}=await import('../src/characters.js');assert.equal(CAST.length,7);assert.deepEqual([...new Set(e.shots.map(s=>s.speaker))].sort(),['bima','nara','pijar']);
 let end=0;for(const s of e.shots){assert.ok(Math.abs(s.start-end)<.002);assert.ok(s.duration>=s.voiceDuration);end=s.start+s.duration;}assert.ok(Math.abs(end-e.duration)<.002);
});
test('seeking lands on the right shot, including limits and exact boundaries',()=>{
 assert.equal(shotAt(e,-50),e.shots[0]);assert.equal(shotAt(e,Infinity),e.shots.at(-1));
 for(const s of e.shots)assert.equal(shotAt(e,s.start+.001).id,s.id);
 assert.equal(shotAt(e,e.duration),e.shots.at(-1));
});
test('recipe rejects duplicate shots, foreign episodes and unexpected settings; discards extra fields',()=>{
 const recipe={version:1,episode:e.id,lighting:'sunset',format:'portrait',shots:e.shots.map(({id,camera,gesture})=>({id,camera,gesture}))};
 assert.equal(validateRecipe(recipe,e).shots.length,e.shots.length);
 assert.throws(()=>validateRecipe({...recipe,episode:'different'},e));
 assert.throws(()=>validateRecipe({...recipe,shots:recipe.shots.map(()=>recipe.shots[0])},e));
 assert.throws(()=>validateRecipe({...recipe,format:'bad'},e));
 assert.equal(validateRecipe({...recipe,audio:'https://untrusted.example'},e).audio,undefined);
});
test('SRT contains the actual spoken script and stable timestamps',()=>{
 const out=srt(e);assert.match(srt({shots:[{start:1.25,duration:2,text:'Halo',subtitles:[{start:.1,end:1.5,text:'Halo'}]}]}),/00:00:01,350 --> 00:00:02,750/);assert.ok(out.includes(e.shots[0].subtitles[0].text));assert.equal(out.match(/ --> /g).length,e.shots.reduce((n,s)=>n+s.subtitles.length,0));
});
test('every new voice has a measured, finite envelope including speech and silence',()=>{
 for(const shot of e.shots){
  assert.equal(shot.voiceId,e.voiceCast[shot.speaker].voiceId);
  assert.ok(Math.abs(shot.envelope.length/30-shot.voiceDuration)<.05);
  assert.ok(shot.envelope.every(x=>Number.isFinite(x)&&x>=0&&x<=1));
  assert.ok(shot.envelope.some(x=>x>.7));assert.ok(shot.envelope.some(x=>x<.03));
  const wav=readFileSync(new URL('../'+shot.audio,import.meta.url));assert.equal(wav.subarray(0,4).toString(),'RIFF');
 }
});
test('all rigs reset their mouth at silent and non-speaking frames',async()=>{
 const {makeCharacter,animateCharacter}=await import('../src/characters.js');
 for(const id of ['pijar','cipta','tegar','rukun','waskita','bima','nara']){
  const a=makeCharacter(id);animateCharacter(a,2,{speaking:true,energy:.8});assert.equal(a.open.visible,true);
  animateCharacter(a,3,{speaking:true,energy:0});assert.equal(a.open.visible,false);assert.equal(a.smile.visible,true);
  animateCharacter(a,4,{speaking:false,energy:1});assert.equal(a.open.visible,false);
  a.root.traverse(n=>{if(n.geometry){const p=n.geometry.attributes.position;assert.ok(p.array.every(Number.isFinite));}});
 }
});

test('word cues and voice offsets stay inside each conversational shot',()=>{
 for(const shot of e.shots){
  assert.ok(shot.voiceOffset>=0&&shot.voiceOffset+shot.voiceDuration<=shot.duration+.002);
  for(const word of shot.words||[])assert.ok(word.start>=0&&word.end>=word.start&&word.end<=shot.voiceDuration+.01);
 }
});
test('speech is silent outside each recording; gestures anticipate their authored cue and settle',async()=>{
 const {speechAt,cueWeight}=await import('../src/performance.js');
 for(const shot of e.shots){const offset=shot.voiceOffset;assert.equal(speechAt(shot,shot.start+offset-.001).speaking,false);assert.equal(speechAt(shot,shot.start+offset+shot.voiceDuration+.001).speaking,false);}
 const cue={time:2,duration:1,intensity:.8};assert.equal(cueWeight(1,cue),0);assert.ok(cueWeight(1.95,cue)>0);assert.equal(cueWeight(2,cue),.8);assert.equal(cueWeight(3.1,cue),0);
});
test('rig poses are deterministic after seeking and include articulated elbows',async()=>{
 const {makeCharacter,animateCharacter}=await import('../src/characters.js');
 const {actorPerformance}=await import('../src/performance.js');
 const actor=makeCharacter('bima');assert.ok(actor.arms.every(a=>a.userData.elbow));
 const snapshot=()=>[...actor.head.rotation.toArray().slice(0,3),...actor.arms.flatMap(a=>[...a.rotation.toArray().slice(0,3),...a.userData.elbow.rotation.toArray().slice(0,3)])];
 const at=t=>animateCharacter(actor,t,actorPerformance('bima',t,e.shots[0]));
 at(.8);const before=snapshot();at(10);at(.8);assert.deepEqual(snapshot(),before);
});

test('export cancellation releases a pending encoder and preserves ordinary errors',async()=>{
 const {withAbort}=await import('../src/export.js');
 const controller=new AbortController(),pending=withAbort(new Promise(()=>{}),controller.signal);
 controller.abort();await assert.rejects(pending,{name:'AbortError'});
 assert.equal(await withAbort(Promise.resolve(42),new AbortController().signal),42);
 await assert.rejects(withAbort(Promise.reject(new Error('encoder failed')),new AbortController().signal),/encoder failed/);
});

test('direction schema rejects remote assets, invalid actor cues, broken clocks and sliding staging',()=>{
 for(const mutate of [x=>x.shots[0].audio='https://example.com/a.wav',x=>x.shots[1].start+=1,x=>x.shots[0].acting[0].at={word:'nonexistent'},x=>{x.shots[0].transition={type:'move',duration:.5};x.shots[0].actors.bima.position=[1,1,1]},x=>x.shots[0].actors.bima.expression='javascript:alert(1)']){const invalid=structuredClone(raw);mutate(invalid);assert.throws(()=>normalizeEpisode(invalid));}
 assert.equal(raw.shots[0].acting[0].time,undefined);
});
test('the same counter state is recovered after arbitrary seeking and math causes precede results',()=>{
 const first=e.shots.find(s=>s.events.some(e=>e.type==='remove')),event=first.events[0],t=first.start+event.time;
 assert.equal(counterAt(e,'harga',t-.001).count,100);assert.equal(counterAt(e,'harga',t+event.duration+.001).count,50);
 const end=counterAt(e,'harga',e.duration);assert.equal(end.count,40);counterAt(e,'harga',1);assert.deepEqual(counterAt(e,'harga',e.duration),end);
 const different={...e,props:[{id:'blocks',type:'counter',total:8,initial:8,unitValue:1}],shots:[{start:0,events:[{type:'remove',prop:'blocks',from:8,to:5,time:1,duration:.5}]}]};assert.equal(counterAt(different,'blocks',2).count,5);
});
test('camera plans use timed cuts and ratio-specific composition, with manual overrides',()=>{
 const close=e.shots.find(s=>s.id==='shot-2');assert.equal(cameraAt(close,close.start,'portrait').type,'two');assert.equal(cameraAt(close,close.start+close.duration-.01,'portrait').type,'reaction');
 const ending=e.shots.at(-1),t=e.duration-.1;assert.notDeepEqual(cameraAt(ending,t,'portrait').position,cameraAt(ending,t,'landscape').position);assert.equal(cameraAt(ending,t,'portrait','two').type,'two');
});
test('legacy episode and version-1 saved settings still load without permitting arbitrary content',()=>{
 const old={id:'legacy',duration:2,shots:[{id:'a',start:0,duration:2,speaker:'bima',text:'Contoh',voiceDuration:1,voiceOffset:.1,gesture:'idle',camera:'wide',demo:8,envelope:[.5]}]};const adapted=normalizeEpisode(old);assert.equal(adapted.schemaVersion,2);assert.equal(adapted.props[0].initial,8);
 const recipe={version:1,episode:old.id,format:'square',lighting:'sunset',shots:[{id:'a',gesture:'idle',camera:'wide',audio:'https://example.com/bad.wav'}]};assert.equal(validateRecipe(recipe,adapted).shots[0].audio,undefined);
});

test('manual facial expression stays independent of speech and authored hand gestures',async()=>{
 const {actorPerformance}=await import('../src/performance.js');const shot={...e.shots[0],expression:'surprised'},p=actorPerformance(shot.speaker,shot.start+shot.acting[0].time,shot);assert.deepEqual(p.expressions,[{name:'surprised',weight:1}]);assert.ok(p.actions.length>0);
});


test('every character has a different validated native voice and a local audition',()=>{
 assert.equal(Object.keys(e.voiceCast).length,7);assert.equal(new Set(Object.values(e.voiceCast).map(c=>c.voiceId)).size,7);
 for(const [id,c] of Object.entries(e.voiceCast)){assert.equal(c.sample.speaker,id);assert.equal(c.sample.voiceId,c.voiceId);assert.equal(readFileSync(new URL('../'+c.sample.audio,import.meta.url)).subarray(0,4).toString(),'RIFF');}
 for(const mutate of [x=>x.voiceCast.pijar.voiceId=x.voiceCast.nara.voiceId,x=>x.voiceCast.pijar.sample.audio='https://example.com/a.wav',x=>x.voiceCast.pijar.sample.envelope=[NaN],x=>x.shots[0].voiceId=x.voiceCast.nara.voiceId]){const invalid=structuredClone(raw);mutate(invalid);assert.throws(()=>normalizeEpisode(invalid));}
});
test('previous nine-shot recipes retain settings while the new optional opening gets its defaults',()=>{
 const recipe={version:2,episode:e.id,format:'portrait',lighting:'sunset',shots:e.shots.filter(s=>!s.optionalInRecipe).map(({id,camera,gesture,expression})=>({id,camera,gesture,expression}))};
 const imported=validateRecipe(recipe,e);assert.equal(imported.shots.length,e.shots.length);assert.equal(imported.shots.find(s=>s.id==='hook').camera,e.shots[0].camera);
 assert.throws(()=>validateRecipe({...recipe,shots:recipe.shots.slice(1)},e));
});
