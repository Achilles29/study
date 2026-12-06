"""Fourteen original digital listening examples for appraisal of small performances."""
from pathlib import Path
import hashlib,json,wave,subprocess,tempfile
import numpy as np
H=Path(__file__).resolve().parent;S=H/'stage-48';S.mkdir(exist_ok=True)
assert not(S/'RECEIPT.json').exists()
src=H/'sm1-08.txt';rows={int(r[0]):r for r in (l.split('|')for l in src.read_text().splitlines())}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
hz={1:261.626,2:293.665,3:329.628,4:349.228,5:391.995,6:440.0}
def seq(notes,start=.3,step=.65,slots=None,amps=None,ds=None):
 return [(start+(slots or list(range(len(notes))))[i]*step,(amps or [.14]*len(notes))[i],hz[k],(ds or [.22]*len(notes))[i])for i,k in enumerate(notes)]
spec={
4:seq([3]*4,step=.63,ds=[.15]*4),
8:seq([4]*3,amps=[.19,.19,.08]),
12:seq([2,4,5])+seq([2,4,5],start=3.8),
16:seq([2]*3,step=.57,slots=[0,2,3]),
20:seq([1,3,4],step=.62),
25:seq([3]*2,step=.57)+seq([3]*4,start=3.25,step=.57),
34:seq([2,3,4,2],step=.42)+seq([2,3,4,2],start=4.05,step=.8),
41:seq([1,2,4])+seq([2,5,2],start=3.8),
48:seq([3,5,2],amps=[.075,.23,.075])+seq([3,5,2],start=3.65,amps=[.075,.075,.23]),
54:seq([2,4,1],step=.75,ds=[.19,.19,.19])+seq([2,4,1],start=3.9,step=.75,ds=[.19,.19,.58]),
64:seq([6,4,3,1],step=.58,amps=[.19,.19,.19,.19])+seq([6,4,3,1],start=4.5,step=.58,amps=[.19,.19,.19,.075]),
76:seq([4]*3,step=.52)+seq([4]*2,start=3.75,step=.52,slots=[0,2]),
84:seq([3]*4,step=.54)+seq([3]*4,start=4.1,step=.54,slots=[0,1,3,4]),
94:seq([2,5,3],amps=[.17,.17,.21])+seq([2,5,3],start=3.9,amps=[.17,.17,.075])}
expected={4:'Empat bunyi berulang dengan jarak waktu yang rata.',8:'Bunyi terakhir lebih lembut.',12:'Ya, urutannya sama.',16:'Hitungan 2',20:'Nada makin tinggi dari awal ke akhir.',25:'Contoh pertama',34:'Pengulangan lebih lambat meski urutan nada tetap.',41:'Contoh kedua',48:'Kelompok pertama',54:'Kelompok kedua',64:'Kelompok kedua',76:'Pola kedua kehilangan bunyi tengah.',84:'Kelompok pertama memenuhi target; kelompok kedua memiliki satu selang yang lebih panjang.',94:'Sesuai; motif kedua mengulang urutan tinggi nada dan melembutkan nada terakhir.'}
groups_expected={4:[[3]*4],8:[[4]*3],12:[[2,4,5],[2,4,5]],16:[[2]*3],20:[[1,3,4]],25:[[3]*2,[3]*4],34:[[2,3,4,2],[2,3,4,2]],41:[[1,2,4],[2,5,2]],48:[[3,5,2],[3,5,2]],54:[[2,4,1],[2,4,1]],64:[[6,4,3,1],[6,4,3,1]],76:[[4]*3,[4]*2],84:[[3]*4,[3]*4],94:[[2,5,3],[2,5,3]]}
sr=24000;out=S/'rekaman';out.mkdir(exist_ok=True);records=[]
def get_groups(events):
 groups=[]
 for e in events:
  if not groups or e['onset']-groups[-1][-1]['onset']>1.75:groups.append([])
  groups[-1].append(e)
 return groups
with tempfile.TemporaryDirectory(prefix='study-sm48-')as tmp:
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
  if n==4:assert len(checks)==4 and max(gaps[0])-min(gaps[0])<.025
  if n==8:assert min(c['rms']for c in checks[:2])>2*checks[-1]['rms']
  if n==12:assert ranks[0]==ranks[1] and len(ranks[0])==3
  if n==16:assert abs(gaps[0][0]-2*gaps[0][1])<.04
  if n==20:assert ranks[0][0]<ranks[0][1]<ranks[0][2]
  if n==25:assert len(gs[0])<len(gs[1])
  if n==34:assert ranks[0]==ranks[1] and min(gaps[1])>max(gaps[0])+.3
  if n==41:assert ranks[0][0]!=ranks[0][-1] and ranks[1][0]==ranks[1][-1]
  if n==48:assert np.argmax([c['rms']for c in gs[0]])==1 and np.argmax([c['rms']for c in gs[1]])==2
  if n==54:assert max(c['duration'] for c in gs[0])-min(c['duration']for c in gs[0])<.03 and gs[1][-1]['duration']>max(c['duration']for c in gs[1][:2])+.3
  if n==64:
   assert all(all(a>b for a,b in zip(r,r[1:]))for r in ranks)
   assert abs(gs[0][0]['rms']-gs[0][-1]['rms'])<.01 and gs[1][-2]['rms']>2*gs[1][-1]['rms']
  if n==76:assert len(gs[0])==3 and len(gs[1])==2 and abs(gaps[1][0]-sum(gaps[0]))<.03
  if n==84:assert len(gs[0])==len(gs[1])==4 and max(gaps[0])-min(gaps[0])<.025 and max(gaps[1])-min(gaps[1])>.4
  if n==94:assert ranks[0]==ranks[1] and ranks[0][0]<ranks[0][1]>ranks[0][2] and gs[0][-1]['rms']>2*gs[1][-1]['rms']
  assert rows[n][3]==expected[n],(n,rows[n][3])
  h=sha(mp3);(out/(h+'.mp3')).write_bytes(mp3.read_bytes())
  records.append(dict(number=n,sha256=h,bytes=mp3.stat().st_size,seconds=round(len(z)/sr,3),peak=round(float(np.max(abs(z))),5),checks=checks,group_pitch_ranks=ranks,decoded_intervals=gaps,correct_answer=expected[n]))
  print(n,ranks,gaps,flush=True)
assert len(records)==len({r['sha256']for r in records})==14
manifest=dict(status='generated_and_decoded_verified',authored_sha256=sha(src),sample_rate=sr,kind='original digital listening examples, not live performers',records=records,decoded_events=sum(len(r['checks'])for r in records),human_listening_review=False)
(S/'AUDIO.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
