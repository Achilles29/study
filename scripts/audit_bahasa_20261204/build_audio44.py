"""Fourteen synthetic dynamics examples; decoded relative amplitudes, timings, pitch, duration."""
from pathlib import Path
import hashlib,json,wave,subprocess,tempfile
import numpy as np
H=Path(__file__).resolve().parent; R=H.parents[1]; S=H/'stage-44';S.mkdir(exist_ok=True)
assert not(S/'RECEIPT.json').exists()
src=H/'sm1-04.txt';rows={int(r[0]):r for r in (l.split('|')for l in src.read_text().splitlines())}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def seq(amps,start=.3,step=.6,freqs=None,ds=None):
 return [(start+i*step,a,(freqs or [440]*len(amps))[i],(ds or [.16]*len(amps))[i])for i,a in enumerate(amps)]
L=.075;M=.14;K=.25
spec={4:seq([K,L]),8:seq([L,K]),12:seq([L,M,K]),16:seq([L,K,L]),20:seq([K,L,K,L]),25:seq([M,M]),34:seq([K,M,L]),41:seq([L,K,L])+seq([K,L,K],start=3.5),48:seq([L,L,L,K])+seq([K,L,L,K],start=4.1),54:seq([L,K,L],freqs=[440,440,660]),64:seq([K,L,K],step=.8)+seq([K,L,K],start=4.1,step=.4),76:seq([L,K,K,L])+seq([L,K,L,K],start=4.1),84:seq([L,K,M],step=.8,ds=[.4,.16,.16]),94:seq([L,M,K])+seq([K,M,L],start=3.5)}
expected={4:'Bunyi pertama',8:'Bunyi pertama',12:'makin kuat',16:'Kedua',20:'Kuat, lembut, kuat, lembut',25:'Kedua bunyi sama kuat',34:'Lebih lembut',41:'Kelompok kedua',48:'Kelompok pertama',54:'Tidak; bunyi kedua yang lebih kuat.',64:'Pola dinamika sama, kelompok kedua lebih cepat.',76:'Pada kelompok pertama, tukar tingkat bunyi 3 dan 4.',84:'Bunyi pertama paling panjang; bunyi kedua paling kuat.',94:'Rangkaian pertama naik, kedua turun.'}
sr=24000
out=S/'rekaman';out.mkdir(exist_ok=True)
records=[]
def get_groups(events):
 groups=[]
 for e in events:
  if not groups or e['onset']-groups[-1][-1]['onset']>1.6:groups.append([])
  groups[-1].append(e)
 return groups
with tempfile.TemporaryDirectory(prefix='study-sm44-')as tmp:
 wav=Path(tmp)/'a.wav';mp3=Path(tmp)/'a.mp3'
 for n,events in spec.items():
  y=np.zeros(round(sr*(events[-1][0]+events[-1][3]+.3)),dtype='float32')
  for start,amp,hz,dur in events:
   count=round(sr*dur);x=np.arange(count)/sr
   env=np.minimum(np.minimum(x/.018,(dur-x)/.018),1).clip(0,1)
   tone=amp*env*np.sin(2*np.pi*hz*x)
   i=round(start*sr);y[i:i+count]=tone
  assert max(abs(y))<=.251
  with wave.open(str(wav),'wb')as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(np.round(y*32767).astype('<i2').tobytes())
  subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-i',str(wav),'-b:a','64k','-ac','1',str(mp3)],check=True)
  z=np.frombuffer(subprocess.check_output(['ffmpeg','-nostdin','-v','error','-i',str(mp3),'-ar',str(sr),'-ac','1','-f','f32le','-']),dtype='<f4')
  assert np.max(abs(z))<.30 and abs(len(z)-len(y))<sr*.04
  # Detect actual sound runs from 10ms RMS windows, independently of scheduled positions.
  frame=sr//100;val=np.sqrt(np.mean(z[:len(z)//frame*frame].reshape(-1,frame)**2,axis=1))
  active=np.flatnonzero(val>.018);runs=np.split(active,np.where(np.diff(active)>1)[0]+1)
  assert len(runs)==len(events),(n,runs)
  checks=[]
  for (start,amp,hz,dur),run in zip(events,runs):
   a,b=int(run[0])*frame,int(run[-1]+1)*frame
   onset=a/sr;length=(b-a)/sr
   assert abs(onset-start)<.035 and abs(length-dur)<.04,(n,onset,length)
   # Central 80ms amplitude, FFT pitch independent of the generator.
   middle=(a+b)//2;seg=z[middle-int(sr*.04):middle+int(sr*.04)]
   rms=float(np.sqrt(np.mean(seg**2)))
   freq=float(np.argmax(abs(np.fft.rfft(seg*np.hanning(len(seg)),n=24000)))*sr/24000)
   assert abs(rms-amp/np.sqrt(2))<.015 and abs(freq-hz)<3,(n,rms,freq)
   checks.append(dict(onset=round(onset,3),duration=round(length,3),rms=round(rms,5),pitch_hz=round(freq,1)))
  gs=get_groups(checks);levels=[[c['rms'] for c in g]for g in gs]
  level_codes=[['K' if v>.14 else 'L' if v<.07 else 'M' for v in g]for g in levels]
  intervals=[[round(b['onset']-a['onset'],3)for a,b in zip(g,g[1:])]for g in gs]
  codes={4:['KL'],8:['LK'],12:['LMK'],16:['LKL'],20:['KLKL'],25:['MM'],34:['KML'],41:['LKL','KLK'],48:['LLLK','KLLK'],54:['LKL'],64:['KLK','KLK'],76:['LKKL','LKLK'],84:['LKM'],94:['LMK','KML']}
  assert [''.join(c)for c in level_codes]==codes[n],(n,levels)
  if n==25:assert abs(levels[0][0]-levels[0][1])<.004
  if n==54:assert checks[2]['pitch_hz']>checks[1]['pitch_hz'] and levels[0][1]>max(levels[0][0],levels[0][2])
  if n==64:assert max(intervals[1])<min(intervals[0])-.3 and all(max(g)-min(g)<.025 for g in intervals)
  if n==84:assert checks[0]['duration']>max(c['duration']for c in checks[1:])+.15 and checks[1]['rms']>max(checks[0]['rms'],checks[2]['rms'])
  assert rows[n][3]==expected[n]
  h=sha(mp3);(out/(h+'.mp3')).write_bytes(mp3.read_bytes())
  records.append(dict(number=n,sha256=h,bytes=mp3.stat().st_size,seconds=round(len(z)/sr,3),peak=round(float(np.max(abs(z))),5),checks=checks,group_codes=codes[n],decoded_intervals=intervals,correct_answer=expected[n]))
  print(n,codes[n],intervals,flush=True)
assert len(records)==len({r['sha256']for r in records})==14
# Some auditory pairs may be identical if the same amplitude sequence is intentionally reused;
# every clip here has distinct full waveform or timing. No absolute dB claims.
manifest=dict(status='generated_and_decoded_verified',authored_sha256=sha(src),sample_rate=sr,kind='original digital tones for relative dynamics, not real instruments',records=records,decoded_events=sum(len(r['checks'])for r in records),human_listening_review=False)
(S/'AUDIO.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
