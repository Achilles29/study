"""Second recognizer pass on selected unclear clips."""
from pathlib import Path
import json,subprocess,sys,concurrent.futures
H=Path(__file__).resolve().parent/'stage-08';M=json.loads((H/'AUDIO.json').read_text())
out=H/'transcript-medium';out.mkdir(exist_ok=True)
ids=list(map(int,sys.argv[1:]));records={r['number']:r for r in M['records']}
def task(n):
 r=records[n];prefix=out/f'{n:03}';wav=H/'transcript'/f'{n:03}.wav'
 assert wav.exists()
 proc=subprocess.run(['/tmp/study-whisper-build/bin/whisper-cli','-m','/tmp/g2-whisper-models/ggml-medium-q5_0.bin','-f',str(wav),'-l','id','-t','4','-ac','1024','-bs','1','-bo','1','-nf','-nt','-otxt','-of',str(prefix)],capture_output=True,text=True)
 assert proc.returncode==0,(n,proc.stderr[-400:]);t=prefix.with_suffix('.txt').read_text().strip();assert t
 print(n,t,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=1) as pool:list(pool.map(task,ids))
