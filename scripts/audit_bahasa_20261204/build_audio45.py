"""Original synthetic pitch examples; independently decode onset, RMS, duration and FFT pitch."""
from pathlib import Path
import hashlib,json,wave,subprocess,tempfile
import numpy as np
H=Path(__file__).resolve().parent;S=H/'stage-45';S.mkdir(exist_ok=True)
assert not(S/'RECEIPT.json').exists()
src=H/'sm1-05.txt';rows={int(r[0]):r for r in (l.split('|')for l in src.read_text().splitlines())}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
# Five well-separated pitches in C major (C4–G4); used as relative pitches, no absolute-note quiz.
hz={1:261.626,2:293.665,3:329.628,4:349.228,5:391.995,6:440.0}
def seq(notes,start=.3,step=.65,amps=None,ds=None):
 return [(start+i*step,(amps or [.14]*len(notes))[i],hz[k],(ds or [.24]*len(notes))[i]) for i,k in enumerate(notes)]
spec={
4:seq([1,5]),8:seq([5,3,1]),12:seq([3,3]),16:seq([2,5,3]),20:seq([2,4],step=.85,ds=[.48,.20]),25:seq([4,4],amps=[.22,.075]),
34:seq([1,5,5,3]),41:seq([1,3,5])+seq([5,3,1],start=3.8),
48:seq([2,5,2])+seq([1,3,4],start=3.8),
54:seq([1,3,5],amps=[.25,.12,.075]),
64:seq([1,3,1])+seq([3,6,3],start=3.8),
76:seq([1,2,4,5])+seq([1,4,2,5],start=4.4),
84:seq([3,2,3,5],step=.85,ds=[.48,.23,.20,.23]),
94:seq([5,2,2,4])+seq([1,5,5,3],start=4.4)}
expected={4:'Nada kedua',8:'Makin rendah',12:'Keduanya sama tinggi',16:'kedua',20:'Nada kedua',25:'Tinggi nada tetap sama',34:'Nada 2 ke nada 3',41:'Pertama naik, kedua turun',48:'Kelompok pertama',54:'Nada ketiga',64:'Keduanya naik-turun, tetapi mulai pada nada berbeda.',76:'2 dan 3',84:'1 dan 3',94:'Kelompok kedua'}
groups_expected={4:[[1,5]],8:[[5,3,1]],12:[[3,3]],16:[[2,5,3]],20:[[2,4]],25:[[4,4]],34:[[1,5,5,3]],41:[[1,3,5],[5,3,1]],48:[[2,5,2],[1,3,4]],54:[[1,3,5]],64:[[1,3,1],[3,6,3]],76:[[1,2,4,5],[1,4,2,5]],84:[[3,2,3,5]],94:[[5,2,2,4],[1,5,5,3]]}
sr=24000;out=S/'rekaman';out.mkdir(exist_ok=True);records=[]
def get_groups(events):
 groups=[]
 for e in events:
  if not groups or e['onset']-groups[-1][-1]['onset']>1.7:groups.append([])
  groups[-1].append(e)
 return groups
with tempfile.TemporaryDirectory(prefix='study-sm45-')as tmp:
 wav=Path(tmp)/'a.wav';mp3=Path(tmp)/'a.mp3'
 for n,events in spec.items():
  y=np.zeros(round(sr*(events[-1][0]+events[-1][3]+.35)),dtype='float32')
  for start,amp,freq,dur in events:
   count=round(sr*dur);x=np.arange(count)/sr
   env=np.minimum(np.minimum(x/.02,(dur-x)/.02),1).clip(0,1)
   tone=amp*env*np.sin(2*np.pi*freq*x)
   i=round(start*sr);y[i:i+count]=tone
  assert max(abs(y))<=.251
  with wave.open(str(wav),'wb')as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(np.round(y*32767).astype('<i2').tobytes())
  subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-i',str(wav),'-b:a','64k','-ac','1',str(mp3)],check=True)
  z=np.frombuffer(subprocess.check_output(['ffmpeg','-nostdin','-v','error','-i',str(mp3),'-ar',str(sr),'-ac','1','-f','f32le','-']),dtype='<f4')
  assert np.max(abs(z))<.30 and abs(len(z)-len(y))<sr*.04
  frame=sr//100;val=np.sqrt(np.mean(z[:len(z)//frame*frame].reshape(-1,frame)**2,axis=1))
  active=np.flatnonzero(val>.018);runs=np.split(active,np.where(np.diff(active)>1)[0]+1)
  assert len(runs)==len(events),(n,runs)
  checks=[]
  for (start,amp,freq,dur),run in zip(events,runs):
   a,b=int(run[0])*frame,int(run[-1]+1)*frame;onset=a/sr;length=(b-a)/sr
   assert abs(onset-start)<.035 and abs(length-dur)<.05,(n,onset,length)
   middle=(a+b)//2;seg=z[middle-int(sr*.06):middle+int(sr*.06)]
   rms=float(np.sqrt(np.mean(seg**2)))
   fftfreq=float(np.argmax(abs(np.fft.rfft(seg*np.hanning(len(seg)),n=24000)))*sr/24000)
   assert abs(rms-amp/np.sqrt(2))<.015 and abs(fftfreq-freq)<3,(n,rms,fftfreq)
   note=min(hz,key=lambda k:abs(hz[k]-fftfreq))
   checks.append(dict(onset=round(onset,3),duration=round(length,3),rms=round(rms,5),pitch_hz=round(fftfreq,1),decoded_pitch_rank=note))
  gs=get_groups(checks)
  ranks=[[c['decoded_pitch_rank']for c in g]for g in gs]
  assert ranks==groups_expected[n],(n,ranks)
  contour=lambda g:['up' if a<b else 'down'if a>b else 'same'for a,b in zip(g,g[1:])]
  contours=[contour(g)for g in ranks]
  if n==4:assert ranks[0][1]>ranks[0][0]
  if n==8:assert contours==[['down','down']]
  if n==12:assert contours==[['same']]
  if n==16:assert np.argmax(ranks[0])==1
  if n==20:assert checks[0]['duration']>checks[1]['duration']+.2 and ranks[0][1]>ranks[0][0]
  if n==25:assert contours==[['same']] and checks[0]['rms']>2*checks[1]['rms']
  if n==34:assert contours==[['up','same','down']]
  if n==41:assert contours==[['up','up'],['down','down']]
  if n==48:assert ranks[0][0]==ranks[0][-1] and ranks[1][0]!=ranks[1][-1]
  if n==54:assert np.argmax(ranks[0])==2 and np.argmax([c['rms']for c in checks])==0
  if n==64:assert contours==[['up','down'],['up','down']] and ranks[0][0]!=ranks[1][0]
  if n==76:assert ranks[0][0]==ranks[1][0] and ranks[0][3]==ranks[1][3] and ranks[0][1:3]==ranks[1][1:3][::-1] and ranks[0][1]!=ranks[0][2]
  if n==84:assert ranks[0][0]==ranks[0][2] and len(set(ranks[0]))==3 and checks[0]['duration']>checks[2]['duration']+.2
  if n==94:assert contours==[['down','same','up'],['up','same','down']]
  assert rows[n][3]==expected[n],(n,rows[n][3])
  h=sha(mp3);(out/(h+'.mp3')).write_bytes(mp3.read_bytes())
  records.append(dict(number=n,sha256=h,bytes=mp3.stat().st_size,seconds=round(len(z)/sr,3),peak=round(float(np.max(abs(z))),5),checks=checks,group_pitch_ranks=ranks,decoded_contours=contours,correct_answer=expected[n]))
  print(n,ranks,contours,flush=True)
assert len(records)==len({r['sha256']for r in records})==14
manifest=dict(status='generated_and_decoded_verified',authored_sha256=sha(src),sample_rate=sr,kind='original digital tones, relative pitch comparison, not real instruments',records=records,decoded_events=sum(len(r['checks'])for r in records),human_listening_review=False)
(S/'AUDIO.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
