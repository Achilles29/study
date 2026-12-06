export function sliceAudio(buffer,start,duration){
 const first=Math.round(start*buffer.sampleRate),length=Math.round(duration*buffer.sampleRate),result=new AudioBuffer({length,numberOfChannels:buffer.numberOfChannels,sampleRate:buffer.sampleRate});
 for(let c=0;c<buffer.numberOfChannels;c++)result.copyToChannel(buffer.getChannelData(c).subarray(first,first+length),c);return result;
}
export class StudioAudio {
 constructor(episode){this.episode=episode;this.context=null;this.source=null;this.mix=null;this.loading=null;this.clips=new Map();}
 async audition(shot,isCurrent=()=>true){
  const Context=window.AudioContext||window.webkitAudioContext;if(!Context)throw new Error('Audio belum didukung oleh browser ini.');this.context||=new Context();
  if(!this.clips.has(shot.audio)){const r=await fetch(shot.audio);if(!r.ok)throw new Error('Contoh suara belum dapat dimuat.');this.clips.set(shot.audio,await this.context.decodeAudioData(await r.arrayBuffer()));}
  await this.context.resume();if(!isCurrent())return null;this.stop();
  const source=this.context.createBufferSource();source.buffer=this.clips.get(shot.audio);source.connect(this.context.destination);
  const start=this.context.currentTime;source.start(start+shot.voiceOffset);this.source=source;return start;
 }
 async prepare(){if(this.mix)return this.mix;if(this.loading)return this.loading;this.loading=this.build().catch(e=>{this.loading=null;throw e});return this.loading;}
 async build(){
  const Context=window.AudioContext||window.webkitAudioContext;if(!Context)throw new Error('Audio belum didukung oleh browser ini.');this.context||=new Context();
  const decode=async path=>{if(!path)return null;const r=await fetch(path);if(!r.ok)throw new Error('Rekaman belum dapat dimuat.');return this.context.decodeAudioData(await r.arrayBuffer())};
  const [voices,music,effects]=await Promise.all([Promise.all(this.episode.shots.map(s=>decode(s.audio))),decode(this.episode.music),Promise.all((this.episode.sfx||[]).map(s=>decode(s.audio)))]);
  const offline=new OfflineAudioContext(2,Math.ceil(this.episode.duration*48000),48000);
  const add=(buffer,start,level)=>{if(!buffer)return null;const src=offline.createBufferSource(),gain=offline.createGain();src.buffer=buffer;gain.gain.value=level;src.connect(gain).connect(offline.destination);src.start(start);return gain};
  voices.forEach((buffer,i)=>add(buffer,this.episode.shots[i].start+this.episode.shots[i].voiceOffset,.92));
  const musicLevel=this.episode.audioMix?.musicGain??.55,gain=add(music,0,musicLevel);
  if(gain)for(const s of this.episode.shots){if(!s.audio)continue;const start=s.start+s.voiceOffset,end=start+s.voiceDuration;gain.gain.setValueAtTime(musicLevel,Math.max(0,start-.12));gain.gain.linearRampToValueAtTime(musicLevel*.4,start);gain.gain.setValueAtTime(musicLevel*.4,end);gain.gain.linearRampToValueAtTime(musicLevel,Math.min(this.episode.duration,end+.25));}
  effects.forEach((buffer,i)=>add(buffer,this.episode.sfx[i].at,this.episode.sfx[i].gain??.2));
  const mixed=await offline.startRendering();let peak=0;for(let c=0;c<mixed.numberOfChannels;c++)for(const v of mixed.getChannelData(c))peak=Math.max(peak,Math.abs(v));
  if(peak>.94)for(let c=0;c<mixed.numberOfChannels;c++){const a=mixed.getChannelData(c);for(let i=0;i<a.length;i++)a[i]*=.94/peak;}
  this.mix=mixed;return mixed;
 }
 async play(offset){const mix=await this.prepare();await this.context.resume();this.stop();const s=this.context.createBufferSource();s.buffer=mix;s.connect(this.context.destination);s.start(0,Math.max(0,Math.min(offset,mix.duration-.001)));this.source=s;}
 stop(){if(this.source){try{this.source.stop()}catch{}this.source.disconnect();this.source=null}}
}
