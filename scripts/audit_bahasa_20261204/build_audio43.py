"""Generate nine original Indonesian speech-only lyric rehearsals."""
from pathlib import Path
import hashlib,json,wave,subprocess,tempfile
import numpy as np
from piper import PiperVoice,SynthesisConfig
H=Path(__file__).resolve().parent;S=H/'stage-43';S.mkdir(exist_ok=True)
assert not(S/'RECEIPT.json').exists()
src=H/'sm1-03.txt';rows={int(r[0]):r for r in (l.split('|')for l in src.read_text().splitlines())}
model=Path('/tmp/study-piper-model/id_ID-news_tts-medium.onnx')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
texts={4:'Bunga merah tumbuh di taman.',12:'Aku bermain bola di halaman.',19:'Langit biru.',34:'Buka jendela, sambut teman.',44:'Awan bergerak. Angin menggoyang pohon.',54:'Taman hijau terlihat dari sini.',65:'Daun hijau. Langit biru. Bunga merah.',75:'Buka jendela. Sambut pagi. Senyum lebar.',87:'Pagi datang. Daun menari. Burung bernyanyi.'}
voice=PiperVoice.load(model);cfg=SynthesisConfig(length_scale=1.15)
out=S/'rekaman';out.mkdir(exist_ok=True);records=[]
prior={r["number"]:r for r in json.loads((S/"AUDIO.json").read_text())["records"]} if (S/"AUDIO.json").is_file() else {}
with tempfile.TemporaryDirectory(prefix='study-audit-sm43-')as tmp:
 wav=Path(tmp)/'source.wav';mp3=Path(tmp)/'encoded.mp3'
 for n,story in texts.items():
  if n in prior and prior[n]["story"]==story and prior[n]["correct_answer"]==rows[n][3] and sha(out/(prior[n]["sha256"]+".mp3"))==prior[n]["sha256"]:
   records.append(prior[n]);continue
  with wave.open(str(wav),'wb')as w:voice.synthesize_wav(story,w,cfg)
  with wave.open(str(wav),'rb')as w:
   seconds=w.getnframes()/w.getframerate();signal=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype(float)
  assert .6<seconds<20 and np.max(np.abs(signal))>500 and np.sqrt(np.mean(signal*signal))>50
  subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',str(wav),'-af','volume=0.5','-b:a','48k','-ac','1',str(mp3)],check=True)
  y=np.frombuffer(subprocess.check_output(['ffmpeg','-nostdin','-v','error','-i',str(mp3),'-ar','16000','-ac','1','-f','f32le','-']),dtype='<f4')
  assert np.max(np.abs(y))<.7 and len(y)>9600 and np.sqrt(np.mean(y*y))>.005
  h=sha(mp3);dst=out/(h+'.mp3');dst.write_bytes(mp3.read_bytes())
  records.append(dict(number=n,story=story,sha256=h,seconds=round(len(y)/16000,2),bytes=dst.stat().st_size,peak=float(np.max(np.abs(y))),correct_answer=rows[n][3]))
  print(n,story,round(len(y)/16000,2),flush=True)
assert len({r['sha256']for r in records})==len(records)==9
(S/'AUDIO.json').write_text(json.dumps(dict(status='generated_and_decoded',authored_sha256=sha(src),model_sha256=sha(model),voice='Piper id_ID-news_tts-medium',kind='original spoken words for lyric rehearsal, not singing',records=records,encoded_and_decoded=9,human_listening_review=False),ensure_ascii=False,indent=2)+'\n')
