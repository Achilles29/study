export function withAbort(task,signal){
  if(!signal)return Promise.resolve(task);
  return new Promise((resolve,reject)=>{
    const abort=()=>{signal.removeEventListener('abort',abort);reject(new DOMException('Ekspor dibatalkan.','AbortError'));};
    signal.addEventListener('abort',abort,{once:true});
    Promise.resolve(task).then(value=>{signal.removeEventListener('abort',abort);resolve(value);},error=>{signal.removeEventListener('abort',abort);reject(error);});
    if(signal.aborted)abort();
  });
}
export async function encodeVideo({canvas,duration,render,audio,onProgress,signal}){
  const media=await import('mediabunny');
  const {Output,Mp4OutputFormat,WebMOutputFormat,BufferTarget,CanvasSource,AudioBufferSource,Quality,canEncodeVideo,canEncodeAudio}=media;
  const check=()=>{if(signal?.aborted)throw new DOMException('Ekspor dibatalkan.','AbortError');};
  const quality=new Quality({bitrate:canvas.width>1000?8_000_000:4_000_000});
  check();let codec='avc',extension='mp4',mime='video/mp4',audioCodec='aac';
  if(!await canEncodeVideo(codec,{width:canvas.width,height:canvas.height,frameRate:30,quality})){
    codec='vp9';extension='webm';mime='video/webm';audioCodec='opus';
    if(!await canEncodeVideo(codec,{width:canvas.width,height:canvas.height,frameRate:30,quality}))throw new Error('Encoder video tidak tersedia. Coba Chrome/Edge terbaru melalui HTTPS atau localhost.');
  }
  if(audio&&audioCodec==='aac'&&!await canEncodeAudio('aac',{sampleRate:audio.sampleRate,numberOfChannels:audio.numberOfChannels})){
    const {registerAacEncoder}=await import('@mediabunny/aac-encoder');registerAacEncoder();
  }
  check();const target=new BufferTarget(),output=new Output({format:extension==='mp4'?new Mp4OutputFormat({fastStart:false}):new WebMOutputFormat(),target});
  const video=new CanvasSource(canvas,{codec,quality,keyFrameInterval:2});output.addVideoTrack(video,{frameRate:30});
  let sound;if(audio){sound=new AudioBufferSource({codec:audioCodec,quality:new Quality({bitrate:128_000})});output.addAudioTrack(sound);}
  try{
    await withAbort(output.start(),signal);check();
    if(sound){await withAbort(sound.add(audio),signal);sound.close();}
    const frames=Math.ceil(duration*30);
    for(let n=0;n<frames;n++){
      check();render(n/30);await withAbort(video.add(n/30,1/30),signal);
      if(n%5===0||n===frames-1){onProgress((n+1)/frames,extension);await new Promise(r=>setTimeout(r,0));}
    }
    video.close();check();await withAbort(output.finalize(),signal);check();
    return {blob:new Blob([target.buffer],{type:mime}),extension};
  }catch(e){await Promise.race([output.cancel().catch(()=>{}),new Promise(resolve=>setTimeout(resolve,2000))]);throw e;}
}
