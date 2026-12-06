"""Original digital listening examples; not recordings of real instruments or animals."""
from pathlib import Path
import json,hashlib,subprocess,wave,tempfile
import numpy as np
H=Path(__file__).resolve().parent;S=H/'stage-41';S.mkdir(exist_ok=True)
assert not (S/'RECEIPT.json').exists()
src=H/'sm1-01.txt';rows={int(l.split('|')[0]):l.split('|') for l in src.read_text().splitlines()}
specs={43:'ABCB',49:'ABAC',57:'ABBA',76:'ABBAB',84:'ABM',94:'ABAB'}
sr=24000;slot=1.45;start=.45;n=int(sr*.75)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def taper(length,fade=.025):
 k=min(int(fade*sr),length//2);x=np.ones(length);x[:k]=np.linspace(0,1,k);x[-k:]=np.linspace(1,0,k);return x
def signal(number):
 rng=np.random.default_rng(number)
 t=np.arange(n)/sr
 a=np.sin(2*np.pi*(360+number%45)*t)*taper(n,.045)
 # Distinct, soft noise pulse, with a longer rustling envelope.
 noise=rng.normal(0,1,n)
 noise=np.convolve(noise,np.ones(7)/7,mode='same')
 b=noise*(.5+.5*np.sin(2*np.pi*5*t)**2)*np.exp(-1.2*t)*taper(n,.025)
 # Buzzy harmonic timbre, with audible decay and different base pitch.
 base=210+number%30
 c=(np.sin(2*np.pi*base*t)+.5*np.sin(2*np.pi*3*base*t)+.24*np.sin(2*np.pi*5*base*t))*np.exp(-2.4*t)*taper(n,.05)
 # Match RMS approximately, with peaks well below full scale.
 def norm(x):
  x=x*.065/np.sqrt(np.mean(x*x));return x*min(1,.22/np.max(np.abs(x)))
 a,b,c=map(norm,(a,b,c))
 return dict(A=a,B=b,C=c,M=(a+b)*.85)
out=S/'rekaman';out.mkdir(exist_ok=True)
records=[]
with tempfile.TemporaryDirectory(prefix='study-music41-')as tmp:
 tmp=Path(tmp);wav=tmp/'source.wav';mp3=tmp/'encoded.mp3'
 for number,sequence in specs.items():
  samples=signal(number)
  pcm=np.zeros(int(sr*(start+len(sequence)*slot)))
  for i,kind in enumerate(sequence):
   ix=int(sr*(start+i*slot));pcm[ix:ix+n]=samples[kind]
  assert np.max(np.abs(pcm))<.30
  with wave.open(str(wav),'wb')as w:
   w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(np.round(pcm*32767).astype('<i2').tobytes())
  subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',str(wav),'-b:a','64k','-ar',str(sr),'-ac','1',str(mp3)],check=True)
  decoded=np.frombuffer(subprocess.check_output(['ffmpeg','-nostdin','-v','error','-i',str(mp3),'-ar',str(sr),'-ac','1','-f','f32le','-']),dtype='<f4')
  assert abs(len(decoded)-len(pcm))<sr*.08
  checks=[]
  for i,kind in enumerate(sequence):
   ix=int(sr*(start+i*slot));y=decoded[ix:ix+n]
   assert len(y)==n
   # MP3 decoder preserves time alignment; match against the actual generated references.
   corr={k:float(np.dot(y,v)/(np.linalg.norm(y)*np.linalg.norm(v))) for k,v in samples.items()}
   assert max(corr,key=corr.get)==kind and corr[kind]>.90,(number,i,kind,corr)
   others=[v for k,v in corr.items() if k!=kind]
   assert corr[kind]-max(others)>.08,(number,i,corr)
   gap=decoded[ix+n:ix+int(sr*slot)-int(.1*sr)]
   assert np.sqrt(np.mean(gap*gap))<.003,(number,i)
   checks.append(dict(position=i+1,expected=kind,decoded_best=max(corr,key=corr.get),correlations={k:round(v,5)for k,v in corr.items()},gap_rms=round(float(np.sqrt(np.mean(gap*gap))),7)))
  assert np.max(np.abs(decoded))<.33
  h=sha(mp3);dest=out/(h+'.mp3');dest.write_bytes(mp3.read_bytes())
  records.append(dict(number=number,sequence=sequence,sha256=h,seconds=round(len(decoded)/sr,3),bytes=dest.stat().st_size,peak=round(float(np.max(np.abs(decoded))),5),checks=checks,correct_answer=rows[number][3]))
  print(number,sequence,h[:12],round(len(decoded)/sr,3),flush=True)
assert len(records)==len({r['sha256']for r in records})==6
(S/'AUDIO.json').write_text(json.dumps(dict(status='generated_and_decoded_verified',authored_sha256=sha(src),generator_sha256=sha(Path(__file__)),kind='original synthesized digital timbres; no claim of real instrument/animal audio',sample_rate=sr,slot_seconds=slot,sound_seconds=.75,records=records,decoded_segments=sum(len(r['checks']) for r in records),human_listening_review=False,limits=['Waveform match and separated time slots verified; no human audition or psychometric listening calibration.','Digital amplitude below full scale does not guarantee safe physical playback level; use comfortable volume.']),ensure_ascii=False,indent=2)+'\n')
