"""Independent local ASR review of staged audio. This is not a listening review."""
import argparse
import hashlib
import json
import os
import time
from pathlib import Path
from faster_whisper import WhisperModel

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT.parent / 'docs/studio-animasi/revision-4'
MODEL = Path(os.environ.get('STUDIO_ASR_MODEL', '/tmp/pintar-supertonic/asr-model/models--Systran--faster-whisper-small/snapshots/536b0662742c02347bc0e980a01041f333bce120'))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--samples', action='store_true')
    parser.add_argument('--episode', action='store_true')
    args = parser.parse_args()
    assert MODEL.is_dir(), 'Use the existing local model only; no model download is authorized.'
    jobs = []
    if args.samples:
        for take in 'ab':
            sample = json.loads((DOCS / f'voice-sample-{take}.json').read_text())
            jobs.append({'id':f'sample-{take}', 'audio':sample['file'], 'expected':' '.join(x['spokenText'] for x in sample['lines'])})
    if args.episode:
        episode = json.loads((DOCS / 'diskon-staged.json').read_text())
        jobs.extend({'id':x['id'], 'audio':x['audio'], 'expected':x['spokenText']} for x in episode['shots'])
    if not jobs:
        parser.error('Choose --samples and/or --episode.')
    model = WhisperModel(str(MODEL), device='cpu', compute_type='int8', cpu_threads=2, num_workers=1)
    report = {'method':'Local faster-whisper small, CPU int8, language=id, no initial prompt, no VAD, beam size 5.', 'humanListeningPerformed':False, 'limitation':'ASR can check intelligibility and numbers; it cannot establish that the voices feel natural to a human listener.', 'model':str(MODEL), 'items':[]}
    started = time.time()
    for item in jobs:
        item['audioSha256'] = hashlib.sha256((ROOT / item['audio']).read_bytes()).hexdigest()
        segments, info = model.transcribe(str(ROOT / item['audio']), language='id', beam_size=5, vad_filter=False, word_timestamps=True, condition_on_previous_text=False)
        segments = list(segments)
        item['transcript'] = ' '.join(x.text.strip() for x in segments)
        item['duration'] = info.duration
        item['words'] = [{'text':w.word.strip(), 'start':w.start, 'end':w.end, 'probability':round(w.probability,4)} for s in segments for w in (s.words or [])]
        report['items'].append(item)
        print(json.dumps({k:v for k,v in item.items() if k!='words'}, ensure_ascii=False), flush=True)
    report['elapsedSeconds'] = round(time.time() - started, 2)
    name = 'voice-asr-' + ('samples' if args.samples and not args.episode else 'episode' if args.episode and not args.samples else 'review') + '.json'
    (DOCS / name).write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')

if __name__ == '__main__':
    main()
