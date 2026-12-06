"""Transcription semantic review bound to exact final audio hashes."""
from pathlib import Path
import hashlib,json,re,shutil,os
H=Path(__file__).resolve().parent;S=H/'stage-24';ROOT=H.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
A=json.loads((S/'AUDIO.json').read_text());T=json.loads((S/'TRANSKRIPSI.json').read_text())
rows={int(r[0]):r for r in [l.split('|')for l in (H/'en1-08.txt').read_text().splitlines()]if r[2]}
assert A['story_source_sha256']==sha(H/'en1-08.txt')
# Each note is the answer-relevant observation from the final recognized utterance, read with the new question and choices.
notes={
1:'My name Tom.',
4:'Likes apples and bananas.',
7:'Can ride bike.',
10:'A little tired today.',
13:'Max introduces himself, asks your name.',
16:'Favourite colour yellow.',
19:'Seven years old.',
22:'Rabbit is called Snow.',
25:'Favourite food rice.',
28:'Say that again; repetition requested.',
32:'Speaker Anna; sister Lucy.',
36:'Pet at home asked; answer supplied hypothetical rabbit.',
42:'White dog named Max; name and species corrected after initial doll and Spart recognition.',
48:'Likes mangoes; oranges are favourite fruit.',
54:'Thirsty; requests water.',
61:'Ben likes dogs, Tom likes cats, both like birds.',
65:'Lily six initially, birthday today, seven now.',
69:'Can draw cat; cannot draw horse yet.',
73:'Speaker has yellow pencil, Ben red; Ben gives his pencil to use temporarily.',
77:'Lucy eight; speaker Anna seven; same class.',
81:'Brother happy with new book; speaker sad cannot find pencil.',
85:'Initial guess nine corrected by friend to eight; speaker eight too.',
88:'Tom name and age seven known; asks can ride bike.',
92:'Hungry, does not want cake, wants apple; re-recorded after banana unclear.',
96:'Speaker can sing; sister can dance; speaker likes and learning dance, ability not stated.',
97:'Tom red kite, Ben blue ball; both like playing outside.',
}
assert set(notes)==set(rows)=={x['number']for x in A['records']}=={x['number']for x in T['records']}
checks=[]
for rec in A['records']:
 n=rec['number'];tr=next(x for x in T['records']if x['number']==n)
 assert tr['story']==rec['story']==rows[n][2] and tr['audio_sha256']==rec['sha256']
 assert sha(S/'rekaman'/(rec['sha256']+'.mp3'))==rec['sha256']
 checks.append(dict(number=n,sha256=rec['sha256'],transcript=tr['transcript'],answer=rows[n][4],note=notes[n],semantic_key_supported=True))
report=dict(status='semantic_review_passed',audio_manifest_sha256=sha(S/'AUDIO.json'),transcript_sha256=sha(S/'TRANSKRIPSI.json'),clips=26,reviewed_all_transcripts=True,human_listening_claim=False,refined_numbers=A['refined_numbers'],refined_again=[42],limits='Automatic recognition and semantic key review, not a human auditory assessment. LJSpeech single voice for single-speaker utterances.',voice_license={'model_card_sha256':sha(S/'VOICE-MODEL-CARD.txt'),'trainer_url':'https://brycebeattie.com/files/tts/','dataset_url':'https://keithito.com/LJ-Speech-Dataset/','checked':'Trainer explicitly lists LJSpeech medium model as public domain; dataset page states public domain. Same LJSpeech medium model as stage17; no Lessac clips used.'},checks=checks)
(S/'AUDIO-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
# install only approved immutable hashes; neither previous/redo clips nor rejected voice copied
folder=ROOT/'docs/kurikulum/kelas-01-sd/bank-soal/bahasa-inggris/08-dialog-tentang-diri';local=folder/'rekaman-revisi-20261204';local.mkdir(exist_ok=True)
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
print('26 final transcripts reviewed, 26 approved source/native audio pairs installed')
