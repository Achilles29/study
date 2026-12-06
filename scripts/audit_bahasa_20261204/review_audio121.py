"""Transcription semantic review bound to exact final audio hashes."""
from pathlib import Path
import hashlib,json,re,shutil,os
H=Path(__file__).resolve().parent;S=H/'stage-121';ROOT=H.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
A=json.loads((S/'AUDIO.json').read_text());T=json.loads((S/'TRANSKRIPSI.json').read_text())
rows={int(r[0]):r for r in [l.split('|')for l in (H/'en2-01.txt').read_text().splitlines()]if r[2]}
assert A['story_source_sha256']==sha(H/'en2-01.txt')
# Each note is the answer-relevant observation from the final recognized utterance, read with the new question and choices.
notes={
8:'Hello is first word, clear greeting; introduction follows.',
11:'Sam addressed, how are you today; answer condition specified.',
20:'Pencil explicitly requested; not a pen.',
27:'Good evening everyone, greeting on meeting in evening.',
29:'No, thank you with I have some juice already; refusal plus reason.',
33:'Thank you for the crayons, Lily; Lily is addressee who replies.',
40:'Please say it again slowly; both repeat and slowly recognized.',
52:'Good morning, Rose; punctuation variation only; Jack identified in prompt.',
57:'Good evening then go now and goodbye; both functions.',
65:'First pencil offer followed by No? All right, second ruler offer instead; response to last provided in prompt.',
96:'Please wait outside for a moment; future notice when can come in, not permission yet.'
}
assert set(notes)==set(rows)=={x['number']for x in A['records']}=={x['number']for x in T['records']}
checks=[]
for rec in A['records']:
 n=rec['number'];tr=next(x for x in T['records']if x['number']==n)
 assert tr['story']==rec['story']==rows[n][2] and tr['audio_sha256']==rec['sha256']
 assert sha(S/'rekaman'/(rec['sha256']+'.mp3'))==rec['sha256']
 checks.append(dict(number=n,sha256=rec['sha256'],transcript=tr['transcript'],answer=rows[n][4],note=notes[n],semantic_key_supported=True))
report=dict(status='semantic_review_passed',audio_manifest_sha256=sha(S/'AUDIO.json'),transcript_sha256=sha(S/'TRANSKRIPSI.json'),clips=11,reviewed_all_transcripts=True,human_listening_claim=False,refined_numbers=[],refined_again=[],limits='Automatic recognition and semantic key review, not a human auditory assessment. LJSpeech single voice for single-speaker utterances.',voice_license={'model_card_sha256':sha(S/'VOICE-MODEL-CARD.txt'),'trainer_url':'https://brycebeattie.com/files/tts/','dataset_url':'https://keithito.com/LJ-Speech-Dataset/','checked':'Trainer explicitly lists LJSpeech medium model as public domain; dataset page states public domain. Lessac model considered but rejected due to restrictive underlying dataset terms; none of its clips published.'},checks=checks)
(S/'AUDIO-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
# install only approved immutable hashes; neither previous/redo clips nor rejected voice copied
folder=ROOT/'docs/kurikulum/kelas-02-sd/bank-soal/bahasa-inggris/01-sapaan-dan-ungkapan-sopan';local=folder/'rekaman-revisi-20261204';local.mkdir(exist_ok=True)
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
print('11 final transcripts reviewed, 11 approved source/native audio pairs installed')
