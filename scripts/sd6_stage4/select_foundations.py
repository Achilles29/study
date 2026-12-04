from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent;BACKUP=Path('/root/backups/sd6-stage4-20261124')
s='koding-dan-kecerdasan-artifisial'
assert not(ROOT/'docs/kurikulum/kelas-06-sd/bank-soal'/s).exists(),'Target packages already exist; foundations frozen.'
live={(int(q['id']),q['subject']):q for q in json.loads((BACKUP/'before-grade5.json').read_text())['questions']}
old6={int(q['id'])for q in json.loads((BACKUP/'before-grade6.json').read_text())['questions']};manifest={}
def add(s,n,src,take=30):
 p=next((ROOT/'docs/kurikulum/kelas-05-sd/bank-soal'/s).glob(f'{src:02}-*'));receipt=json.loads((p/'import-receipt.json').read_text());out=[]
 for number,ident in enumerate(receipt['question_ids'],1):
  q=live[int(ident),'koding-ka']
  if q['question_difficulty']=='hard':continue
  level={'easy':'mudah','medium':'sedang'}[q['question_difficulty']]
  assert q['status']=='published'and int(ident)not in old6
  out.append({'existing':q,'difficulty':level,'source':{'kind':'shared_reviewed_foundation','folder':str(p.relative_to(ROOT)),'number':number,'question_id':int(ident),'fingerprint':q['fingerprint'],'content_version':int(q['content_version']),'source_subject':s,'target_subject':s,'target_grade':'sd_6','target_material':n}})
 out=[q for l in ['mudah','sedang']for q in [q for q in out if q['difficulty']==l][:take]]
 manifest.setdefault(s,{}).setdefault(str(n),[]).extend(out)
for n,src in [(1,1),(2,2),(4,5),(5,6),(7,7),(8,8)]:add(s,n,src)
add(s,3,3,take=15);add(s,3,4,take=15)
ids=[int(q['existing']['id'])for rows in manifest[s].values()for q in rows];assert len(ids)==len(set(ids))==420
(HERE/'FOUNDATIONS.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print('Selected420 unique published foundation IDs; no overlap with prior class6.')
