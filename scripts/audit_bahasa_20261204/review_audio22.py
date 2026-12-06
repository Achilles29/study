"""Transcription semantic review bound to exact final audio hashes."""
from pathlib import Path
import hashlib,json,re,shutil,os
H=Path(__file__).resolve().parent;S=H/'stage-22';ROOT=H.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
A=json.loads((S/'AUDIO.json').read_text());T=json.loads((S/'TRANSKRIPSI.json').read_text())
rows={int(r[0]):r for r in [l.split('|')for l in (H/'en1-06.txt').read_text().splitlines()]if r[2]}
assert A['story_source_sha256']==sha(H/'en1-06.txt')
# Each note is the answer-relevant observation from the final recognized utterance, read with the new question and choices.
notes={
1:'Find butterfly: visual card B.',
4:'Look for rabbit: visual card A.',
7:'Fish then butterfly: visible B then C.',
10:'Point to fish: visible A.',
13:'Can see a cat: cat.',
16:'Ball in basket: ball.',
20:'Rabbit white.',
24:'Two ducks.',
28:'Bird in tree.',
32:'Dog and ball; ball red, final transcription corrected from bull.',
38:'Not cow, is goat: correction.',
44:'Look at butterfly, not bird.',
50:'Ball next to tree.',
56:'Toy cat and real dog.',
61:'Cat under bench, red ball on bench; final cat recognized after cap error.',
65:'White cat corrected to black; dog white.',
69:'Red kite taken; blue ball under tree left.',
73:'Duck near pond, dog near bench, animal near bench requested.',
77:'Speaker Anna brown rabbit, addressed person white rabbit.',
81:'Draw cat; dog cancelled; rabbit instead; flower next to cat. Prompt says listen all before drawing.',
85:'Three toy dogs, two toy cats, one real cat; five toys.',
89:'Cow picture corrected to goat; green leaf card.',
93:'Flower yellow; butterfly yellow and pink; animal requested.',
97:'Tree with bird in tree and ball beneath tree.',
}
assert set(notes)==set(rows)=={x['number']for x in A['records']}=={x['number']for x in T['records']}
checks=[]
for rec in A['records']:
 n=rec['number'];tr=next(x for x in T['records']if x['number']==n)
 assert tr['story']==rec['story']==rows[n][2] and tr['audio_sha256']==rec['sha256']
 assert sha(S/'rekaman'/(rec['sha256']+'.mp3'))==rec['sha256']
 checks.append(dict(number=n,sha256=rec['sha256'],transcript=tr['transcript'],answer=rows[n][4],note=notes[n],semantic_key_supported=True))
report=dict(status='semantic_review_passed',audio_manifest_sha256=sha(S/'AUDIO.json'),transcript_sha256=sha(S/'TRANSKRIPSI.json'),clips=24,reviewed_all_transcripts=True,human_listening_claim=False,refined_numbers=A['refined_numbers'],refined_again=[],limits='Automatic recognition and semantic key review, not a human auditory assessment. LJSpeech single voice for single-speaker utterances.',voice_license={'model_card_sha256':sha(S/'VOICE-MODEL-CARD.txt'),'trainer_url':'https://brycebeattie.com/files/tts/','dataset_url':'https://keithito.com/LJ-Speech-Dataset/','checked':'Trainer explicitly lists LJSpeech medium model as public domain; dataset page states public domain. Same LJSpeech medium model as stage17; no Lessac clips used.'},checks=checks)
(S/'AUDIO-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
# install only approved immutable hashes; neither previous/redo clips nor rejected voice copied
folder=ROOT/'docs/kurikulum/kelas-01-sd/bank-soal/bahasa-inggris/06-hewan-dan-benda-sekitar';local=folder/'rekaman-revisi-20261204';local.mkdir(exist_ok=True)
native=ROOT/'assets/question-audio'
for rec in A['records']:
 h=rec['sha256'];source=S/'rekaman'/(h+'.mp3')
 for dest in [local/(h+'.mp3'),native/(h+'.mp3')]:
  if dest.exists():assert sha(dest)==h
  else:
   shutil.copyfile(source,dest);dest.chmod(0o644)
   if dest.parent==native:
    ref=native/next(p.name for p in native.glob('*.mp3')if p!=dest)
    stat=ref.stat();os.chown(dest,stat.st_uid,stat.st_gid)
  assert sha(dest)==h
print('24 final transcripts reviewed, 24 approved source/native audio pairs installed')
