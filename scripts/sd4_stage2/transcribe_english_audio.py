"""ASR check for generated passages; comparison scores do not certify semantic correctness."""
from pathlib import Path
import audioop,difflib,json,re,subprocess,tempfile,wave,argparse,hashlib
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sd4_bank'))
from package import destination
ap=argparse.ArgumentParser();ap.add_argument('--model',choices=['small','medium'],default='small');ap.add_argument('--cases',default='');args=ap.parse_args();p=destination('bahasa-inggris',8);manifest=json.loads((p/'audio-manifest.json').read_text());assert len(manifest['records'])==20
selected=set(map(int,args.cases.split(',')))if args.cases else set(range(1,21));dest=p/('transkripsi-'+args.model+'.json');old={r['case']:r for r in json.loads(dest.read_text())['records']}if dest.exists()else{};out=[]
model='/tmp/study-whisper-small.bin'if args.model=='small'else'/tmp/g2-whisper-models/ggml-medium-q5_0.bin';tokens=lambda s:re.findall('[a-z0-9]+',s.lower())
with tempfile.TemporaryDirectory(prefix='sd4-asr-')as tmp:
 tmp=Path(tmp)
 for rec in manifest['records']:
  n=rec['case']
  if n not in selected:continue
  prev=old.get(n)
  if prev and prev['audio_sha256']==rec['audio_sha256']:out.append(prev);continue
  src=p/'rekaman'/(rec['audio_sha256']+'.mp3');assert hashlib.sha256(src.read_bytes()).hexdigest()==rec['audio_sha256'];raw=tmp/'raw.wav';wav=tmp/'speech.wav';subprocess.run(['/tmp/study-speech-runtime/usr/bin/lame','--silent','--decode',str(src),str(raw)],check=True)
  with wave.open(str(raw),'rb')as w:pcm=w.readframes(w.getnframes());rate=w.getframerate()
  pcm,_=audioop.ratecv(pcm,2,1,rate,16000,None)
  with wave.open(str(wav),'wb')as w:w.setparams((1,2,16000,0,'NONE','not compressed'));w.writeframes(pcm)
  proc=subprocess.run(['/tmp/study-whisper-build/bin/whisper-cli','-m',model,'-l','en','-t','3','-nt','-np',str(wav)],capture_output=True,text=True,check=True);transcript=proc.stdout.strip();a=tokens(rec['story']);b=tokens(transcript);matcher=difflib.SequenceMatcher(None,a,b,autojunk=False);changes=[{'source':' '.join(a[x:y]),'recognized':' '.join(b[z:w])}for op,x,y,z,w in matcher.get_opcodes()if op!='equal']
  out.append({'case':n,'audio_sha256':rec['audio_sha256'],'story_sha256':rec['story_sha256'],'story':rec['story'],'transcript':transcript,'similarity':round(matcher.ratio(),4),'changes':changes});dest.write_text(json.dumps({'recognizer':'whisper.cpp '+args.model+', English, 3 threads','human_auditory_review':False,'records':out},ensure_ascii=False,indent=2)+'\n');print(n,round(matcher.ratio(),3),flush=True)
dest.write_text(json.dumps({'recognizer':'whisper.cpp '+args.model+', English, 3 threads','human_auditory_review':False,'records':out},ensure_ascii=False,indent=2)+'\n');print('COMPLETE',len(out),flush=True)
