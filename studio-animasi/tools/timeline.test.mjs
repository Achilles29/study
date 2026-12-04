import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {shotAt,srt,validateRecipe} from '../src/timeline.js';
const e=JSON.parse(readFileSync(new URL('../episodes/diskon.json',import.meta.url)));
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
 assert.equal(validateRecipe(recipe,e).shots.length,9);
 assert.throws(()=>validateRecipe({...recipe,episode:'different'},e));
 assert.throws(()=>validateRecipe({...recipe,shots:recipe.shots.map(()=>recipe.shots[0])},e));
 assert.throws(()=>validateRecipe({...recipe,format:'bad'},e));
 assert.equal(validateRecipe({...recipe,audio:'https://untrusted.example'},e).audio,undefined);
});
test('SRT contains the actual spoken script and stable timestamps',()=>{
 const out=srt(e);assert.match(out,/00:00:00,000 -->/);assert.ok(out.includes(e.shots[0].text));assert.equal(out.match(/ --> /g).length,9);
});
test('every new voice has a measured, finite envelope including speech and silence',()=>{
 for(const shot of e.shots){
  assert.match(shot.voiceId,/^id-ID-(Ardi|Gadis)Neural$/);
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
test('performance keeps speech silent outside the WAV and releases gestures at handoffs',async()=>{
 const {speechAt,actorPerformance}=await import('../src/performance.js');
 for(let i=0;i<e.shots.length;i++){
  const shot=e.shots[i],offset=shot.voiceOffset??.18;
  assert.equal(speechAt(shot,shot.start+offset-.001).speaking,false);
  assert.equal(speechAt(shot,shot.start+offset+shot.voiceDuration+.001).speaking,false);
  if(i){const previous=e.shots[i-1],before=actorPerformance(previous.speaker,shot.start-.001,previous,e.shots[i-2],shot),after=actorPerformance(previous.speaker,shot.start+.001,shot,previous,e.shots[i+1]);assert.ok(Math.abs(before.actions[0].weight-after.actions[0].weight)<.001);}
 }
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
