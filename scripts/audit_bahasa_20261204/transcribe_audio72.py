"""ASR of final MP3 as independent machine evidence, not human auditory review."""
from pathlib import Path
import json,subprocess,concurrent.futures,hashlib
H=Path(__file__).resolve().parent/'stage-72';M=json.loads((H/'AUDIO.json').read_text())
whisper='/tmp/study-whisper-build/bin/whisper-cli';model='/tmp/study-whisper-small.bin'
out=H/'transcript-final';out.mkdir(exist_ok=True)
prior={r['number']:r for r in json.loads((H/'TRANSKRIPSI.json').read_text())['records']} if (H/'TRANSKRIPSI.json').exists() else {}
def task(r):
 n=r['number'];audio=H/'rekaman'/(r['sha256']+'.mp3');prefix=out/f'{n:03}'
 assert hashlib.sha256(audio.read_bytes()).hexdigest()==r['sha256']
 if n in prior and prior[n]['audio_sha256']==r['sha256']:return prior[n]
 wav=prefix.with_suffix('.wav')
 subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',str(audio),'-ar','16000','-ac','1',str(wav)],check=True)
 proc=subprocess.run([whisper,'-m',model,'-f',str(wav),'-l','id','-t','3','-ac','1024','-bs','1','-bo','1','-nf','-nt','-otxt','-of',str(prefix)],capture_output=True,text=True)
 assert proc.returncode==0,(n,proc.stderr[-400:])
 t=prefix.with_suffix('.txt').read_text().strip();assert t
 print(n,t,flush=True)
 return dict(number=n,audio_sha256=r['sha256'],story=r['story'],transcript=t)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:rows=list(pool.map(task,M['records']))
(H/'TRANSKRIPSI.json').write_text(json.dumps(dict(model='whisper small multilingual',records=rows),ensure_ascii=False,indent=2)+'\n')
