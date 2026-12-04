export class StudioAudio {
  constructor(episode){this.episode=episode;this.context=null;this.source=null;this.mix=null;this.loading=null;}
  async prepare(){
    if(this.mix)return this.mix;
    if(this.loading)return this.loading;
    this.loading=this.build().catch(e=>{this.loading=null;throw e;});return this.loading;
  }
  async build(){
    const Context=window.AudioContext||window.webkitAudioContext;
    if(!Context)throw new Error('Audio belum didukung oleh browser ini.');
    this.context||=new Context();
    const decode=async path=>{const r=await fetch(path);if(!r.ok)throw new Error('Suara belum berhasil dimuat. Coba lagi.');return this.context.decodeAudioData(await r.arrayBuffer());};
    const [voices,music]=await Promise.all([Promise.all(this.episode.shots.map(s=>decode(s.audio))),decode(this.episode.music)]);
    const offline=new OfflineAudioContext(2,Math.ceil(this.episode.duration*48000),48000);
    const add=(buffer,start,gainValue)=>{const src=offline.createBufferSource(),gain=offline.createGain();src.buffer=buffer;gain.gain.value=gainValue;src.connect(gain).connect(offline.destination);src.start(start);};
    voices.forEach((buffer,i)=>add(buffer,this.episode.shots[i].start+(this.episode.shots[i].voiceOffset??.18),.88));add(music,0,.7);
    const mixed=await offline.startRendering();let peak=0;for(let c=0;c<mixed.numberOfChannels;c++)for(const v of mixed.getChannelData(c))peak=Math.max(peak,Math.abs(v));
    if(peak>.94)for(let c=0;c<mixed.numberOfChannels;c++){const a=mixed.getChannelData(c);for(let i=0;i<a.length;i++)a[i]*=.94/peak;}
    this.mix=mixed;return mixed;
  }
  async play(offset){const mix=await this.prepare();await this.context.resume();this.stop();const s=this.context.createBufferSource();s.buffer=mix;s.connect(this.context.destination);s.start(0,Math.max(0,Math.min(offset,mix.duration-.001)));this.source=s;}
  stop(){if(this.source){try{this.source.stop();}catch{}this.source.disconnect();this.source=null;}}
}
