"""Redo a selected set of clips; preserve unchanged hashes and previous transcripts."""
from pathlib import Path
import hashlib,json,wave,subprocess,tempfile,sys
from piper import PiperVoice,SynthesisConfig
H=Path(__file__).resolve().parent;S=H/'stage-128';src=H/'en2-08.txt'
assert not(S/'RECEIPT.json').exists()
nums={int(x)for x in sys.argv[1:]}
assert nums
m=json.loads((S/'AUDIO.json').read_text())
t=json.loads((S/'TRANSKRIPSI.json').read_text())
rows={int(r[0]):r[2]for r in [l.split('|')for l in src.read_text().splitlines()] if r[2]}
model=Path('/tmp/study-piper-model/en_US-ljspeech-medium.onnx')
v=PiperVoice.load(model);cfg=SynthesisConfig(length_scale=1.20)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
with tempfile.TemporaryDirectory(prefix='study-en-audio-refine-')as tmp:
 wav=Path(tmp)/'source.wav';mp3=Path(tmp)/'encoded.mp3'
 for rec in m['records']:
  n=rec['number'];story=rows[n]
  if n not in nums:assert rec['story']==story;continue
  with wave.open(str(wav),'wb')as w:v.synthesize_wav(story,w,cfg)
  with wave.open(str(wav),'rb')as w:seconds=w.getnframes()/w.getframerate()
  assert .55<seconds<25
  subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',str(wav),'-b:a','48k','-ac','1',str(mp3)],check=True)
  subprocess.run(['ffmpeg','-nostdin','-v','error','-i',str(mp3),'-f','null','-'],check=True)
  h=sha(mp3);dst=S/'rekaman'/(h+'.mp3');dst.write_bytes(mp3.read_bytes())
  prefix=S/'transcript'/f'{n:03}-redo';f=prefix.with_suffix('.wav')
  subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',str(mp3),'-ar','16000','-ac','1',str(f)],check=True)
  proc=subprocess.run(['/tmp/study-whisper-build/bin/whisper-cli','-m','/tmp/study-whisper-small.bin','-f',str(f),'-l','en','-t','3','-ac','1024','-bs','1','-bo','1','-nf','-nt','-otxt','-of',str(prefix)],capture_output=True,text=True)
  assert proc.returncode==0
  transcript=prefix.with_suffix('.txt').read_text().strip();assert transcript
  print(n,transcript,flush=True)
  rec.update(story=story,sha256=h,seconds=round(seconds,2),bytes=dst.stat().st_size,refined=True)
  tr=next(x for x in t['records']if x['number']==n)
  tr.update(story=story,transcript=transcript,audio_sha256=h)
m['story_source_sha256']=sha(src);m['refined_numbers']=sorted(set(m.get('refined_numbers',[]))|nums);m['refined_length_scale']=1.20
(S/'AUDIO.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
(S/'TRANSKRIPSI.json').write_text(json.dumps(t,ensure_ascii=False,indent=2)+'\n')
