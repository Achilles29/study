"""Transcription semantic review bound to exact final audio hashes."""
from pathlib import Path
import hashlib,json,re,shutil,os
H=Path(__file__).resolve().parent;S=H/'stage-21';ROOT=H.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
A=json.loads((S/'AUDIO.json').read_text());T=json.loads((S/'TRANSKRIPSI.json').read_text())
rows={int(r[0]):r for r in [l.split('|')for l in (H/'en1-05.txt').read_text().splitlines()]if r[2]}
assert A['story_source_sha256']==sha(H/'en1-05.txt')
# Each note is the answer-relevant observation from the final recognized utterance, read with the new question and choices.
notes={
1:'The ball is next to the table. Visual card C.',
4:'The ball is above the table. Visual card A; no contact implied.',
7:'Book under table; no box. Visual card C.',
10:'Bag in box. Visual card A.',
13:'Stand up: stand.',
16:'Sit down: sit.',
20:'Point to door: door is target.',
24:'Clap hands twice: two claps.',
28:'Take pencil: pencil.',
32:'Pen on desk not in bag: destination desk.',
36:'Open book, then look at picture: second action look.',
38:'Look at me, keep book closed. Final recording removed ambiguous yet/kit.',
40:'Touch window, not door.',
44:'Raise hand first, then answer.',
48:'Put hands down: lower hands.',
50:'Close book and open bag.',
56:'Green ball behind box; red ball in box.',
60:'Stand, turn around, then sit: final sits.',
61:'Book in bag superseded by on desk instead; bag stays.',
65:'Red pencil into bag, blue left on desk.',
69:'Draw star, write name under star, close book. Final name recognized clearly.',
73:'Ball under table; pencil on table; take ball only.',
77:'Stand only when word start heard; start clearly uttered at end after re-recording.',
81:'Blue book on chair superseded by desk; then sit. Final correction clear.',
85:'Red crayon in box, blue next to box, yellow stays on table.',
89:'Clap twice, stop, then once more.',
93:'Take ruler out; keep pencil in box; close box.',
97:'Sit, open book, read, close book and stand; book closed and child standing.',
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
folder=ROOT/'docs/kurikulum/kelas-01-sd/bank-soal/bahasa-inggris/05-instruksi-dan-posisi';local=folder/'rekaman-revisi-20261204';local.mkdir(exist_ok=True)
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
