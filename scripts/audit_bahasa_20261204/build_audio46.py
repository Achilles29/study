"""Fourteen original rhythmic digital cues, not recorded body percussion. Decode-check all keys."""
from pathlib import Path
import hashlib,json,wave,subprocess,tempfile
import numpy as np
H=Path(__file__).resolve().parent;S=H/'stage-46';S.mkdir(exist_ok=True)
assert not(S/'RECEIPT.json').exists()
src=H/'sm1-06.txt';rows={int(r[0]):r for r in (l.split('|')for l in src.read_text().splitlines())}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
L=330;T=660;N=440
def seq(notes,start=.3,step=.6,slots=None,amps=None):
 return [(start+(slots or list(range(len(notes))))[i]*step,(amps or [.14]*len(notes))[i],k,.13)for i,k in enumerate(notes)]
spec={
4:seq([N,N,N]),8:seq([T,L]),12:seq([N]*4,step=.7),16:seq([N]*3,step=.55,slots=[0,1,3]),
20:seq([T,L,T]),25:seq([L,T,L,T]),34:seq([N]*5,step=.45,slots=[0,1,2,5,6]),
41:seq([T,T,L,L])+seq([T,L,T,L],start=4.4),
48:seq([N]*4,step=.52)+seq([N]*3,start=4.2,step=.52),
54:seq([N]*3,amps=[.08,.23,.08]),
64:seq([T,L,T,L],step=.78)+seq([T,L,T,L],start=4.8,step=.42),
76:seq([L,L,T,T])+seq([L,T,L,T],start=4.5),
84:seq([T,L,T,L],step=.56,slots=[0,1,3,5]),
94:seq([T,L,L])+seq([L,L,T],start=3.7)}
expected={4:'Tiga',8:'Tepuk tangan',12:'Teratur, dengan jarak yang sama',16:'Hitungan 3',20:'tepuk, ketuk paha, tepuk',25:'Ya, urutannya sama.',34:'ketiga dan keempat',41:'Kelompok kedua',48:'Kelompok pertama',54:'Posisi kedua',64:'Urutan gerak sama; kelompok kedua lebih cepat.',76:'2 dan 3',84:'tepuk, ketuk, jeda, tepuk, jeda, ketuk',94:'Ya, urutan kedua adalah kebalikan urutan pertama.'}
groups_expected={4:['NNN'],8:['TK'],12:['NNNN'],16:['NNN'],20:['TKT'],25:['KTKT'],34:['NNNNN'],41:['TTKK','TKTK'],48:['NNNN','NNN'],54:['NNN'],64:['TKTK','TKTK'],76:['KKTT','KTKT'],84:['TKTK'],94:['TKK','KKT']}
sr=24000;out=S/'rekaman';out.mkdir(exist_ok=True);records=[]
def get_groups(events):
 groups=[]
 for e in events:
  if not groups or e['onset']-groups[-1][-1]['onset']>1.8:groups.append([])
  groups[-1].append(e)
 return groups
with tempfile.TemporaryDirectory(prefix='study-sm46-')as tmp:
 wav=Path(tmp)/'a.wav';mp3=Path(tmp)/'a.mp3'
 for n,events in spec.items():
  y=np.zeros(round(sr*(events[-1][0]+events[-1][3]+.35)),dtype='float32')
  for start,amp,freq,dur in events:
   count=round(sr*dur);x=np.arange(count)/sr
   env=np.minimum(np.minimum(x/.012,(dur-x)/.018),1).clip(0,1)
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
   code=min({'K':L,'T':T,'N':N},key=lambda k:abs({'K':L,'T':T,'N':N}[k]-fftfreq))
   checks.append(dict(onset=round(onset,3),duration=round(length,3),rms=round(rms,5),pitch_hz=round(fftfreq,1),decoded_cue=code))
  gs=get_groups(checks);codes=[''.join(c['decoded_cue']for c in g)for g in gs]
  assert codes==groups_expected[n],(n,codes)
  gaps=[[round(b['onset']-a['onset'],3)for a,b in zip(g,g[1:])]for g in gs]
  if n==4:assert len(checks)==3
  if n==8:assert codes[0][0]=='T'
  if n==12:assert len(gaps[0])==3 and max(gaps[0])-min(gaps[0])<.025
  if n==16:assert abs(gaps[0][1]-2*gaps[0][0])<.04
  if n==20:assert codes==['TKT']
  if n==25:assert codes[0][:2]==codes[0][2:]
  if n==34:assert np.argmax(gaps[0])==2 and gaps[0][2]>max(gaps[0][:2]+gaps[0][3:])+.6
  if n==41:assert codes[0]!='TKTK' and codes[1]=='TKTK'
  if n==48:assert len(gs[0])>len(gs[1])
  if n==54:assert np.argmax([c['rms']for c in checks])==1 and checks[1]['rms']>2*max(checks[0]['rms'],checks[2]['rms'])
  if n==64:assert codes[0]==codes[1] and max(gaps[1])<min(gaps[0])-.3
  if n==76:assert codes[0][0]==codes[1][0] and codes[0][3]==codes[1][3] and codes[0][1:3]==codes[1][1:3][::-1]
  if n==84:
   slot=(checks[-1]['onset']-checks[0]['onset'])/5
   recovered=[round((c['onset']-checks[0]['onset'])/slot)+1 for c in checks]
   assert recovered==[1,2,4,6]
   assert all(abs((c['onset']-checks[0]['onset'])-(p-1)*slot)<.025 for c,p in zip(checks,recovered))
  if n==94:assert codes[1]==codes[0][::-1] and codes[0]!=codes[1]
  assert rows[n][3]==expected[n],(n,rows[n][3])
  h=sha(mp3);(out/(h+'.mp3')).write_bytes(mp3.read_bytes())
  records.append(dict(number=n,sha256=h,bytes=mp3.stat().st_size,seconds=round(len(z)/sr,3),peak=round(float(np.max(abs(z))),5),checks=checks,group_codes=codes,decoded_intervals=gaps,correct_answer=expected[n]))
  print(n,codes,gaps,flush=True)
assert len(records)==len({r['sha256']for r in records})==14
manifest=dict(status='generated_and_decoded_verified',authored_sha256=sha(src),sample_rate=sr,kind='original digital cues for body rhythm, not recordings of body percussion',records=records,decoded_events=sum(len(r['checks'])for r in records),human_listening_review=False)
(S/'AUDIO.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
