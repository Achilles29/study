"""Stage native-voice A/B samples and the v4 pilot; never publishes episodes.

Rates are limited to -2..+4%; pitch and measured pauses inside each utterance
are untouched. Direction fields describe intended performance; Edge receives
only the supported voice, text, rate, and word-boundary settings.
"""
import argparse, array, asyncio, hashlib, json, math, os, subprocess, wave
from pathlib import Path
import edge_tts

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT.parent / 'docs/studio-animasi/revision-4'
CACHE = Path(os.environ.get('STUDIO_AUDIO_CACHE', str(Path.home()/'.cache/project-pintar-studio/audio')))
ASSETS = ROOT / 'assets/audio'
VOICE = {'bima':'id-ID-ArdiNeural', 'nara':'id-ID-GadisNeural', 'pijar':'id-ID-GadisNeural'}
RATE = 24000

def direction(intent, emotion, emphasis, tempo, before=.12, after=.4):
    return {'intent':intent, 'emotion':emotion, 'emphasis':emphasis, 'tempo':tempo,
            'pause':{'before':before, 'after':after}}

SAMPLE_SUBTITLES = [
    'Tinggal lima puluh ribu. Terus, diskon dua puluh persen lagi?',
    'Iya, potongannya sepuluh ribu, Bim.',
    'Oh, jadi bayar empat puluh ribu.',
]
TAKES = {
 'A': [
   dict(speaker='bima', spokenText=SAMPLE_SUBTITLES[0], rate='+0%', **direction('memastikan hitungan','penasaran', ['lima puluh ribu','dua puluh persen'], 'tenang', .10,.35)),
   dict(speaker='nara', spokenText=SAMPLE_SUBTITLES[1], rate='+0%', **direction('mengonfirmasi potongan','hangat', ['sepuluh ribu'], 'jelas', .10,.45)),
   dict(speaker='bima', spokenText=SAMPLE_SUBTITLES[2], rate='+0%', **direction('menemukan jawaban','lega', ['empat puluh ribu'], 'lega', .10,.35)),
 ],
 'B': [
   dict(speaker='bima', spokenText='Tinggal lima puluh ribu, terus diskon dua puluh persen lagi?', rate='+3%', **direction('mengecek cepat','penasaran', ['dua puluh persen'], 'responsif', .08,.25)),
   dict(speaker='nara', spokenText='Iya. Potongannya sepuluh ribu, Bim.', rate='+2%', **direction('menunjukkan potongan','meyakinkan', ['sepuluh ribu'], 'responsif', .08,.35)),
   dict(speaker='bima', spokenText='Oh... jadi bayar empat puluh ribu!', rate='+2%', **direction('menangkap jawaban','terkejut ringan', ['empat puluh ribu'], 'ekspresif', .08,.35)),
 ],
}

LINES = [
 dict(speaker='bima', listener='nara', subtitle='Diskon lima puluh persen, terus dua puluh persen. Jadi tujuh puluh, ya?', caption='Diskon 50% + 20% = 70%?', rate='+1%', gesture='think', camera='close', demo=0, reaction='curious', **direction('mengajukan tebakan','yakin tapi penasaran',['lima puluh persen','dua puluh persen','tujuh puluh'],'bertanya',.18,.45)),
 dict(speaker='nara', listener='bima', subtitle='Sebentar, Bim. Dua puluh persennya dari harga yang mana?', caption='Potongan kedua dihitung dari harga yang mana?', rate='+0%', gesture='think', camera='close', demo=0, reaction='question', **direction('mengajak memeriksa dasar hitungan','hangat',['harga yang mana'],'bertanya',.12,.55)),
 dict(speaker='pijar', listener='bima', subtitle='Misalnya, harga awal seratus ribu rupiah.', caption='Harga awal: Rp100.000', rate='+0%', gesture='wave', camera='wide', demo=100, reaction='explain', **direction('memperkenalkan contoh','tenang',['seratus ribu rupiah'],'jelas',.18,.70)),
 dict(speaker='bima', listener='nara', subtitle='Diskon separuh, tinggal lima puluh ribu. Terus?', caption='50% × Rp100.000 = Rp50.000', rate='+0%', gesture='point', camera='wide', demo=50, reaction='question', **direction('mengecek langkah berikutnya','penasaran',['separuh','lima puluh ribu'],'tenang',.12,.45)),
 dict(speaker='nara', listener='bima', subtitle='Nah, dua puluh persen dari lima puluh ribu itu sepuluh ribu.', caption='20% × Rp50.000 = Rp10.000', rate='-1%', gesture='point', camera='wide', demo=50, reaction='explain', **direction('menjelaskan dasar potongan kedua','sabar',['dari lima puluh ribu','sepuluh ribu'],'beri ruang membaca',.15,.70)),
 dict(speaker='bima', listener='nara', subtitle=SAMPLE_SUBTITLES[2], caption='Rp50.000 − Rp10.000 = Rp40.000', rate='+0%', gesture='celebrate', camera='wide', demo=40, reaction='realize', **direction('menyimpulkan harga akhir','lega',['empat puluh ribu'],'lega',.15,.65)),
 dict(speaker='pijar', listener='bima', subtitle='Betul, hematnya enam puluh ribu. Berarti enam puluh persen.', caption='Hemat Rp60.000 dari Rp100.000 = 60%', rate='+0%', gesture='point', camera='close', demo=0, reaction='agree', **direction('menghubungkan rupiah dan persentase','meyakinkan',['enam puluh ribu','enam puluh persen'],'jelas',.15,.60)),
 dict(speaker='bima', listener='nara', subtitle='Hampir aja aku menjumlahkan dua diskonnya.', caption='Diskon berurutan memakai harga yang tersisa.', rate='+1%', gesture='think', camera='close', demo=0, reaction='relieved', **direction('mengakui kekeliruan','tersenyum malu',['menjumlahkan'],'santai',.12,.40)),
 dict(speaker='nara', listener='bima', subtitle='Sekarang paham, kan? Yuk, coba soal lain di Project Pintar.', spokenText='Sekarang paham, kan? Yuk, coba soal lain di Projek Pintar.', caption='Lanjut coba di projectpintar.com', rate='+0%', gesture='wave', camera='wide', demo=0, reaction='invite', **direction('mengundang mencoba','ramah',['coba soal lain','Projek Pintar'],'mengajak',.15,.70)),
]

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
    spec={'provider':'Microsoft Edge consumer TTS','client':edge_tts.__version__,'voice':VOICE[draft['speaker']],'text':text,'rate':draft['rate'],'pitch':'+0Hz','boundary':'WordBoundary'}
    key=hashlib.sha256(json.dumps(spec,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
    raw=CACHE/(key+'.mp3');words_file=CACHE/(key+'-words.json')
    if not raw.exists() or not words_file.exists():
        for attempt in range(3):
            try:
                cues=[];part=raw.with_suffix('.part.mp3')
                with part.open('wb') as handle:
                    async for chunk in edge_tts.Communicate(text,VOICE[draft['speaker']],rate=draft['rate'],boundary='WordBoundary').stream():
                        if chunk['type']=='audio':handle.write(chunk['data'])
                        elif chunk['type']=='WordBoundary':cues.append({'text':chunk['text'],'start':chunk['offset']/10_000_000,'end':(chunk['offset']+chunk['duration'])/10_000_000})
                assert part.stat().st_size>1000 and cues
                part.replace(raw);words_file.write_text(json.dumps(cues,ensure_ascii=False));break
            except Exception:
                if attempt==2:raise
                await asyncio.sleep(1+attempt)
    out=ASSETS/f'conversation-v4-{draft["speaker"]}-{key[:12]}.wav';meta=CACHE/(key+'-processed.json')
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
    result=dict(draft,spokenText=text,subtitle=draft.get('subtitle',text),voiceId=VOICE[draft['speaker']],audio='assets/audio/'+out.name,voiceDuration=round(seconds,3),voiceOffset=draft['pause']['before'],words=words,envelope=env,envelopeRate=30)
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

async def samples():
    report=[]
    for take,drafts in TAKES.items():
        lines=[];manifest=[];cursor=0
        for i,draft in enumerate(drafts):
            line,record=await voice(dict(draft,subtitle=SAMPLE_SUBTITLES[i]),f'AB-{take}-{i+1}');line['start']=round(cursor,3);cursor+=line['duration'];lines.append(line);manifest.append(record)
        output=ASSETS/f'dialogue-v4-sample-{take.lower()}.wav';seconds=mix(lines,output)
        assert 10 <= seconds <= 15, f'Take {take} is outside the requested 10–15 second range: {seconds}'
        level=loudness(output)
        data={'take':take,'file':'assets/audio/'+output.name,'duration':seconds,'lines':lines,'manifest':manifest,'loudnessLUFS':float(level['input_i']),'truePeakDbTP':float(level['input_tp']),'preservesNativeInteriorPauses':True,'pitchChanged':False}
        (DOCS/f'voice-sample-{take.lower()}.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
        report.append({k:v for k,v in data.items() if k not in ['lines','manifest']});print(json.dumps(report[-1]),flush=True)
    (DOCS/'voice-ab-manifest.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')

async def episode():
    selection_file = DOCS / 'voice-b-selection.json'
    if selection_file.exists() and json.loads(selection_file.read_text()).get('take') == 'B':
        # Preserve the user's later explicit choice on ordinary regeneration.
        from select_voice_v4_b import main as stage_selected_b
        await stage_selected_b()
        return
    original=json.loads((ROOT/'episodes/diskon.json').read_text());result={k:v for k,v in original.items() if k!='shots'};result.update(revision=4,shots=[],voice='Ardi/Gadis yang sama; tempo native −1 hingga +1%, jeda berpikir dan membaca; tanpa perubahan pitch atau pemotongan jeda dalam ujaran.')
    manifest=[];cursor=0
    for i,draft in enumerate(LINES,1):
        line,record=await voice(draft,f'full-{i}');line.update(id=f'shot-{i}',text=line['subtitle'],start=round(cursor,3));cursor+=line['duration'];result['shots'].append(line);manifest.append(record)
    result['duration']=round(cursor,3)
    # Preserve the existing score identity, with a softer new bed and exact duration.
    music=ASSETS/'rumah-pintar-score-conversation-v4.wav'
    execute(['ffmpeg','-loglevel','error','-y','-stream_loop','-1','-i',str(ASSETS/'rumah-pintar-score.wav'),'-t',str(result['duration']),'-af',f'volume=0.45,afade=t=in:d=1,afade=t=out:st={max(0,result["duration"]-2)}:d=2','-ar','48000','-ac','2',str(music)])
    result['music']='assets/audio/'+music.name
    (DOCS/'diskon-staged.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    (DOCS/'voice-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    mix(result['shots'],ASSETS/'dialogue-v4-full-review.wav')
    print(json.dumps({'staged':str(DOCS/'diskon-staged.json'),'duration':result['duration'],'shots':len(result['shots']),'wordCues':sum(len(s['words']) for s in result['shots'])}),flush=True)

async def main():
    parser=argparse.ArgumentParser();parser.add_argument('--samples',action='store_true');parser.add_argument('--episode',action='store_true');args=parser.parse_args()
    DOCS.mkdir(parents=True,exist_ok=True);CACHE.mkdir(parents=True,exist_ok=True);ASSETS.mkdir(exist_ok=True)
    if args.samples:await samples()
    if args.episode:await episode()
    if not (args.samples or args.episode):parser.error('Choose --samples and/or --episode; production episode is never overwritten.')

if __name__=='__main__':asyncio.run(main())
