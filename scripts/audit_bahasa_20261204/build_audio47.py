"""Original digital examples of phrasing and cues for group song; no imitation of human singing."""
from pathlib import Path
import hashlib,json,wave,subprocess,tempfile
import numpy as np
H=Path(__file__).resolve().parent;S=H/'stage-47';S.mkdir(exist_ok=True)
assert not(S/'RECEIPT.json').exists()
src=H/'sm1-07.txt';rows={int(r[0]):r for r in (l.split('|')for l in src.read_text().splitlines())}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
hz={1:261.626,2:293.665,3:329.628,4:349.228,5:391.995,6:440.0,7:660.0}
def seq(notes,start=.3,step=.65,slots=None,amps=None,ds=None):
 return [(start+(slots or list(range(len(notes))))[i]*step,(amps or [.14]*len(notes))[i],hz[k],(ds or [.22]*len(notes))[i])for i,k in enumerate(notes)]
spec={
4:seq([5,5,3],step=.7,ds=[.12,.12,.55]),
8:seq([1,3,2])+seq([1,3,2],start=3.8),
12:seq([3],ds=[.20])+seq([3],start=2.6,ds=[.65]),
16:seq([7,3],step=.8),
20:seq([2],ds=[.32])+seq([2],start=2.8,ds=[.32]),
25:seq([1,2,3],step=.53)+seq([1,2,3],start=3.6,step=.53),
34:seq([1,2,3])+seq([1,2,5],start=3.9),
41:seq([7,3],step=.55)+seq([3,7],start=3.15,step=.55),
48:seq([5,3,1],step=.8)+seq([5,3,1],start=4.1,step=.42),
54:seq([3,2,1],amps=[.15,.15,.22])+seq([3,2,1],start=3.8,amps=[.15,.15,.075]),
64:seq([1,2,4,3],step=.43)+seq([1,2,4,3],start=3.8,step=.78),
76:seq([7,3,7])+seq([7,3,3],start=3.8),
84:seq([7,7,3,7],step=.57,slots=[0,1,3,5]),
94:seq([1,3,2],step=.7,ds=[.21,.21,.22])+seq([1,3,2],start=3.9,step=.7,ds=[.21,.21,.58])}
expected={4:'Dua',8:'Ya, kedua urutan sama.',12:'Bunyi kedua',16:'A lalu B',20:'Ya, sama tinggi.',25:'Ya, pola waktunya sama.',34:'Posisi ketiga',41:'Pasangan kedua',48:'Tidak, jawaban lebih cepat.',54:'Kelompok kedua',64:'Urutan nada sama, jarak antarawal nadanya lebih panjang.',76:'Giliran ketiga perlu diubah menjadi A.',84:'A-A-jeda-B-jeda-A',94:'Ya, semua tinggi nada meniru contoh dan bunyi terakhir lebih panjang.'}
groups_expected={4:[[5,5,3]],8:[[1,3,2],[1,3,2]],12:[[3],[3]],16:[[7,3]],20:[[2],[2]],25:[[1,2,3],[1,2,3]],34:[[1,2,3],[1,2,5]],41:[[7,3],[3,7]],48:[[5,3,1],[5,3,1]],54:[[3,2,1],[3,2,1]],64:[[1,2,4,3],[1,2,4,3]],76:[[7,3,7],[7,3,3]],84:[[7,7,3,7]],94:[[1,3,2],[1,3,2]]}
sr=24000;out=S/'rekaman';out.mkdir(exist_ok=True);records=[]
def get_groups(events):
 groups=[]
 for e in events:
  if not groups or e['onset']-groups[-1][-1]['onset']>1.7:groups.append([])
  groups[-1].append(e)
 return groups
with tempfile.TemporaryDirectory(prefix='study-sm47-')as tmp:
 wav=Path(tmp)/'a.wav';mp3=Path(tmp)/'a.mp3'
 for n,events in spec.items():
  y=np.zeros(round(sr*(events[-1][0]+events[-1][3]+.35)),dtype='float32')
  for start,amp,freq,dur in events:
   count=round(sr*dur);x=np.arange(count)/sr
   env=np.minimum(np.minimum(x/.014,(dur-x)/.019),1).clip(0,1)
   tone=amp*env*np.sin(2*np.pi*freq*x)
   i=round(start*sr);y[i:i+count]=tone
  assert max(abs(y))<=.24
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
   middle=(a+b)//2;seg=z[middle-int(sr*.04):middle+int(sr*.04)]
   rms=float(np.sqrt(np.mean(seg**2)))
   fftfreq=float(np.argmax(abs(np.fft.rfft(seg*np.hanning(len(seg)),n=24000)))*sr/24000)
   assert abs(rms-amp/np.sqrt(2))<.015 and abs(fftfreq-freq)<3,(n,rms,fftfreq)
   note=min(hz,key=lambda k:abs(hz[k]-fftfreq))
   checks.append(dict(onset=round(onset,3),duration=round(length,3),rms=round(rms,5),pitch_hz=round(fftfreq,1),decoded_pitch_rank=note))
  gs=get_groups(checks);ranks=[[c['decoded_pitch_rank']for c in g]for g in gs]
  assert ranks==groups_expected[n],(n,ranks)
  gaps=[[round(b['onset']-a['onset'],3)for a,b in zip(g,g[1:])]for g in gs]
  if n==4:assert len(checks)==3 and all(c['duration']<.2 for c in checks[:2]) and checks[2]['duration']>.45
  if n==8:assert ranks[0]==ranks[1] and len(ranks[0])==3
  if n==12:assert checks[1]['duration']>checks[0]['duration']+.3
  if n==16:assert ranks==[[7,3]]
  if n==20:assert ranks[0][0]==ranks[1][0]
  if n==25:assert len(gs[0])==len(gs[1])==3 and all(abs(a-b)<.025 for a,b in zip(gaps[0],gaps[1]))
  if n==34:assert ranks[0][:2]==ranks[1][:2] and ranks[1][2]>ranks[0][2]
  if n==41:assert ranks==[[7,3],[3,7]]
  if n==48:assert ranks[0]==ranks[1] and max(gaps[1])<min(gaps[0])-.3
  if n==54:assert ranks[0][-1]==ranks[1][-1] and gs[0][-1]['rms']>2*gs[1][-1]['rms']
  if n==64:assert ranks[0]==ranks[1] and min(gaps[1])>max(gaps[0])+.3
  if n==76:assert ranks[0][:2]==ranks[1][:2] and ranks[0][-1]==7 and ranks[1][-1]==3
  if n==84:
   slot=(checks[-1]['onset']-checks[0]['onset'])/5
   recovered=[round((c['onset']-checks[0]['onset'])/slot)+1 for c in checks]
   assert recovered==[1,2,4,6]
   assert all(abs((c['onset']-checks[0]['onset'])-(p-1)*slot)<.025 for c,p in zip(checks,recovered))
  if n==94:assert ranks[0]==ranks[1] and gs[1][-1]['duration']>gs[0][-1]['duration']+.25
  assert rows[n][3]==expected[n],(n,rows[n][3])
  h=sha(mp3);(out/(h+'.mp3')).write_bytes(mp3.read_bytes())
  records.append(dict(number=n,sha256=h,bytes=mp3.stat().st_size,seconds=round(len(z)/sr,3),peak=round(float(np.max(abs(z))),5),checks=checks,group_pitch_ranks=ranks,decoded_intervals=gaps,correct_answer=expected[n]))
  print(n,ranks,gaps,flush=True)
assert len(records)==len({r['sha256']for r in records})==14
manifest=dict(status='generated_and_decoded_verified',authored_sha256=sha(src),sample_rate=sr,kind='original digital tones for group-song cues, not human singing',records=records,decoded_events=sum(len(r['checks'])for r in records),human_listening_review=False)
(S/'AUDIO.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
