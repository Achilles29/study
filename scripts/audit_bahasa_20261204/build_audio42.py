"""Original digital pulse/beat clips and decoded-onset/overlay checks."""
from pathlib import Path
import json,hashlib,subprocess,wave,tempfile
import numpy as np
H=Path(__file__).resolve().parent;S=H/'stage-42';S.mkdir(exist_ok=True)
assert not (S/'RECEIPT.json').exists()
src=H/'sm1-02.txt';rows={int(l.split('|')[0]):l.split('|') for l in src.read_text().splitlines()}
sr=24000;duration=.23;count=int(sr*duration)
t=np.arange(count)/sr
env=np.exp(-t*13)*np.minimum(t/.012,1)*np.minimum((duration-t)/.025,1)
def pulse(freq):return np.sin(2*np.pi*freq*t)*env
base=pulse(290);other=pulse(410);high=pulse(930)
# (relative onset seconds, base type, amplitude, overlay)
def group(times,amp=.13,kind='base',accents=()):
 return [(float(x),kind,float(amp),k in accents) for k,x in enumerate(times,1)]
def pair(a,b):
 off=a[-1][0]+2.1
 return a+[(x+off,k,v,h) for x,k,v,h in b]
spec={
4:group([0,.70,1.4,2.1]),
8:group([0,.31,1.22,1.65]),
12:pair(group([0,.88,1.76]),group([0,.44,.88])),
16:pair(group([0,.58,1.16,1.74]),group([0,.34,1.22,1.66])),
20:[(x,'base',v,False)for x,v in zip([0,.6,1.2,1.8],[.085,.16,.085,.16])],
25:group([0,.64,2.05]),
34:pair(group([0,.66,1.32,1.98]),group([0,.66,1.32,1.98],kind='other')),
41:group([0,.70,1.4,2.1],accents=(1,3)),
48:pair(group([0,.33,1.31,1.72],amp=.17),group([0,.6,1.2,1.8],amp=.09)),
64:pair(group([0,.62,1.24,1.86]),group([0,.62,1.24])),
84:group([0,.74,1.48,2.22],accents=(1,2,4)),
94:pair(group([0,.65,1.30,1.95],accents=(1,3)),group([0,.65,1.30,1.95],accents=(2,4)))
}
expected={4:'empat',8:'berubah-ubah atau tidak rata',12:'kelompok kedua',16:'kelompok pertama saja',20:'tidak, jarak waktu tetap sama',25:'tiga',34:'tidak, kedua kelompok mempunyai jarak ketuk sama',41:'1 dan 3',48:'kelompok kedua saja',64:'kelompok pertama memiliki empat ketuk, kelompok kedua tiga, tetapi tempo sama',84:'hitungan ketiga',94:'2 dan 4'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
out=S/'rekaman';out.mkdir(exist_ok=True);records=[]
# Independent decoded onset finder, not based on expected onset positions.
def onsets(y):
 block=int(sr*.01);l=len(y)//block
 rms=np.sqrt(np.mean(y[:l*block].reshape(l,block)**2,axis=1))
 active=rms>.006
 starts=[];ends=[];inside=False
 for i,val in enumerate(active):
  if val and not inside:starts.append(i);inside=True
  if not val and inside:ends.append(i);inside=False
 if inside:ends.append(l)
 # Merge short interruptions within each single synthesized pulse.
 seg=[]
 for a,b in zip(starts,ends):
  if seg and a-seg[-1][1]<8:seg[-1]=(seg[-1][0],b)
  else:seg.append((a,b))
 return [a*.01 for a,b in seg if b-a>=3]
with tempfile.TemporaryDirectory(prefix='study-music42-')as tmp:
 tmp=Path(tmp);wav=tmp/'source.wav';mp3=tmp/'encoded.mp3'
 for number,events in spec.items():
  # Number-specific absolute offset avoids accidental duplicate MP3 content.
  start=.45+(number%11)*.011
  pcm=np.zeros(int(sr*(start+events[-1][0]+.9)))
  for x,kind,amp,accent in events:
   wavelet=(base if kind=='base' else other)*amp
   if accent:wavelet=wavelet+high*.15
   ix=round(sr*(start+x));pcm[ix:ix+count]=wavelet
  assert np.max(np.abs(pcm))<.34
  with wave.open(str(wav),'wb')as w:
   w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(np.round(pcm*32767).astype('<i2').tobytes())
  subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',str(wav),'-b:a','64k','-ar',str(sr),'-ac','1',str(mp3)],check=True)
  y=np.frombuffer(subprocess.check_output(['ffmpeg','-nostdin','-v','error','-i',str(mp3),'-ar',str(sr),'-ac','1','-f','f32le','-']),dtype='<f4')
  assert abs(len(y)-len(pcm))<sr*.08 and np.max(np.abs(y))<.36
  detected=onsets(y);assert len(detected)==len(events),(number,detected)
  assert all(abs(a-(start+e[0]))<.045 for a,e in zip(detected,events)),(number,detected,events)
  checks=[]
  for i,(x,kind,amp,accent) in enumerate(events):
   ix=round(sr*(start+x));z=y[ix:ix+count]
   # Correlate decoded waveform with independent reference components.
   assert len(z)==count
   coeff={k:float(np.dot(z,v)/np.dot(v,v))for k,v in [('base',base),('other',other),('high',high)]}
   kmax=max(('base','other'),key=lambda k:abs(coeff[k]))
   assert kmax==kind and abs(coeff[kind]-amp)<.035,(number,i,coeff)
   is_accent=coeff['high']>.06
   assert is_accent==accent,(number,i,coeff)
   checks.append(dict(position=i+1,expected_onset=round(start+x,4),detected_onset=round(detected[i],4),base_type=kmax,base_coefficient=round(coeff[kind],5),high_coefficient=round(coeff['high'],5),decoded_accent=is_accent))
  # Split audible groups at long separator, then evaluate timing using decoded onset intervals.
  groups=[]
  for c in checks:
   if not groups or c['detected_onset']-groups[-1][-1]['detected_onset']>1.7:groups.append([])
   groups[-1].append(c)
  # #25 has a long gap shorter than group separator; its question only counts total.
  intervals=[[round(b['detected_onset']-a['detected_onset'],3)for a,b in zip(g,g[1:])]for g in groups]
  regular=[len(v)>=2 and max(v)-min(v)<.06 for v in intervals]
  med=[float(np.median(v)) if v else None for v in intervals]
  acc=[[i+1 for i,c in enumerate(g)if c['decoded_accent']]for g in groups]
  if number==4:assert len(checks)==4 and regular==[True]
  if number==8:assert len(checks)==4 and regular==[False]
  if number==12:assert len(groups)==2 and [len(g)for g in groups]==[3,3] and regular==[True,True] and med[0]-med[1]>.2
  if number==16:assert len(groups)==2 and regular==[True,False]
  if number==20:assert regular==[True] and len(checks)==4 and checks[0]['base_coefficient']<checks[1]['base_coefficient'] and checks[2]['base_coefficient']<checks[3]['base_coefficient']
  if number==25:assert len(checks)==3
  if number==34:assert regular==[True,True] and abs(med[0]-med[1])<.06 and groups[0][0]['base_type']!=groups[1][0]['base_type']
  if number==41:assert regular==[True] and acc==[[1,3]]
  if number==48:assert regular==[False,True] and groups[0][0]['base_coefficient']>groups[1][0]['base_coefficient']
  if number==64:assert [len(g)for g in groups]==[4,3] and regular==[True,True] and abs(med[0]-med[1])<.06
  if number==84:assert regular==[True] and acc==[[1,2,4]]
  if number==94:assert regular==[True,True] and acc==[[1,3],[2,4]]
  assert rows[number][3]==expected[number]
  h=sha(mp3);dest=out/(h+'.mp3');dest.write_bytes(mp3.read_bytes())
  records.append(dict(number=number,sha256=h,seconds=round(len(y)/sr,3),bytes=dest.stat().st_size,peak=round(float(np.max(np.abs(y))),5),checks=checks,group_counts=[len(g)for g in groups],decoded_intervals=intervals,regular_groups=regular,decoded_accent_positions=acc,correct_answer=expected[number]))
  print(number,len(checks),intervals,acc,h[:12],flush=True)
assert len(records)==len({r['sha256']for r in records})==12
(S/'AUDIO.json').write_text(json.dumps(dict(status='generated_and_decoded_verified',authored_sha256=sha(src),generator_sha256=sha(Path(__file__)),kind='original synthesized beats and high overlay, no claim of real instruments',sample_rate=sr,records=records,decoded_events=sum(len(r['checks'])for r in records),human_listening_review=False,limits=['Decoded onsets and reference components verified; no human audition or psychometric listening calibration. Playback at comfortable volume.']),ensure_ascii=False,indent=2)+'\n')
