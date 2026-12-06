"""Verify answers independently from decoded MP3 events rather than synthesis spec."""
from pathlib import Path
import hashlib,json,subprocess
import numpy as np
H=Path(__file__).resolve().parent;S=H/'stage-58';root=H.parents[1]
assert not(S/'RECEIPT.json').exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
p=S/'AUDIO.json';m=json.loads(p.read_text());src=H/'st1-02.txt'
rows={int(v[0]):v for v in (l.split('|')for l in src.read_text().splitlines())}
assert sha(src)==m['authored_sha256'];reports=[]
for rec in m['records']:
 n=rec['number'];f=S/'rekaman'/(rec['sha256']+'.mp3');assert sha(f)==rec['sha256']
 sr=24000;z=np.frombuffer(subprocess.check_output(['ffmpeg','-nostdin','-v','error','-i',str(f),'-ar',str(sr),'-ac','1','-f','f32le','-']),dtype='<f4')
 frame=sr//200;v=np.sqrt(np.mean(z[:len(z)//frame*frame].reshape(-1,frame)**2,axis=1))
 hits=np.flatnonzero(v>.014);runs=np.split(hits,np.where(np.diff(hits)>1)[0]+1)
 groups=[]
 for run in runs:
  a,b=int(run[0])*frame,int(run[-1]+1)*frame;mid=(a+b)//2;seg=z[mid-sr//40:mid+sr//40]
  e=dict(onset=a/sr,duration=(b-a)/sr,rms=float(np.sqrt(np.mean(seg**2))),pitch=float(np.argmax(abs(np.fft.rfft(seg*np.hanning(len(seg)),n=sr)))))
  if not groups or e['onset']-groups[-1][-1]['onset']>1.8:groups.append([])
  groups[-1].append(e)
 gaps=[np.diff([e['onset']for e in g])for g in groups];counts=[len(g)for g in groups]
 def steady(g):return max(g)-min(g)<.025
 def slots(g): 
  intervals=np.diff([e['onset'] for e in g]);step=min(intervals);return [int(round((e['onset']-g[0]['onset'])/step))+1 for e in g]
 def highs(g):return [i+1 for i,e in enumerate(g)if e['pitch']>425]
 if n==4:assert counts==[4] and steady(gaps[0]);ans='empat kali'
 elif n==8:assert counts==[4,4] and all(steady(g)for g in gaps) and min(gaps[0])>max(gaps[1])+.15;ans='kelompok kedua'
 elif n==12:assert counts==[3] and slots(groups[0])==[1,3,4];ans='2'
 elif n==20:assert counts==[4,3];ans='kelompok pertama'
 elif n==25:assert counts==[4,4] and all(steady(g)for g in gaps) and min(gaps[1])>max(gaps[0])+.15;ans='kelompok pertama'
 elif n==34:assert counts==[4] and highs(groups[0])==[3];ans='bunyi ketiga'
 elif n==38:assert counts==[4] and slots(groups[0])==[1,2,4,5];ans='hitungan ketiga'
 elif n==44:assert counts==[3,4] and all(steady(g)for g in gaps) and min(gaps[0])>max(gaps[1])+.2;ans='kelompok pertama'
 elif n==49:assert counts==[4] and highs(groups[0])==[2,4];ans='bunyi kedua dan keempat'
 elif n==55:assert counts==[5] and highs(groups[0])==[5];ans='empat gerak'
 elif n==58:assert counts==[3,3] and slots(groups[0])==slots(groups[1])==[1,3,4] and np.allclose(gaps[0],gaps[1],atol=.025);ans='Ya, kedua pola mempunyai susunan selang yang sama.'
 elif n==64:assert counts==[3,3] and slots(groups[0])==[1,3,4] and slots(groups[1])==[1,2,4];ans='kelompok kedua'
 elif n==72:assert counts==[4,4] and all(steady(g)for g in gaps) and np.allclose(gaps[0],gaps[1],atol=.025) and min(e['rms'] for e in groups[0])>2*max(e['rms']for e in groups[1]);ans='Tempo tetap sama karena selang antar bunyi sama.'
 elif n==80:assert counts==[4,3] and steady(gaps[0]) and slots(groups[1])==[1,3,4] and abs(gaps[0][0]-gaps[1][-1])<.025;ans='2'
 elif n==88:assert counts==[4] and [i+1 for i,e in enumerate(groups[0])if e['duration']>.3]==[2,4] and min(groups[0][i]['duration'] for i in [1,3])>max(groups[0][i]['duration'] for i in [0,2])+.2;ans='bunyi kedua dan keempat'
 elif n==96:assert counts==[4,4] and highs(groups[0])==highs(groups[1])==[2,4] and all(steady(g)for g in gaps) and min(gaps[0])>max(gaps[1])+.2;ans='Urutan buka-tutup-buka-tutup sama; kelompok kedua lebih cepat.'
 else:raise AssertionError(n)
 assert ans==rows[n][3]==rec['correct_answer']
 reports.append(dict(number=n,derived_answer=ans,counts=counts,decoded_intervals=[[round(float(v),3)for v in g]for g in gaps],measured_events=[[{k:round(v,5)for k,v in e.items()}for e in g]for g in groups],sha256=rec['sha256']))
assert len(reports)==16
(S/'AUDIO-REVIEW.json').write_text(json.dumps(dict(status='decoded_answer_reference_verified',audio_manifest_sha256=sha(p),checks=reports,scope='independent 5ms frame extraction from final MP3; onset, duration, pitch, relative RMS and answer checked; no human listening claim'),ensure_ascii=False,indent=2)+'\n')
folder=root/'docs/kurikulum/kelas-01-sd/bank-soal/seni-tari/02-gerak-mengikuti-ketukan'
for path in [root/'assets/question-audio',folder/'rekaman-revisi-20261204']:
 path.mkdir(exist_ok=True,parents=True)
 for rec in m['records']:
  f=S/'rekaman'/(rec['sha256']+'.mp3');dst=path/f.name
  if dst.exists():assert sha(dst)==rec['sha256']
  else:dst.write_bytes(f.read_bytes())
  assert sha(dst)==rec['sha256']
print('independently decoded and staged',len(reports))
