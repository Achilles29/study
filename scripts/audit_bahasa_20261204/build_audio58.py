"""Original synthetic beat cues for dance analysis, no external recordings."""
from pathlib import Path
import hashlib, json, wave, subprocess, tempfile
import numpy as np
H=Path(__file__).resolve().parent; S=H/'stage-58';S.mkdir(exist_ok=True)
assert not(S/'RECEIPT.json').exists()
src=H/'st1-02.txt';rows={int(v[0]):v for v in (l.split('|')for l in src.read_text().splitlines())}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def seq(ns,step=.6,start=.35,slots=None,amp=.16,durations=None):
 slots=slots if slots is not None else list(range(len(ns)))
 return [(start+slots[i]*step,freq,amp,(durations or [.15]*len(ns))[i])for i,freq in enumerate(ns)]
L=330;U=520
spec={
 4:seq([L]*4,.58),
 8:seq([L]*4,.81)+seq([L]*4,.43,5.1),
 12:seq([L]*3,.62,slots=[0,2,3]),
 20:seq([L]*4,.57)+seq([L]*3,.57,4.45),
 25:seq([L]*4,.40)+seq([L]*4,.79,4.0),
 34:seq([L,L,U,L],.64),
 38:seq([L]*4,.56,slots=[0,1,3,4]),
 44:seq([L]*3,.88)+seq([L]*4,.47,4.55),
 49:seq([L,U,L,U],.65),
 55:seq([L,L,L,L,U],.62),
 58:seq([L]*3,.61,slots=[0,2,3])+seq([L]*3,.61,4.7,slots=[0,2,3]),
 64:seq([L]*3,.64,slots=[0,2,3])+seq([L]*3,.64,4.8,slots=[0,1,3]),
 72:seq([L]*4,.69,amp=.20)+seq([L]*4,.69,4.85,amp=.085),
 80:seq([L]*4,.63)+seq([L]*3,.63,4.8,slots=[0,2,3]),
 88:seq([L]*4,.73,durations=[.13,.44,.13,.44]),
 96:seq([L,U,L,U],.84)+seq([L,U,L,U],.41,5.15),
}
expected={4:'empat kali',8:'kelompok kedua',12:'2',20:'kelompok pertama',25:'kelompok pertama',34:'bunyi ketiga',38:'hitungan ketiga',44:'kelompok pertama',49:'bunyi kedua dan keempat',55:'empat gerak',58:'Ya, kedua pola mempunyai susunan selang yang sama.',64:'kelompok kedua',72:'Tempo tetap sama karena selang antar bunyi sama.',80:'2',88:'bunyi kedua dan keempat',96:'Urutan buka-tutup-buka-tutup sama; kelompok kedua lebih cepat.'}
sr=24000;out=S/'rekaman';out.mkdir(exist_ok=True);records=[]
with tempfile.TemporaryDirectory(prefix='study-st58-')as tmp:
 wav=Path(tmp)/'beat.wav';mp3=Path(tmp)/'beat.mp3'
 for n,events in spec.items():
  assert rows[n][3]==expected[n] and '[GAMBAR:1]' not in rows[n][2]
  y=np.zeros(round(sr*(events[-1][0]+events[-1][3]+.43)),dtype='float32')
  for start,freq,amp,dur in events:
   x=np.arange(round(sr*dur))/sr
   env=np.minimum(np.minimum(x/.012,(dur-x)/.018),1).clip(0,1)
   i=round(start*sr);y[i:i+len(x)]=amp*env*np.sin(2*np.pi*freq*x)
  assert np.max(abs(y))<.24
  with wave.open(str(wav),'wb')as w:
   w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(np.round(y*32767).astype('<i2').tobytes())
  subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',str(wav),'-b:a','64k','-ac','1',str(mp3)],check=True)
  z=np.frombuffer(subprocess.check_output(['ffmpeg','-nostdin','-v','error','-i',str(mp3),'-ar',str(sr),'-ac','1','-f','f32le','-']),dtype='<f4')
  assert np.max(abs(z))<.30 and abs(len(z)-len(y))<sr*.04
  frame=sr//100;val=np.sqrt(np.mean(z[:len(z)//frame*frame].reshape(-1,frame)**2,axis=1))
  active=np.flatnonzero(val>.016);runs=np.split(active,np.where(np.diff(active)>1)[0]+1)
  assert len(runs)==len(events),(n,runs)
  checks=[]
  for (start,freq,amp,dur),run in zip(events,runs):
   a,b=int(run[0])*frame,int(run[-1]+1)*frame;onset=a/sr;length=(b-a)/sr
   assert abs(onset-start)<.035 and abs(length-dur)<.04,(n,onset,length)
   mid=(a+b)//2;seg=z[mid-int(sr*.035):mid+int(sr*.035)]
   rms=float(np.sqrt(np.mean(seg**2)));pitch=float(np.argmax(abs(np.fft.rfft(seg*np.hanning(len(seg)),n=sr))))
   assert abs(pitch-freq)<3 and abs(rms-amp/np.sqrt(2))<.015,(n,pitch,rms)
   checks.append(dict(onset=round(onset,3),duration=round(length,3),pitch_hz=round(pitch,1),rms=round(rms,5)))
  h=sha(mp3);f=out/(h+'.mp3')
  if f.exists():assert f.read_bytes()==mp3.read_bytes()
  else:f.write_bytes(mp3.read_bytes())
  records.append(dict(number=n,sha256=h,bytes=mp3.stat().st_size,seconds=round(len(z)/sr,3),peak=round(float(np.max(abs(z))),5),checks=checks,correct_answer=expected[n]))
  print(n,len(checks),[x['onset']for x in checks],flush=True)
assert len(records)==len({r['sha256']for r in records})==16
(S/'AUDIO.json').write_text(json.dumps(dict(status='generated_and_decoded_verified',authored_sha256=sha(src),sample_rate=sr,kind='original digital beat cues for interpreting dance, not live performers',records=records,decoded_events=sum(len(r['checks'])for r in records),human_listening_review=False),indent=2,ensure_ascii=False)+'\n')
