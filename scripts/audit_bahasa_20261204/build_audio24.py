"""Generate English greeting clips using immutable, hash-addressed local TTS."""
from pathlib import Path
import json,hashlib,subprocess,wave,tempfile
import numpy as np
from piper import PiperVoice,SynthesisConfig
H=Path(__file__).resolve().parent;S=H/'stage-24'
assert not(S/'RECEIPT.json').exists()
model=Path('/tmp/study-piper-model/en_US-ljspeech-medium.onnx')
src=H/'en1-08.txt'
rows=[l.split('|')for l in src.read_text().splitlines()]
assert len(rows)==100 and all(len(r)==7 for r in rows)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
v=PiperVoice.load(model);cfg=SynthesisConfig(length_scale=1.12)
out=S/'rekaman';out.mkdir(exist_ok=True);records=[]
with tempfile.TemporaryDirectory(prefix='study-en-audio-')as tmp:
 wav=Path(tmp)/'source.wav';mp3=Path(tmp)/'encoded.mp3'
 for n,skill,story,prompt,answer,wrong,why in rows:
  if not story:continue
  with wave.open(str(wav),'wb')as w:v.synthesize_wav(story,w,cfg)
  with wave.open(str(wav),'rb')as w:
   seconds=w.getnframes()/w.getframerate();signal=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype(float)
  assert .55<seconds<25 and np.max(np.abs(signal))>500 and np.sqrt(np.mean(signal*signal))>50,(n,seconds)
  subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',str(wav),'-b:a','48k','-ac','1',str(mp3)],check=True)
  subprocess.run(['ffmpeg','-nostdin','-v','error','-i',str(mp3),'-f','null','-'],check=True)
  h=sha(mp3);dst=out/(h+'.mp3');dst.write_bytes(mp3.read_bytes())
  assert 100<dst.stat().st_size<3145728
  records.append(dict(number=int(n),story=story,sha256=h,seconds=round(seconds,2),bytes=dst.stat().st_size))
  print(n,round(seconds,2),flush=True)
assert len(records)==26 and len({r['sha256']for r in records})==26
(S/'AUDIO.json').write_text(json.dumps(dict(story_source_sha256=sha(src),model_sha256=sha(model),voice='Piper en_US-ljspeech-medium',length_scale=1.12,records=records,encoded_and_decoded=26,auditory_review=False),ensure_ascii=False,indent=2)+'\n')
