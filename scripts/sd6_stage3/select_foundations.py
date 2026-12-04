from pathlib import Path
from collections import Counter
import json,csv
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent;BACKUP=Path('/root/backups/sd6-stage3-20261123')
subjects=['seni-musik','seni-rupa','seni-tari']
assert not any((ROOT/'docs/kurikulum/kelas-06-sd/bank-soal'/s).exists()for s in subjects),'Packages already exist; foundations frozen.'
live={(int(q['id']),q['subject']):q for q in json.loads((BACKUP/'before-grade5.json').read_text())['questions']}
old6={int(q['id'])for q in json.loads((BACKUP/'before-grade6.json').read_text())['questions']};manifest={}
def add(s,n,src,take=30):
 p=next((ROOT/'docs/kurikulum/kelas-05-sd/bank-soal'/s).glob(f'{src:02}-*'));receipt=json.loads((p/'import-receipt.json').read_text());out=[]
 for number,ident in enumerate(receipt['question_ids'],1):
  q=live[int(ident),s]
  if q['question_difficulty']=='hard':continue
  level={'easy':'mudah','medium':'sedang'}[q['question_difficulty']]
  assert q['status']=='published'and int(ident)not in old6
  out.append({'existing':q,'difficulty':level,'source':{'kind':'shared_reviewed_foundation','folder':str(p.relative_to(ROOT)),'number':number,'question_id':int(ident),'fingerprint':q['fingerprint'],'content_version':int(q['content_version']),'source_subject':s,'target_subject':s,'target_grade':'sd_6','target_material':n}})
 out=[q for l in ['mudah','sedang']for q in [q for q in out if q['difficulty']==l][:take]]
 manifest.setdefault(s,{})[str(n)]=out
for n,src in [(1,2),(2,1),(3,3),(4,4),(5,5),(6,6),(7,7),(8,8)]:add('seni-musik',n,src)
for n,src in [(1,3),(2,2),(3,4),(4,5),(6,6),(8,7)]:add('seni-rupa',n,src)
add('seni-rupa',7,8,take=15)
for n,src in [(1,2),(2,1),(3,4),(4,5),(6,3),(7,7),(8,8)]:add('seni-tari',n,src)
ids=[int(q['existing']['id'])for v in manifest.values()for rows in v.values()for q in rows]
assert len(ids)==len(set(ids))==1290
(HERE/'FOUNDATIONS.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print({s:sum(len(v)for v in manifest[s].values())for s in subjects})
