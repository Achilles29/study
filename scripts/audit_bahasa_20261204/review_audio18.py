"""Transcription semantic review bound to exact final audio hashes."""
from pathlib import Path
import hashlib,json,re,shutil,os
H=Path(__file__).resolve().parent;S=H/'stage-18';ROOT=H.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
A=json.loads((S/'AUDIO.json').read_text());T=json.loads((S/'TRANSKRIPSI.json').read_text())
rows={int(r[0]):r for r in [l.split('|')for l in (H/'en1-02.txt').read_text().splitlines()]if r[2]}
assert A['story_source_sha256']==sha(H/'en1-02.txt')
# Each note is the answer-relevant observation from the final recognized utterance, read with the new question and choices.
notes={
13:'This is my pencil: pencil.',
16:'Blue pen: blue color.',
20:'This is my ruler. It is yellow: ruler. Final transcription correct after roller error.',
24:'Open your book: book is object of action.',
28:'What color is your bag asks color of bag, not owner. US spelling same meaning.',
32:'Red pencil and green book: book green.',
38:'Black pen explicitly requested, blue pen excluded.',
44:'Red book on the desk: desk location.',
50:'Eraser pink and yellow crayon, both taken. Final transcript after rewording.',
56:'Not bag, is book: correction.',
61:'Red book and blue ruler requested; green pencil stays on desk.',
65:'Green book corrected to blue; bag green.',
69:'Pencil, eraser, ruler in that order.',
73:'Yellow pencil in bag, green ruler on desk.',
77:'Tom black bag; Anna is speaker and has blue bag.',
81:'Red pen cancelled then red pencil and blue book requested.',
85:'Lucy orange bag, purple bag for Emma.',
89:'Chair and desk brown, door green.',
93:'Yellow ruler for Ben, black pen and red book remain given the handover in prompt.',
97:'Green bag, blue pen put in it, red book left here.',
}
assert set(notes)==set(rows)=={x['number']for x in A['records']}=={x['number']for x in T['records']}
checks=[]
for rec in A['records']:
 n=rec['number'];tr=next(x for x in T['records']if x['number']==n)
 assert tr['story']==rec['story']==rows[n][2] and tr['audio_sha256']==rec['sha256']
 assert sha(S/'rekaman'/(rec['sha256']+'.mp3'))==rec['sha256']
 checks.append(dict(number=n,sha256=rec['sha256'],transcript=tr['transcript'],answer=rows[n][4],note=notes[n],semantic_key_supported=True))
report=dict(status='semantic_review_passed',audio_manifest_sha256=sha(S/'AUDIO.json'),transcript_sha256=sha(S/'TRANSKRIPSI.json'),clips=20,reviewed_all_transcripts=True,human_listening_claim=False,refined_numbers=A['refined_numbers'],refined_again=[],limits='Automatic recognition and semantic key review, not a human auditory assessment. LJSpeech single voice for single-speaker utterances.',voice_license={'model_card_sha256':sha(S/'VOICE-MODEL-CARD.txt'),'trainer_url':'https://brycebeattie.com/files/tts/','dataset_url':'https://keithito.com/LJ-Speech-Dataset/','checked':'Trainer explicitly lists LJSpeech medium model as public domain; dataset page states public domain. Same LJSpeech medium model as stage17; no Lessac clips used.'},checks=checks)
(S/'AUDIO-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
# install only approved immutable hashes; neither previous/redo clips nor rejected voice copied
folder=ROOT/'docs/kurikulum/kelas-01-sd/bank-soal/bahasa-inggris/02-benda-dan-warna-di-kelas';local=folder/'rekaman-revisi-20261204';local.mkdir(exist_ok=True)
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
print('20 final transcripts reviewed, 20 approved source/native audio pairs installed')
