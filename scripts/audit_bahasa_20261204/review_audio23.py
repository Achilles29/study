"""Transcription semantic review bound to exact final audio hashes."""
from pathlib import Path
import hashlib,json,re,shutil,os
H=Path(__file__).resolve().parent;S=H/'stage-23';ROOT=H.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
A=json.loads((S/'AUDIO.json').read_text());T=json.loads((S/'TRANSKRIPSI.json').read_text())
rows={int(r[0]):r for r in [l.split('|')for l in (H/'en1-07.txt').read_text().splitlines()]if r[2]}
assert A['story_source_sha256']==sha(H/'en1-07.txt')
# Each note is the answer-relevant observation from the final recognized utterance, read with the new question and choices.
notes={
1:'Plant seed, then give water; card B shows water caption.',
4:'Ball out, play, put in bag; last card C.',
7:'Toy found, played with, then on shelf.',
10:'Shoes put on before going outside; card A.',
13:'Little cat black.',
16:'Lucy and her sister in yard.',
19:'Tap desk repeated twice before clap.',
22:'Flower given to Mum (recognizer spells mom).',
25:'Red leaf here twice, green leaf there once.',
28:'Kite initially grass, picked up, placed in box.',
32:'Nose, ears, nose again.',
38:'Red ball rolls under bench; Lucy picks it up.',
44:'Mum reads to Anna; Anna looks at pictures.',
50:'Cat moves down from on chair to under chair.',
56:'Game chant red stop, green go, red stop.',
60:'Red pen bag, blue pen desk, bag closed; tense recognition does not affect answer.',
61:'Blue kite for brother Ben, given to Ben.',
64:'Toy cat by door, real cat sleeping on chair.',
67:'Clap tap clap tap, then two claps.',
70:'Red book given to sister; Ben keeps blue book.',
73:'Yellow flower drawn; picture put on wall.',
76:'Wave, clap, keep still, wave again.',
79:'Toy car from shelf to desk, then back on shelf.',
82:'Brother draws tree, speaker flower, both pictures shown to Grandma.',
85:'Small bird on fence, blue wings, flies away; no age mentioned.',
88:'Lily red bag hers, Anna blue bag, Lily takes own bag.',
94:'Red star corrected to yellow star, green leaf next to star.',
97:'Tom wants morning but agrees to this afternoon.',
}
assert set(notes)==set(rows)=={x['number']for x in A['records']}=={x['number']for x in T['records']}
checks=[]
for rec in A['records']:
 n=rec['number'];tr=next(x for x in T['records']if x['number']==n)
 assert tr['story']==rec['story']==rows[n][2] and tr['audio_sha256']==rec['sha256']
 assert sha(S/'rekaman'/(rec['sha256']+'.mp3'))==rec['sha256']
 checks.append(dict(number=n,sha256=rec['sha256'],transcript=tr['transcript'],answer=rows[n][4],note=notes[n],semantic_key_supported=True))
report=dict(status='semantic_review_passed',audio_manifest_sha256=sha(S/'AUDIO.json'),transcript_sha256=sha(S/'TRANSKRIPSI.json'),clips=28,reviewed_all_transcripts=True,human_listening_claim=False,refined_numbers=A['refined_numbers'],refined_again=[],limits='Automatic recognition and semantic key review, not a human auditory assessment. LJSpeech single voice for single-speaker utterances.',voice_license={'model_card_sha256':sha(S/'VOICE-MODEL-CARD.txt'),'trainer_url':'https://brycebeattie.com/files/tts/','dataset_url':'https://keithito.com/LJ-Speech-Dataset/','checked':'Trainer explicitly lists LJSpeech medium model as public domain; dataset page states public domain. Same LJSpeech medium model as stage17; no Lessac clips used.'},checks=checks)
(S/'AUDIO-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
# install only approved immutable hashes; neither previous/redo clips nor rejected voice copied
folder=ROOT/'docs/kurikulum/kelas-01-sd/bank-soal/bahasa-inggris/07-lagu-dan-cerita-bergambar';local=folder/'rekaman-revisi-20261204';local.mkdir(exist_ok=True)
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
print('28 final transcripts reviewed, 28 approved source/native audio pairs installed')
