"""Regenerate one audited correction and replace only its manifest/transcript entry."""
from pathlib import Path
import json,hashlib,tempfile,wave,subprocess,sys
from piper import PiperVoice,SynthesisConfig
H=Path(__file__).resolve().parent;S=H/'stage-08';n=int(sys.argv[1])
src=H/'bi1-01-audio.txt';r=next(l.split('|')for l in src.read_text().splitlines()if l.startswith(str(n)+'|'))
M=json.loads((S/'AUDIO.json').read_text());t=json.loads((S/'TRANSKRIPSI.json').read_text())
assert not(S/'RECEIPT.json').exists()
(S/'AUDIO-BEFORE-LAST.json').write_bytes((S/'AUDIO.json').read_bytes())
(S/'TRANSKRIPSI-BEFORE-LAST.json').write_bytes((S/'TRANSKRIPSI.json').read_bytes())
story=r[2];voice=PiperVoice.load('/tmp/study-piper-model/id_ID-news_tts-medium.onnx')
with tempfile.TemporaryDirectory()as td:
 p=Path(td);wav=p/'source.wav';mp3=p/'voice.mp3';asrwav=p/'asr.wav'
 with wave.open(str(wav),'wb')as w:voice.synthesize_wav(story,w,SynthesisConfig(length_scale=1.2))
 with wave.open(str(wav),'rb')as w:seconds=w.getnframes()/w.getframerate()
 subprocess.run(['ffmpeg','-v','error','-y','-i',str(wav),'-ac','1','-b:a','48k',str(mp3)],check=True)
 b=mp3.read_bytes();digest=hashlib.sha256(b).hexdigest();(S/'rekaman'/(digest+'.mp3')).write_bytes(b)
 subprocess.run(['ffmpeg','-v','error','-y','-i',str(mp3),'-ar','16000','-ac','1',str(asrwav)],check=True)
 proc=subprocess.run(['/tmp/study-whisper-build/bin/whisper-cli','-m','/tmp/study-whisper-small.bin','-f',str(asrwav),'-l','id','-t','4','-ac','1024','-bs','1','-bo','1','-nf','-nt','-otxt','-of',str(p/'asr')],capture_output=True,text=True,check=True)
 text=(p/'asr.txt').read_text().strip();print(n,text,flush=True)
 assert text and .6<seconds<55
 M['records'][n-1]=dict(number=n,story=story,sha256=digest,seconds=round(seconds,2),bytes=len(b))
 t['records'][n-1]=dict(number=n,story=story,audio_sha256=digest,transcript=text)
 M['story_source_sha256']=hashlib.sha256(src.read_bytes()).hexdigest()
 M['last_regenerated_number']=n
 (S/'AUDIO.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n')
 (S/'TRANSKRIPSI.json').write_text(json.dumps(t,ensure_ascii=False,indent=2)+'\n')
