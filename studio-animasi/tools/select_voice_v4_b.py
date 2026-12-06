"""Apply the user's selected B delivery to the staged episode, never production."""
import asyncio
import hashlib
import json
import re
from datetime import datetime, timezone
from generate_voice_v4 import ASSETS, CACHE, DOCS, ROOT, execute, mix, voice

SELECTED_RATE = {'bima':'+3%', 'nara':'+2%', 'pijar':'+2%'}
SPOKEN_PUNCTUATION = {
    'shot-2':'Sebentar, Bim, dua puluh persennya dari harga yang mana?',
    'shot-4':'Diskon separuh, tinggal lima puluh ribu, terus?',
}

def words(text):
    return re.findall(r'\w+', text.casefold())

async def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    ASSETS.mkdir(parents=True, exist_ok=True)
    original_path = DOCS / 'diskon-staged-before-b-selection.json'
    if not original_path.exists():
        original_path.write_bytes((DOCS / 'diskon-staged.json').read_bytes())
        for name in ['voice-manifest.json','voice-verification.json','voice-asset-manifest.json','voice-asr-episode.json','voice-review-notes.txt']:
            path = DOCS / name
            if path.exists():
                archived = path.with_name(path.stem + '-before-b-selection' + path.suffix)
                archived.write_bytes(path.read_bytes())
    original = json.loads(original_path.read_text())
    output = {k:v for k,v in original.items() if k!='shots'}
    output['shots'] = []
    output['voice'] = 'Pilihan B dari pengguna; Ardi +3%, Gadis +2%; frasa responsif, jeda berpikir dan membaca tetap utuh; tanpa perubahan pitch atau pemotongan jeda di dalam ujaran.'
    output['voiceSelection'] = {
        'take':'B', 'source':'explicit user preference', 'userQuote':'saya prefer B yang lebih natural',
        'nativeRates':SELECTED_RATE, 'previousProvisionalRecommendationOverridden':True,
        'provider':'Microsoft Edge consumer TTS',
        'spokenPunctuationChanges':['shot-2 joins the address and question with commas','shot-4 joins the follow-up question with a comma'],
        'subtitleChanges':False, 'wordTokensChanged':False, 'pitchChanged':False, 'interiorSilenceCuts':0,
        'readingHoldNote':'Raw staging preserves its original holds. The parent enrichment step owns the additional 0.6 second hold after shot-6.',
        'sourceStagingSha256':hashlib.sha256(original_path.read_bytes()).hexdigest(),
    }
    selection = dict(output['voiceSelection'], generatedAtUTC=datetime.now(timezone.utc).isoformat(), originalStagedFile=str(original_path), assets=[])
    existing_assets = {x.name for x in ASSETS.glob('conversation-v4-*.wav')}
    manifest = []
    cursor = 0
    derived = {'audio','voiceId','voiceDuration','voiceOffset','duration','start','words','envelope','envelopeRate'}
    for previous in original['shots']:
        draft = {k:v for k,v in previous.items() if k not in derived}
        draft['rate'] = SELECTED_RATE[draft['speaker']]
        draft['spokenText'] = SPOKEN_PUNCTUATION.get(draft['id'], draft['spokenText'])
        assert words(draft['spokenText']) == words(previous['spokenText'])
        assert draft['subtitle'] == previous['subtitle']
        line, record = await voice(draft, 'selected-B-' + draft['id'])
        line['start'] = round(cursor, 3)
        cursor += line['duration']
        output['shots'].append(line)
        record['selectedTake'] = 'B'
        record['reusedCachedAudio'] = record['file'] in existing_assets
        manifest.append(record)
        selection['assets'].append({'shot':line['id'], 'audio':line['audio'], 'rate':line['rate'], 'voiceDuration':line['voiceDuration'], 'duration':line['duration'], 'reusedCachedAudio':record['reusedCachedAudio']})
    output['duration'] = round(cursor, 3)
    output['music'] = 'assets/audio/rumah-pintar-score-conversation-v4-take-b.wav'
    output['reviewAudio'] = 'assets/audio/dialogue-v4-full-review-take-b.wav'
    execute(['ffmpeg','-loglevel','error','-y','-stream_loop','-1','-i',str(ASSETS/'rumah-pintar-score.wav'),'-t',str(output['duration']),'-af',f'volume=0.45,afade=t=in:d=1,afade=t=out:st={max(0,output["duration"]-2)}:d=2','-ar','48000','-ac','2',str(ROOT/output['music'])])
    mix(output['shots'], ROOT/output['reviewAudio'])
    for name, value in [('diskon-staged.json',output),('voice-manifest.json',manifest),('voice-b-selection.json',selection)]:
        (DOCS/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'staged':str(DOCS/'diskon-staged.json'),'selectedTake':'B','duration':output['duration'],'shots4to6':[{k:s[k] for k in ['id','start','voiceOffset','voiceDuration','duration']} for s in output['shots'][3:6]],'cachedLinesReused':sum(x['reusedCachedAudio'] for x in manifest)},ensure_ascii=False),flush=True)

if __name__=='__main__':
    asyncio.run(main())
