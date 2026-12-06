"""Independent local transcription, no provider uploads or model download."""
import hashlib,json,os,time
from pathlib import Path
from faster_whisper import WhisperModel
ROOT=Path(__file__).resolve().parents[1]
DOCS=ROOT.parent/'docs/studio-animasi/revision-5'
MODEL=Path(os.environ.get('STUDIO_ASR_MODEL','/tmp/pintar-supertonic/asr-model/models--Systran--faster-whisper-small/snapshots/536b0662742c02347bc0e980a01041f333bce120'))
assert MODEL.is_dir(),'Use an existing local ASR model.'
model=WhisperModel(str(MODEL),device='cpu',compute_type='int8',cpu_threads=2,num_workers=1)
profiles=json.loads((DOCS/'voice-cast.json').read_text())
episode=json.loads((DOCS/'diskon-staged.json').read_text())
jobs=[c['sample'] for c in profiles.values()]+episode['shots']
report={'method':'Local faster-whisper small, CPU int8, beam5, language=id, no VAD, no initial prompt.','subjectiveListening':False,'items':[]}
for shot in jobs:
 path=ROOT/shot['audio']
 segments,info=model.transcribe(str(path),language='id',beam_size=5,vad_filter=False,word_timestamps=True,condition_on_previous_text=False)
 segments=list(segments)
 item={'id':shot['id'],'speaker':shot['speaker'],'voiceId':shot['voiceId'],'audio':shot['audio'],'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'expected':shot['spokenText'],'transcript':' '.join(s.text.strip() for s in segments),'words':[{'text':w.word,'start':w.start,'end':w.end,'probability':round(w.probability,4)} for s in segments for w in s.words or []]}
 report['items'].append(item);(DOCS/'voice-asr.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in item.items() if k!='words'},ensure_ascii=False),flush=True)
