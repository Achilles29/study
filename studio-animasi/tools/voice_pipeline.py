"""Cached native Edge speech utilities. No interior silence cuts, pitch shifting, or speed filters."""
import array,asyncio,hashlib,json,math,os,subprocess,wave
from pathlib import Path
import edge_tts
ROOT=Path(__file__).resolve().parents[1]
CACHE=Path(os.environ.get('STUDIO_AUDIO_CACHE',str(Path.home()/'.cache/project-pintar-studio/audio')))
ASSETS=ROOT/'assets/audio'
RATE=24000
def wav_read(path):
    with wave.open(str(path),'rb') as f:
        assert f.getnchannels()==1 and f.getsampwidth()==2
        return array.array('h',f.readframes(f.getnframes())),f.getframerate()

def wav_write(path,samples,rate=RATE):
    with wave.open(str(path),'wb') as f:
        f.setnchannels(1);f.setsampwidth(2);f.setframerate(rate);f.writeframes(samples.tobytes())

def execute(args, capture=False):
    return subprocess.run(args,check=True,capture_output=capture,text=capture)

def edge_crop(decoded,output):
    samples,rate=wav_read(decoded);hop=rate//100
    rms=[math.sqrt(sum((x/32768)**2 for x in samples[i:i+hop])/max(1,len(samples[i:i+hop]))) for i in range(0,len(samples),hop)]
    threshold=max(.002,max(rms)*.009)
    voiced=[i for i,x in enumerate(rms) if x>threshold];assert voiced
    first=max(0,voiced[0]*hop-int(.080*rate));last=min(len(samples),(voiced[-1]+1)*hop+int(.120*rate))
    wav_write(output,samples[first:last],rate)
    return {'trimStart':first/rate,'trimEnd':(len(samples)-last)/rate,'interiorCuts':0,'retainedInteriorFrames':last-first}

def analyze(path):
    samples,rate=wav_read(path);hop=rate//30
    rms=[math.sqrt(sum((x/32768)**2 for x in samples[i:i+hop])/max(1,len(samples[i:i+hop]))) for i in range(0,len(samples),hop)]
    reference=sorted(rms)[int(len(rms)*.90)] or 1;previous=0;env=[]
    for v in rms:
        value=0 if v<.006 else min(1,(v/reference)**.65)
        previous+=(value-previous)*(.75 if value>previous else .6);env.append(round(previous,3))
    return env,len(samples)/rate,{'sampleRate':rate,'peak':round(max(abs(x) for x in samples)/32768,6),'clippedSamples':sum(abs(x)>=32767 for x in samples)}

def loudness(path):
    r=execute(['ffmpeg','-hide_banner','-i',str(path),'-af','loudnorm=I=-18:TP=-2.5:LRA=11:print_format=json','-f','null','-'],True)
    payload=r.stderr[r.stderr.rfind('{'):];return json.loads(payload)

async def voice(draft,label):
    rate=int(draft['rate'].removesuffix('%'));assert -2<=rate<=4
    text=draft.get('spokenText',draft.get('subtitle'))
    spec={'provider':'Microsoft Edge consumer TTS','client':edge_tts.__version__,'voice':draft['voiceId'],'text':text,'rate':draft['rate'],'pitch':'+0Hz','boundary':'WordBoundary'}
    key=hashlib.sha256(json.dumps(spec,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
    raw=CACHE/(key+'.mp3');words_file=CACHE/(key+'-words.json')
    if not raw.exists() or not words_file.exists():
        for attempt in range(3):
            try:
                cues=[];part=raw.with_suffix('.part.mp3')
                with part.open('wb') as handle:
                    async for chunk in edge_tts.Communicate(text,draft['voiceId'],rate=draft['rate'],boundary='WordBoundary').stream():
                        if chunk['type']=='audio':handle.write(chunk['data'])
                        elif chunk['type']=='WordBoundary':cues.append({'text':chunk['text'],'start':chunk['offset']/10_000_000,'end':(chunk['offset']+chunk['duration'])/10_000_000})
                assert part.stat().st_size>1000 and cues
                part.replace(raw);words_file.write_text(json.dumps(cues,ensure_ascii=False));break
            except Exception:
                if attempt==2:raise
                await asyncio.sleep(1+attempt)
    out=ASSETS/f'conversation-v5-{draft["speaker"]}-{key[:12]}.wav';meta=CACHE/(key+'-processed.json')
    if not out.exists() or not meta.exists():
        decoded=CACHE/(key+'-decoded.wav');cropped=CACHE/(key+'-cropped.wav')
        execute(['ffmpeg','-loglevel','error','-y','-i',str(raw),'-ac','1','-ar',str(RATE),'-c:a','pcm_s16le',str(decoded)])
        crop=edge_crop(decoded,cropped);level=loudness(cropped)
        filter_text='loudnorm=I=-18:TP=-2.5:LRA=11:linear=true'+''.join(':'+k+'='+level[v] for k,v in [('measured_I','input_i'),('measured_LRA','input_lra'),('measured_TP','input_tp'),('measured_thresh','input_thresh'),('offset','target_offset')])
        execute(['ffmpeg','-loglevel','error','-y','-i',str(cropped),'-af',filter_text,'-ar',str(RATE),'-ac','1','-c:a','pcm_s16le',str(out)])
        _,seconds,_=analyze(out);assert abs(seconds-crop['retainedInteriorFrames']/RATE)<.001
        meta.write_text(json.dumps({'crop':crop,'normalization':level}));decoded.unlink();cropped.unlink()
    processed=json.loads(meta.read_text());env,seconds,stats=analyze(out);assert stats['clippedSamples']==0
    words=[]
    for cue in json.loads(words_file.read_text()):
        begin=max(0,cue['start']-processed['crop']['trimStart']);end=min(seconds,cue['end']-processed['crop']['trimStart'])
        if end>begin:words.append({'text':cue['text'],'start':round(begin,3),'end':round(end,3)})
    level=loudness(out)
    result=dict(draft,spokenText=text,subtitle=draft.get('subtitle',text),voiceId=draft['voiceId'],audio='assets/audio/'+out.name,voiceDuration=round(seconds,3),voiceOffset=draft['pause']['before'],words=words,envelope=env,envelopeRate=30)
    result['duration']=round(result['voiceOffset']+seconds+draft['pause']['after'],3)
    manifest=dict(spec,file=out.name,sha256=hashlib.sha256(out.read_bytes()).hexdigest(),seconds=seconds,normalization='Two-pass loudness normalization only; no interior editing, pitch, or time stretching',crop=processed['crop'],loudnessLUFS=float(level['input_i']),truePeakDbTP=float(level['input_tp']),wordCues=len(words),**stats)
    print(json.dumps({'line':label,'speaker':draft['speaker'],'seconds':seconds,'total':result['duration'],'LUFS':manifest['loudnessLUFS']},ensure_ascii=False),flush=True)
    return result,manifest

def mix(lines,target):
    total=round(sum(x['duration'] for x in lines),3);frames=math.ceil(total*RATE);samples=array.array('h',[0])*frames;cursor=0
    for line in lines:
        data,rate=wav_read(ROOT/line['audio']);assert rate==RATE
        start=round((cursor+line['voiceOffset'])*rate)
        for i,x in enumerate(data):
            if start+i<frames:samples[start+i]=x
        cursor+=line['duration']
    wav_write(target,samples);return total

