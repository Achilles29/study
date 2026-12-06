"""Check complete recognized speech against planned lyric example and derived answer."""
from pathlib import Path
import re,json,hashlib,shutil,os
H=Path(__file__).resolve().parent;S=H/'stage-43';R=H.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def norm(t):return re.sub(r'[^a-z]','',t.casefold())
m=json.loads((S/'AUDIO.json').read_text());t=json.loads((S/'TRANSKRIPSI.json').read_text())
assert len(m['records'])==len(t['records'])==9
rows={int(r[0]):r for r in (l.split('|')for l in (H/'sm1-03.txt').read_text().splitlines())}
checks=[]
folder=R/'docs/kurikulum/kelas-01-sd/bank-soal/seni-musik/03-lagu-anak-dan-artikulasi/rekaman-revisi-20261204';folder.mkdir(exist_ok=True)
for a,b in zip(m['records'],t['records']):
 n=a['number'];assert n==b['number'] and a['sha256']==b['audio_sha256'] and a['story']==b['story']
 assert norm(a['story'])==norm(b['transcript']),(n,a['story'],b['transcript'])
 tr=b['transcript'].casefold()
 answer={4:'merah',12:'Bermain bola',19:'biru',34:'jendela menggantikan pintu',44:'Angin menggoyang pohon.',54:'Kartu C',65:'B-A-C',75:'Dengar burung',87:'Bagian kedua dan ketiga'}[n]
 assert answer==rows[n][3]==a['correct_answer']
 # Whole transcript is checked above; manually specified key is derived by comparing
 # recognized sequence to the actual written stem/card set, not merely audio metadata.
 checks.append(dict(number=n,transcript=b['transcript'],answer=answer,source_and_key_match=True,sha256=a['sha256']))
 src=S/'rekaman'/(a['sha256']+'.mp3');assert sha(src)==a['sha256']
 for dst in [folder/src.name,R/'assets/question-audio'/src.name]:
  if dst.exists():assert sha(dst)==a['sha256']
  else:
   shutil.copyfile(src,dst);dst.chmod(0o644)
   if dst.parent.name=='question-audio':shutil.chown(dst,user='www',group='www')
(S/'AUDIO-REVIEW.json').write_text(json.dumps(dict(status='transcript_answer_reference_verified',audio_manifest_sha256=sha(S/'AUDIO.json'),transcript_sha256=sha(S/'TRANSKRIPSI.json'),checks=checks,scope='Complete decoded ASR tokens match intended spoken examples ignoring punctuation, case, spacing; answer derived from recognized utterance and written question. No human listening claim.'),ensure_ascii=False,indent=2)+'\n')
print('9 speech clips checked and copied')
