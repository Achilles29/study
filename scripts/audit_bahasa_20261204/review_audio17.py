"""Transcription semantic review bound to exact final audio hashes."""
from pathlib import Path
import hashlib,json,re,shutil,os
H=Path(__file__).resolve().parent;S=H/'stage-17';ROOT=H.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
A=json.loads((S/'AUDIO.json').read_text());T=json.loads((S/'TRANSKRIPSI.json').read_text())
rows={int(r[0]):r for r in [l.split('|')for l in (H/'en1-01.txt').read_text().splitlines()]if r[2]}
assert A['story_source_sha256']==sha(H/'en1-01.txt')
# Each note is the answer-relevant observation from the final recognized utterance, read with the new question and choices.
notes={
2:'Everyone in the room: all listeners.',
5:'What is your name: requests name.',
9:'Good afternoon: time after midday.',
12:'See you tomorrow: tomorrow.',
16:"I'm Sam: speaker Sam.",
20:'Today I feel happy: happy, not unhappy as initial transcription.',
24:'Good evening: evening greeting.',
28:"I'm fine, thank you: answers how are you.",
32:'Hello followed by my name is Rose: greeting and self-introduction.',
36:'A little tired today: slightly tired.',
40:'Miss Lee addressed; how are you asks her condition.',
44:'Bye for now; this afternoon is the return plan.',
48:'Nice to meet you, Tom: pleasure at meeting Tom.',
52:'This is my friend Emma: Emma is a friend, not speaker.',
56:"I'm Lucy; what's your name asks listener's name.",
60:'Ben addressed; I feel sad; how are you requests his condition.',
61:'Tom addressed; my name is Jack identifies speaker; good morning greeting.',
63:'Anna addressed; Ben introduced as friend; see you later is farewell.',
65:'Anna addressed and asked how she is; question gives happy condition.',
67:'Good evening greeting then going to bed and good night. ASR spells Mum as Mom (same relation, not key).',
69:'Tom, not Tim, explicit correction.',
71:'After school today, not tomorrow.',
73:'Name question first, condition question second; prompt specifies Ben is tired.',
75:'Lily introduces herself and Emma as friend. ASR Ms./Miss title difference is not key.',
77:'Tomorrow superseded by this afternoon after sorry I mean.',
79:'Lucy asked are you happy; prompt specifies she is happy.',
81:'My name is Alice; Rose addressed, so Rose replies to Alice.',
83:'Ben is speaker, Jack friend, explicitly not John.',
85:'No school tomorrow; see you on Monday.',
87:'Mary addressed; Jane introduces Emma. Prompt has Emma addressing Mary too.',
89:'Anna addressed; Kate introduces self and sister Lucy.',
91:'Sam addressed; speaker explicitly Ben, not Tom.',
}
assert set(notes)==set(rows)=={x['number']for x in A['records']}=={x['number']for x in T['records']}
checks=[]
for rec in A['records']:
 n=rec['number'];tr=next(x for x in T['records']if x['number']==n)
 assert tr['story']==rec['story']==rows[n][2] and tr['audio_sha256']==rec['sha256']
 assert sha(S/'rekaman'/(rec['sha256']+'.mp3'))==rec['sha256']
 checks.append(dict(number=n,sha256=rec['sha256'],transcript=tr['transcript'],answer=rows[n][4],note=notes[n],semantic_key_supported=True))
report=dict(status='semantic_review_passed',audio_manifest_sha256=sha(S/'AUDIO.json'),transcript_sha256=sha(S/'TRANSKRIPSI.json'),clips=32,reviewed_all_transcripts=True,human_listening_claim=False,refined_numbers=A['refined_numbers'],refined_again=[87],limits='Automatic recognition and semantic key review, not a human auditory assessment. LJSpeech single voice for single-speaker utterances.',voice_license={'model_card_sha256':sha(S/'VOICE-MODEL-CARD.txt'),'trainer_url':'https://brycebeattie.com/files/tts/','dataset_url':'https://keithito.com/LJ-Speech-Dataset/','checked':'Trainer explicitly lists LJSpeech medium model as public domain; dataset page states public domain. Lessac model considered but rejected due to restrictive underlying dataset terms; none of its clips published.'},checks=checks)
(S/'AUDIO-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
# install only approved immutable hashes; neither previous/redo clips nor rejected voice copied
folder=ROOT/'docs/kurikulum/kelas-01-sd/bank-soal/bahasa-inggris/01-sapaan-dan-perkenalan';local=folder/'rekaman-revisi-20261204';local.mkdir(exist_ok=True)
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
print('32 final transcripts reviewed, 32 approved source/native audio pairs installed')
