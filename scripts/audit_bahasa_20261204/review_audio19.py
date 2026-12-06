"""Transcription semantic review bound to exact final audio hashes."""
from pathlib import Path
import hashlib,json,re,shutil,os
H=Path(__file__).resolve().parent;S=H/'stage-19';ROOT=H.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
A=json.loads((S/'AUDIO.json').read_text());T=json.loads((S/'TRANSKRIPSI.json').read_text())
rows={int(r[0]):r for r in [l.split('|')for l in (H/'en1-03.txt').read_text().splitlines()]if r[2]}
assert A['story_source_sha256']==sha(H/'en1-03.txt')
# Each note is the answer-relevant observation from the final recognized utterance, read with the new question and choices.
notes={
13:'Seven years old: age seven.',
16:'How old are you: asks age.',
20:'Three pencils: three.',
24:'Name Emma followed by I am six. Numeral in ASR has same meaning.',
28:'Four cups requested.',
32:'Six years old, four books: age and count distinct.',
38:'Two red pencils requested, three excluded.',
44:'Ben eight, his sister five; age question identifies sister.',
50:'Five crayons on the desk.',
56:'Nine stickers corrected to eight.',
61:'Lucy eight; brother Tom six and he has nine stickers. Initial self-introduction re-recorded; final recognition correct.',
65:'Jack six pencils corrected to seven; age eight unchanged.',
69:'Room four and two books. ASR uses numeral 4, correct.',
73:'Five red and three blue balls; blue requested.',
77:'Need three, two present, one more requested.',
81:'Four books, two pens initially; leave pens and take books only.',
85:'Room six has four chairs; room four has six chairs. Numerals recognized.',
89:'Five red corrected to four red and one blue, final clear after sorry re-recording.',
93:'Little sister age five, her crayons seven; speaker nine.',
97:'Two, five, eight in order. ASR outputs digits with correct values.',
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
folder=ROOT/'docs/kurikulum/kelas-01-sd/bank-soal/bahasa-inggris/03-angka-dan-usia';local=folder/'rekaman-revisi-20261204';local.mkdir(exist_ok=True)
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
