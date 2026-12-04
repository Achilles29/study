"""Stage conversational Indonesian dialogue without publishing the live episode.

Uses the existing Edge consumer TTS client, with native voices and rate control;
no pitch processing, voice cloning, paid API, or runtime network dependency.
"""
import argparse
import array
import asyncio
import hashlib
import json
import math
import shutil
import subprocess
import wave
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT.parent / 'docs/studio-animasi/revision-3'
SAMPLE_RATE = 24000
LEGACY_PROCESSING = 'crop edge silence with 45/85ms safety; loudnorm -18LUFS/-2dBTP; no pitch processing; conversation-v3'
PROCESSING = 'crop edges with 45/85ms safety; shorten only measured silent interiors longer than 350ms to 240ms; loudnorm -18LUFS/-2dBTP; no pitch processing; conversation-v3.1'

SCRIPT = [
    dict(speaker='bima', listener='nara', text='Nar, lihat! Diskon lima puluh, tambah dua puluh. Hemat tujuh puluh persen, kan?', caption='Diskon 50% + 20% = 70%?', gesture='think', camera='close', demo=0, rate='+9%', pause=.14, reaction='curious'),
    dict(speaker='nara', listener='bima', text='Eits... dua puluh persennya dari harga yang mana?', caption='20% dari harga yang mana?', gesture='think', camera='close', demo=0, rate='+5%', pause=.18, reaction='question'),
    dict(speaker='pijar', listener='bima', text='Misal harga awalnya seratus ribu.', caption='Harga awal: Rp100.000', gesture='wave', camera='wide', demo=100, rate='+8%', pause=.16, reaction='explain'),
    dict(speaker='bima', listener='nara', text='Diskon separuh, tinggal lima puluh ribu. Terus?', caption='50% × Rp100.000 = Rp50.000', gesture='point', camera='wide', demo=50, rate='+7%', pause=.12, reaction='question'),
    dict(speaker='nara', listener='bima', text='Dua puluh persen dari lima puluh ribu itu sepuluh ribu, Bim.', caption='20% × Rp50.000 = Rp10.000', gesture='point', camera='wide', demo=50, rate='+5%', pause=.18, reaction='explain'),
    dict(speaker='bima', listener='nara', text='Oh, jadi bayarnya empat puluh ribu?', caption='Rp50.000 − Rp10.000 = Rp40.000', gesture='celebrate', camera='wide', demo=40, rate='+5%', pause=.16, reaction='realize'),
    dict(speaker='pijar', listener='bima', text='Betul. Hematnya enam puluh persen. Bukan tujuh puluh.', caption='Total diskon: 60%, bukan 70%', gesture='point', camera='close', demo=0, rate='+6%', pause=.20, reaction='agree'),
    dict(speaker='bima', listener='nara', text='Wah, hampir aja salah hitung.', caption='Pahami caranya, bukan cuma angkanya.', gesture='celebrate', camera='close', demo=0, rate='+5%', pause=.22, reaction='relieved'),
    dict(speaker='nara', listener='bima', text='Yuk, coba soal lain di Project Pintar.', spokenText='Yuk, coba soal lain di Projek Pintar.', caption='Lanjut coba di projectpintar.com', gesture='wave', camera='wide', demo=0, rate='+3%', pause=.35, reaction='invite'),
]


def run(args):
    subprocess.run(args, check=True)


def read_wav(path):
    with wave.open(str(path), 'rb') as handle:
        assert handle.getsampwidth() == 2 and handle.getnchannels() == 1
        rate = handle.getframerate()
        values = array.array('h', handle.readframes(handle.getnframes()))
    return values, rate


def write_wav(path, samples, rate):
    with wave.open(str(path), 'wb') as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(rate)
        handle.writeframes(samples.tobytes())


def crop_edges(path, output):
    samples, rate = read_wav(path)
    hop = rate // 100
    rms = [math.sqrt(sum((v / 32768) ** 2 for v in samples[i:i+hop]) / max(1, len(samples[i:i+hop]))) for i in range(0, len(samples), hop)]
    threshold = max(.0025, max(rms) * .012)
    voiced = [i for i, value in enumerate(rms) if value > threshold]
    assert voiced, 'Voice recording is silent'
    start = max(0, voiced[0] * hop - int(.045 * rate))
    end = min(len(samples), (voiced[-1] + 1) * hop + int(.085 * rate))
    write_wav(output, samples[start:end], rate)
    return start / rate, (len(samples) - end) / rate


def shorten_silent_interiors(path):
    """Shorten long TTS sentence gaps, never words or breathy voiced material."""
    samples, rate = read_wav(path)
    hop = rate // 100
    rms = [math.sqrt(sum((v / 32768) ** 2 for v in samples[i:i+hop]) / max(1, len(samples[i:i+hop]))) for i in range(0, len(samples), hop)]
    gaps, start = [], None
    for i, value in enumerate(rms + [1]):
        if value < .001 and start is None:
            start = i
        elif value >= .001 and start is not None:
            if (i-start) * hop / rate > .35 and start * hop > .10 * rate and i * hop < len(samples) - .10 * rate:
                # Preserve 120 ms at either side; cut only the silent center.
                gaps.append((start * hop + int(.12 * rate), i * hop - int(.12 * rate)))
            start = None
    result = array.array('h')
    previous = 0
    for first, last in gaps:
        result.extend(samples[previous:first])
        previous = last
    result.extend(samples[previous:])
    write_wav(path, result, rate)
    return [{'start': a/rate, 'end': b/rate} for a, b in gaps]


def retime(value, cuts):
    return value - sum(min(max(value-c['start'], 0), c['end']-c['start']) for c in cuts)


def envelope_and_stats(path):
    samples, rate = read_wav(path)
    hop = rate // 30
    values = [math.sqrt(sum((v / 32768) ** 2 for v in samples[i:i+hop]) / max(1, len(samples[i:i+hop]))) for i in range(0, len(samples), hop)]
    reference = sorted(values)[int(len(values) * .90)] or 1
    shaped = []
    previous = 0
    for value in values:
        target = 0 if value < .006 else min(1, (value / reference) ** .65)
        previous += (target - previous) * (.85 if target > previous else .70)
        shaped.append(round(previous, 3))
    peak = max(abs(v) for v in samples) / 32768
    rms = math.sqrt(sum((v / 32768) ** 2 for v in samples) / len(samples))
    return shaped, len(samples) / rate, {'peak': round(peak, 6), 'rms': round(rms, 6), 'sampleRate': rate, 'clippedSamples': sum(abs(v) >= 32767 for v in samples)}


async def synthesize(text, voice, rate, raw, boundaries):
    for attempt in range(3):
        try:
            words = []
            partial = raw.with_suffix('.part.mp3')
            with partial.open('wb') as output:
                request = edge_tts.Communicate(text, voice, rate=rate, boundary='WordBoundary')
                async for chunk in request.stream():
                    if chunk['type'] == 'audio':
                        output.write(chunk['data'])
                    elif chunk['type'] == 'WordBoundary':
                        words.append({'text': chunk['text'], 'start': chunk['offset'] / 10_000_000, 'end': (chunk['offset'] + chunk['duration']) / 10_000_000})
            assert partial.stat().st_size > 1000 and words
            partial.replace(raw)
            boundaries.write_text(json.dumps(words, ensure_ascii=False, indent=2) + '\n')
            return
        except Exception:
            if attempt == 2:
                raise
            await asyncio.sleep(1 + attempt * 2)


async def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--cache', required=True, type=Path)
    args = parser.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)
    EVIDENCE.mkdir(parents=True, exist_ok=True)
    base = json.loads((ROOT / 'episodes/diskon.json').read_text())
    episode = {k: v for k, v in base.items() if k != 'shots'}
    episode.update(revision=3, shots=[], voice='Dialog neural Indonesia dengan tempo percakapan, jeda bervariasi, dan tanpa perubahan pitch.', subtitle='Bima hampir salah hitung. Nara dan Pijar bantu mencari tahu.')
    cursor = 0
    manifest = []
    for index, draft in enumerate(SCRIPT, 1):
        shot = dict(draft)
        voice = 'id-ID-ArdiNeural' if shot['speaker'] == 'bima' else 'id-ID-GadisNeural'
        text = shot.get('spokenText', shot['text'])
        spec = {'provider': 'Microsoft Edge consumer TTS', 'client': edge_tts.__version__, 'voice': voice, 'rate': shot['rate'], 'pitch': '+0Hz', 'text': text, 'boundary': 'WordBoundary', 'processing': PROCESSING}
        key = hashlib.sha256(json.dumps(spec, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
        raw_key = hashlib.sha256(json.dumps({k:v for k,v in spec.items() if k != 'processing'}, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
        raw, boundaries = args.cache / (raw_key + '.mp3'), args.cache / (raw_key + '-words.json')
        legacy_key = hashlib.sha256(json.dumps(dict(spec, processing=LEGACY_PROCESSING), sort_keys=True, ensure_ascii=False).encode()).hexdigest()
        if not raw.exists() and (args.cache / (legacy_key + '.mp3')).exists():
            shutil.copyfile(args.cache / (legacy_key + '.mp3'), raw)
            shutil.copyfile(args.cache / (legacy_key + '-words.json'), boundaries)
        processed = ROOT / 'assets/audio' / f'conversation-v3-{index:02d}-{shot["speaker"]}-{key[:8]}.wav'
        info_path = args.cache / (key + '-processed.json')
        if not raw.exists() or not boundaries.exists():
            await synthesize(text, voice, shot['rate'], raw, boundaries)
        if not processed.exists() or not info_path.exists():
            decoded, cropped = args.cache / (key + '-decoded.wav'), args.cache / (key + '-cropped.wav')
            run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(raw), '-ar', str(SAMPLE_RATE), '-ac', '1', '-c:a', 'pcm_s16le', str(decoded)])
            trim_start, trim_end = crop_edges(decoded, cropped)
            silent_cuts = shorten_silent_interiors(cropped)
            run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(cropped), '-af', 'loudnorm=I=-18:TP=-2:LRA=9,afade=t=in:d=0.008', '-ar', str(SAMPLE_RATE), '-ac', '1', '-c:a', 'pcm_s16le', str(processed)])
            info_path.write_text(json.dumps({'trimStart': trim_start, 'trimEnd': trim_end, 'silentInteriorCuts': silent_cuts}))
            decoded.unlink()
            cropped.unlink()
        trim = json.loads(info_path.read_text())
        envelope, seconds, stats = envelope_and_stats(processed)
        words = []
        for word in json.loads(boundaries.read_text()):
            start = max(0, retime(word['start'] - trim['trimStart'], trim.get('silentInteriorCuts', [])))
            end = min(seconds, retime(word['end'] - trim['trimStart'], trim.get('silentInteriorCuts', [])))
            if end > start:
                words.append({'text': word['text'], 'start': round(start, 3), 'end': round(end, 3)})
        assert words and stats['clippedSamples'] == 0 and stats['peak'] < .98
        lead = .10 if index == 1 else .06
        duration = round(lead + seconds + shot['pause'], 3)
        shot.update(id=f'shot-{index}', start=round(cursor, 3), duration=duration, voiceOffset=lead, audio='assets/audio/' + processed.name, voiceDuration=round(seconds, 3), envelope=envelope, words=words, voiceId=voice)
        episode['shots'].append(shot)
        cursor += duration
        manifest.append(dict(spec, file=processed.name, sha256=hashlib.sha256(processed.read_bytes()).hexdigest(), duration=round(seconds, 6), voiceOffset=lead, trailingPause=shot['pause'], words=len(words), trim=trim, **stats))
        print(json.dumps({'shot': index, 'speaker': shot['speaker'], 'seconds': round(seconds, 3), 'words': len(words), 'peak': stats['peak']}), flush=True)
    music = ROOT / 'assets/audio/rumah-pintar-score-conversation-v3.wav'
    run(['ffmpeg', '-loglevel', 'error', '-y', '-stream_loop', '-1', '-i', str(ROOT / 'assets/audio/rumah-pintar-score.wav'), '-t', str(round(cursor, 3)), '-af', f'volume=0.58,afade=t=in:d=0.7,afade=t=out:st={max(0,cursor-1.5)}:d=1.5', '-ar', '48000', '-ac', '2', str(music)])
    episode.update(duration=round(cursor, 3), music='assets/audio/' + music.name)
    staged = EVIDENCE / 'diskon-staged.json'
    temp = staged.with_suffix('.tmp')
    temp.write_text(json.dumps(episode, ensure_ascii=False, indent=2) + '\n')
    temp.replace(staged)
    (EVIDENCE / 'voice-manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
    verification = {'shots': len(manifest), 'duration': episode['duration'], 'previousDuration': base['duration'], 'voiceDuration': round(sum(x['duration'] for x in manifest), 3), 'highestPeak': max(x['peak'] for x in manifest), 'clippedSamples': sum(x['clippedSamples'] for x in manifest), 'wordTimings': sum(x['words'] for x in manifest), 'productionEpisodeModified': False, 'stagedEpisode': str(staged)}
    (EVIDENCE / 'audio-verification.json').write_text(json.dumps(verification, indent=2) + '\n')
    print(json.dumps(verification), flush=True)


if __name__ == '__main__':
    asyncio.run(main())
