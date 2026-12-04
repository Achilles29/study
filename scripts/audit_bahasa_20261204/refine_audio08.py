"""Generate local Indonesian TTS with immutable, hash-addressed audio for stage 08."""
from pathlib import Path
import hashlib,json,wave,subprocess,tempfile
import numpy as np
from piper import PiperVoice,SynthesisConfig
HERE=Path(__file__).resolve().parent
S=HERE/'stage-08';S.mkdir(exist_ok=True)
assert not(S/'RECEIPT.json').exists()
model=Path('/tmp/study-piper-model/id_ID-news_tts-medium.onnx')
src=HERE/'bi1-01-audio.txt'
rows=[s.split('|') for s in src.read_text().splitlines()if s and not s.startswith('#')]
assert len(rows)==100 and all(len(r)==7 for r in rows)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
voice=PiperVoice.load(model);cfg=SynthesisConfig(length_scale=1.2)
out=S/'rekaman';out.mkdir(exist_ok=True);records=[]
prior={r['number']:r for r in json.loads((S/'AUDIO-INITIAL.json').read_text())['records']}
with tempfile.TemporaryDirectory(prefix='study-audit-bi1-')as tmp:
 wav=Path(tmp)/'source.wav';mp3=Path(tmp)/'encoded.mp3'
 for n,skill,story,prompt,answer,wrong,why in rows:
  previous=prior[int(n)]
  if previous['story']==story:
   assert sha(out/(previous['sha256']+'.mp3'))==previous['sha256'];records.append(previous);continue
  with wave.open(str(wav),'wb')as w:voice.synthesize_wav(story,w,cfg)
  with wave.open(str(wav),'rb')as w:
   seconds=w.getnframes()/w.getframerate();signal=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype(float)
  assert .6<seconds<55 and np.max(np.abs(signal))>500 and np.sqrt(np.mean(signal*signal))>50,(n,seconds)
  subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',str(wav),'-b:a','48k','-ac','1',str(mp3)],check=True)
  subprocess.run(['ffmpeg','-nostdin','-v','error','-i',str(mp3),'-f','null','-'],check=True)
  h=sha(mp3);dst=out/(h+'.mp3');dst.write_bytes(mp3.read_bytes())
  assert 100<dst.stat().st_size<3145728
  records.append(dict(number=int(n),story=story,sha256=h,seconds=round(seconds,2),bytes=dst.stat().st_size))
  print(n,round(seconds,1),flush=True)
(S/'AUDIO.json').write_text(json.dumps(dict(story_source_sha256=sha(src),model_sha256=sha(model),voice='Piper id_ID-news_tts-medium',length_scale=1.2,records=records,encoded_and_decoded=100,regenerated_numbers=[3, 8, 17, 19, 22, 30, 33, 36, 41, 56, 60, 61, 74, 75, 80, 83, 84, 88, 90, 91, 93, 97, 99],auditory_review=False),ensure_ascii=False,indent=2)+'\n')
