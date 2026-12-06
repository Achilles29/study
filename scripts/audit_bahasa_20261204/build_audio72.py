"""Generate immutable Indonesian listening stimuli for the selected existing questions."""
from pathlib import Path
import hashlib,json,wave,subprocess,tempfile
import numpy as np
from piper import PiperVoice,SynthesisConfig
H=Path(__file__).resolve().parent;S=H/'stage-72';assert not(S/'RECEIPT.json').exists()
model=Path('/tmp/study-piper-model/id_ID-news_tts-medium.onnx')
src=H/'lk1-08-audio.tsv'
rows=[(int(n),story)for n,story in (s.split('\t',1)for s in src.read_text().splitlines())]
assert len(rows)==10 and len({n for n,_ in rows})==10
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
voice=PiperVoice.load(model);cfg=SynthesisConfig(length_scale=1.2)
out=S/'rekaman';out.mkdir(exist_ok=True);records=[]
prior={r['number']:r for r in json.loads((S/'AUDIO.json').read_text())['records']} if (S/'AUDIO.json').exists() else {}
with tempfile.TemporaryDirectory(prefix='study-audit-lk72-')as tmp:
 wav=Path(tmp)/'source.wav';mp3=Path(tmp)/'encoded.mp3'
 for n,story in rows:
  if n in prior and prior[n]['story']==story:
   r=prior[n];assert sha(out/(r['sha256']+'.mp3'))==r['sha256'];records.append(r);continue
  with wave.open(str(wav),'wb')as w:voice.synthesize_wav(story,w,cfg)
  with wave.open(str(wav),'rb')as w:
   seconds=w.getnframes()/w.getframerate();signal=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype(float)
  assert 1<seconds<50 and np.max(np.abs(signal))>500 and np.sqrt(np.mean(signal*signal))>50,(n,seconds)
  subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',str(wav),'-b:a','48k','-ac','1',str(mp3)],check=True)
  subprocess.run(['ffmpeg','-nostdin','-v','error','-i',str(mp3),'-f','null','-'],check=True)
  h=sha(mp3);dst=out/(h+'.mp3');dst.write_bytes(mp3.read_bytes())
  assert 100<dst.stat().st_size<3145728
  records.append(dict(number=n,story=story,sha256=h,seconds=round(seconds,2),bytes=dst.stat().st_size))
  print(n,round(seconds,1),flush=True)
assert len({r['sha256'] for r in records})==10
(S/'AUDIO.json').write_text(json.dumps(dict(story_source_sha256=sha(src),model_sha256=sha(model),voice='Piper id_ID-news_tts-medium',length_scale=1.2,records=records,encoded_and_decoded=10,auditory_review=False),ensure_ascii=False,indent=2)+'\n')
