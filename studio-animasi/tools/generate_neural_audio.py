"""Cache native Indonesian neural dialogue; rendering itself never calls a TTS service.
Run in an isolated environment with edge-tts installed. Model/service: Microsoft Edge
consumer TTS via the community edge-tts client (not an Azure API integration).
"""
import argparse, asyncio, array, hashlib, json, math, subprocess, wave
from pathlib import Path
import edge_tts
ROOT=Path(__file__).resolve().parents[1]


def envelope(path):
    with wave.open(str(path),'rb') as f:
        rate=f.getframerate();samples=array.array('h',f.readframes(f.getnframes()))
    hop=rate//30
    values=[math.sqrt(sum((v/32768)**2 for v in samples[i:i+hop])/max(1,len(samples[i:i+hop]))) for i in range(0,len(samples),hop)]
    peak=sorted(values)[int(len(values)*.90)] or 1
    shaped=[];previous=0
    for rms in values:
        target=0 if rms<.006 else min(1,(rms/peak)**.65)
        previous+=(target-previous)*(.85 if target>previous else .7)
        shaped.append(round(previous,3))
    return shaped, len(samples)/rate

async def main():
    parser=argparse.ArgumentParser();parser.add_argument('--cache',type=Path,required=True);args=parser.parse_args();args.cache.mkdir(parents=True,exist_ok=True)
    episode=json.loads((ROOT/'episodes/diskon.json').read_text());cursor=0;manifest=[]
    casting={'bima':('id-ID-ArdiNeural','+0%'),'nara':('id-ID-GadisNeural','-2%'),'pijar':('id-ID-GadisNeural','+0%'),'cipta':('id-ID-ArdiNeural','+2%'),'tegar':('id-ID-ArdiNeural','-5%'),'rukun':('id-ID-GadisNeural','-2%'),'waskita':('id-ID-ArdiNeural','-3%')}
    for i,shot in enumerate(episode['shots']):
        voice,rate=casting[shot['speaker']]
        spec={'provider':'Microsoft Edge consumer TTS','client':edge_tts.__version__,'voice':voice,'rate':rate,'text':shot['text'],'processing':'loudnorm -19 LUFS, no pitch shifting, v2'}
        key=hashlib.sha256(json.dumps(spec,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
        raw=args.cache/(key+'.mp3');out=ROOT/'assets/audio'/f'neural-v2-{i+1:02d}-{shot["speaker"]}-{key[:8]}.wav'
        if not out.exists():
            if not raw.exists():
                tmp=raw.with_suffix('.part.mp3')
                await edge_tts.Communicate(shot['text'],voice,rate=rate).save(str(tmp))
                tmp.replace(raw)
            subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(raw),'-af','loudnorm=I=-19:TP=-2:LRA=7,afade=t=in:d=0.015','-ar','24000','-ac','1',str(out)],check=True)
        env,seconds=envelope(out)
        duration=round(seconds+.72,3)
        shot.update(start=round(cursor,3),duration=duration,audio='assets/audio/'+out.name,voiceDuration=round(seconds,3),envelope=env,voiceId=voice)
        cursor+=duration;manifest.append(dict(spec,sha256=hashlib.sha256(out.read_bytes()).hexdigest(),file=out.name,duration=seconds))
        print(f'{i+1}/9 {shot["speaker"]}: {seconds:.2f}s, {voice}',flush=True)
    music=ROOT/'assets/audio/rumah-pintar-score-neural-v2.wav'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-stream_loop','-1','-i',str(ROOT/'assets/audio/rumah-pintar-score.wav'),'-t',str(cursor),'-af',f'afade=t=out:st={cursor-2}:d=2',str(music)],check=True)
    episode.update(duration=round(cursor,3),voice='Suara neural Indonesia: Ardi dan Gadis. Rekaman tersimpan lokal; tanpa perubahan pitch.',music='assets/audio/'+music.name,revision=2)
    # Publish the episode only after every WAV is complete.
    target=ROOT/'episodes/diskon.json';tmp=target.with_suffix('.tmp');tmp.write_text(json.dumps(episode,ensure_ascii=False,indent=2)+'\n');tmp.replace(target)
    (ROOT.parent/'docs/studio-animasi/revision-2/voice-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'duration':episode['duration'],'voices':2,'shots':len(manifest)}),flush=True)

if __name__=='__main__':asyncio.run(main())
