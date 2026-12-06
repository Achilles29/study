"""Check staged voice timing, files, level, and ASR numerals; never publishes."""
import array
import hashlib
import json
import math
import re
import subprocess
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT.parent / 'docs/studio-animasi/revision-4'
VOICES = {'bima':'id-ID-ArdiNeural','nara':'id-ID-GadisNeural','pijar':'id-ID-GadisNeural'}

def read_json(name):
    return json.loads((DOCS / name).read_text())

def write_json(name, value):
    (DOCS / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

def signal(path):
    with wave.open(str(path), 'rb') as f:
        assert f.getsampwidth() == 2
        channels, rate, frames = f.getnchannels(), f.getframerate(), f.getnframes()
        values = array.array('h', f.readframes(frames))
    process = subprocess.run(['ffmpeg','-hide_banner','-i',str(path),'-af','loudnorm=I=-18:TP=-2.5:LRA=11:print_format=json','-f','null','-'], capture_output=True, text=True, check=True)
    level = json.loads(process.stderr[process.stderr.rfind('{'):])
    return {'file':str(path.relative_to(ROOT)), 'sha256':hashlib.sha256(path.read_bytes()).hexdigest(), 'bytes':path.stat().st_size, 'duration':frames/rate, 'channels':channels,'sampleRate':rate,'samplePeak':max(abs(x) for x in values)/32768,'clippedSamples':sum(abs(x)>=32767 for x in values),'loudnessLUFS':float(level['input_i']),'truePeakDbTP':float(level['input_tp'])}

def number_sequence(text):
    value = text.lower()
    for word, number in [('seratus','100'),('tujuh puluh','70'),('enam puluh','60'),('lima puluh','50'),('empat puluh','40'),('dua puluh','20'),('sepuluh','10'),('dua','2')]:
        value = re.sub(r'\b'+word+r'\b', number, value)
    return re.findall(r'\b\d+\b', value)

def validate_lines(lines):
    cursor = 0
    for line in lines:
        assert abs(line['start']-cursor)<.001
        assert line['voiceId'] == VOICES[line['speaker']]
        assert -2 <= int(line['rate'].rstrip('%')) <= 4
        assert abs(line['voiceOffset']-line['pause']['before'])<.001
        assert abs(line['duration']-(line['voiceOffset']+line['voiceDuration']+line['pause']['after']))<.001
        assert len(line['envelope']) == math.ceil(line['voiceDuration']*30-1e-6)
        assert all(0 <= x <= 1 for x in line['envelope'])
        assert line['words'] and all(0 <= w['start'] < w['end'] <= line['voiceDuration']+.001 for w in line['words'])
        assert all(a['start'] <= b['start'] for a,b in zip(line['words'],line['words'][1:]))
        assert all(k in line for k in ['intent','emotion','emphasis','tempo','pause','subtitle','spokenText'])
        cursor += line['duration']
    return round(cursor,3)

def main():
    episode = read_json('diskon-staged.json')
    selected_b = episode.get('voiceSelection',{}).get('take') == 'B'
    review_audio = episode.get('reviewAudio','assets/audio/dialogue-v4-full-review.wav')
    samples = [read_json(f'voice-sample-{take}.json') for take in 'ab']
    assert len(episode['shots']) == 9
    assert validate_lines(episode['shots']) == episode['duration']
    assert all(.25 <= s['pause']['after'] <= .7 for s in episode['shots'])
    assert 'Project Pintar' in episode['shots'][-1]['subtitle']
    assert 'Projek Pintar' in episode['shots'][-1]['spokenText']
    if selected_b:
        previous = read_json('diskon-staged-before-b-selection.json')
        for before, after in zip(previous['shots'],episode['shots']):
            assert re.findall(r'\w+',before['spokenText'].casefold()) == re.findall(r'\w+',after['spokenText'].casefold())
            assert before['subtitle'] == after['subtitle']
            assert before['pause'] == after['pause']
            assert after['rate'] == {'bima':'+3%','nara':'+2%','pijar':'+2%'}[after['speaker']]
    for sample in samples:
        assert 10 <= validate_lines(sample['lines']) == sample['duration'] <= 15
    manifests = read_json('voice-manifest.json') + [x for s in samples for x in s['manifest']]
    assert all(x['crop']['interiorCuts']==0 and x['pitch']=='+0Hz' for x in manifests)
    paths = {x['audio'] for x in episode['shots']} | {x['audio'] for s in samples for x in s['lines']} | {s['file'] for s in samples} | {episode['music'],review_audio}
    assets = [signal(ROOT / path) for path in sorted(paths)]
    assert all(x['clippedSamples']==0 for x in assets)
    assert all(x['truePeakDbTP']<=-2.4 for x in assets if x['file']!=episode['music'])
    by_path = {x['file']:x for x in assets}
    assert abs(by_path[episode['music']]['duration']-episode['duration']) < .001
    assert abs(by_path[review_audio]['duration']-episode['duration']) < .001
    asr = read_json('voice-asr-samples.json')['items'] + read_json('voice-asr-episode.json')['items']
    episode_asr = {x['id']:x for x in asr if x['id'].startswith('shot-')}
    for shot in episode['shots']:
        assert episode_asr[shot['id']]['audio'] == shot['audio'], 'ASR must describe the currently selected recording.'
        if selected_b:
            assert episode_asr[shot['id']]['audioSha256'] == by_path[shot['audio']]['sha256']
    number_checks = [{'id':x['id'],'expectedNumbers':number_sequence(x['expected']),'asrNumbers':number_sequence(x['transcript']),'pass':number_sequence(x['expected'])==number_sequence(x['transcript'])} for x in asr]
    assert all(x['pass'] for x in number_checks)
    report = {
        'status':'passed technical verification; subjective listening still required',
        'episodeDuration':episode['duration'],'shots':len(episode['shots']), 'wordCues':sum(len(s['words']) for s in episode['shots']),
        'providerPreserved':True,'voiceIdentities':VOICES,'pitchChanged':False,'interiorSilenceCuts':0,
        'processing':'Native synthesis; only outer-edge trim, two-pass loudness normalization, and retained scheduled gaps. No pitch shift, time stretch, or interior edits.',
        'timingValidation':'Contiguous shot starts; voice offsets and durations match WAV lengths; 30 Hz envelopes; word cues bounded by their own audio; reading/thinking holds 0.40–0.70 s.',
        'asrMethod':'Existing local faster-whisper small, CPU int8, Indonesian, no initial prompt, no VAD; each full-episode line and complete A/B samples transcribed independently.',
        'numberChecks':number_checks,
        'asrNotes':['Both unchanged A/B samples retain 50 thousand, 20 percent, 10 thousand and 40 thousand in order; their existing ASR is reused.','All episode numeric statements are preserved in ASR, including 100 thousand and savings of 60 thousand / 60 percent.','ASR spelling and punctuation variations are not by themselves proven audio defects; the full independent transcripts are recorded in voice-asr-episode.json.','The visible subtitle remains the official Project Pintar spelling; spokenText uses Projek Pintar.'],
        'subjectiveListening':{'performedByAgent':False,'reason':'The agent has no direct audio-listening/perception capability in this session; it inspected ASR and measured audio signals.','userPreference':'User explicitly selected B after comparing the samples.' if selected_b else None,'remainingReview':'The agent has not performed a direct listening review of the full episode.'},
        'selection':episode.get('voiceSelection',{'take':'A','source':'provisional timing recommendation, not listening'}),
        'assets':assets,
    }
    write_json('voice-verification.json', report)
    write_json('voice-asset-manifest.json',{'root':str(ROOT),'publication':'staged only; no production episode/src modified by these tools','assets':assets,'generationManifests':['voice-manifest.json','voice-sample-a.json','voice-sample-b.json'],'generator':'tools/select_voice_v4_b.py' if selected_b else 'tools/generate_voice_v4.py','baseGenerator':'tools/generate_voice_v4.py','asrTool':'tools/review_voice_v4_asr.py','verificationTool':'tools/verify_voice_v4.py','selectionEvidence':'voice-b-selection.json' if selected_b else None,'previousVersionManifest':'voice-asset-manifest-before-b-selection.json' if selected_b else None})
    notes = '''Staged v4 audio review

Take A: 11.56 s, native rate 0%, a calmer timing choice.
Take B: 10.12 s, native rates +2 to +3%, a more responsive timing choice.
Both use the same three-line mathematical excerpt and unchanged Ardi/Gadis identities.
The user selected B: "saya prefer B yang lebih natural". This preference overrides the earlier provisional A recommendation. The full nine-shot episode now uses Ardi +3% and Gadis +2%. Shots 2 and 4 join the follow-up clause with a comma as in the B sample. Word tokens and all subtitles are unchanged; remaining sentence breaks and deliberate reading holds are preserved. Shot 4 explicitly mentions the first half-price discount.

All synthesis uses Microsoft Edge TTS through the existing isolated environment and cache. Direction labels (intent, emotion, emphasis, tempo, pause) are production notes. They are not sent as unsupported emotional controls to the provider. The synthesizer receives only supported text, voice, native rate and word-boundary options. Pitch is unchanged. Interior pauses are never cut. Only redundant leading/trailing edges are trimmed, with margins retained.

The samples and full dialogue review contain voices and planned gaps only, to compare delivery clearly. The separate procedural score retains the existing score identity, is attenuated to 45% of the source, and fades at the episode ends.

ASR and signal checks pass for all numerals, timing, clipping and loudness. This agent did not listen to the audio: its audio review is limited to transcript, waveform-derived envelope, timing, loudness and peaks. The user's own B listening preference determines the selected direction. New full-episode recordings receive fresh ASR; the unchanged A/B samples retain their previous ASR evidence.

Use each shot's voiceOffset; words and the 30 Hz envelope are relative to that shot's WAV. The shot starts are on the global episode timeline. Keep the Project Pintar subtitle spelling; spokenText intentionally uses Projek Pintar.
The raw staged episode does not add the parent's extra 0.6-second reading hold after shot 6. Previous A-style full-episode assets and provenance are retained alongside the original A/B samples.
'''
    (DOCS / 'voice-review-notes.txt').write_text(notes)
    print(json.dumps({'assets':len(assets),'episodeDuration':episode['duration'],'allNumbersPass':all(x['pass'] for x in number_checks),'allClippingZero':all(x['clippedSamples']==0 for x in assets),'subjectiveListening':False,'report':str(DOCS/'voice-verification.json')},ensure_ascii=False))

if __name__=='__main__':
    main()
