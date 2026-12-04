from pathlib import Path
from collections import Counter
import json,csv
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent;BACKUP=Path('/root/backups/sd6-stage2-20261123')
subjects=['bahasa-inggris','pendidikan-pancasila','pjok'];masters={'bahasa-inggris':'bahasa-inggris','pendidikan-pancasila':'ppkn','pjok':'penjaskes'}
assert not any((ROOT/'docs/kurikulum/kelas-06-sd/bank-soal'/s).exists()for s in subjects),'Do not replace reviewed packages.'
live={(int(q['id']),q['subject']):q for q in json.loads((BACKUP/'before-grade5.json').read_text())['questions']};old6={int(q['id'])for q in json.loads((BACKUP/'before-grade6.json').read_text())['questions']}
manifest={};origins=[]
def add(target,n,srcn,cases=None,take=None):
 srcbase=ROOT/'docs/kurikulum/kelas-05-sd/bank-soal'/target;p=next(srcbase.glob(f'{srcn:02}-*'));receipt=json.loads((p/'import-receipt.json').read_text());auth=json.loads((p/'AUTHORING.json').read_text());by_prompt={q.get('prompt',q.get('existing',{}).get('prompt','')):q.get('source',{})for q in auth};out=[]
 for number,ident in enumerate(receipt['question_ids'],1):
  q=live[int(ident),masters[target]]
  if q['question_difficulty']=='hard':continue
  if cases and by_prompt[q['prompt']].get('case')not in cases:continue
  level={'easy':'mudah','medium':'sedang'}[q['question_difficulty']]
  assert q['status']=='published'and int(ident)not in old6
  out.append({'existing':q,'difficulty':level,'source':{'kind':'shared_reviewed_foundation','folder':str(p.relative_to(ROOT)),'number':number,'question_id':int(ident),'fingerprint':q['fingerprint'],'content_version':int(q['content_version']),'source_subject':target,'target_subject':target,'target_grade':'sd_6','target_material':n}})
 if take:out=[q for level in['mudah','sedang']for q in[q for q in out if q['difficulty']==level][:take]]
 manifest.setdefault(target,{}).setdefault(str(n),[]).extend(out)
add('bahasa-inggris',1,8,cases=[2,3,4,5,8]);add('bahasa-inggris',2,2,cases=[2,4,6,8,9])
for n in [3,4,5,6,7]:add('bahasa-inggris',n,n)
add('bahasa-inggris',8,8,cases=[1,6,7,9,10])
for n in range(1,9):add('pendidikan-pancasila',n,n,take=15 if n==2 else None)
for target,src in [(1,2),(2,1),(3,3),(4,4)]:add('pjok',target,src)
add('pjok',5,5,take=15);add('pjok',5,6,take=15);add('pjok',6,7)
allids=[]
for s in subjects:
 for n in range(1,9):
  qs=manifest.get(s,{}).get(str(n),[]);allids+=[int(q['existing']['id'])for q in qs];print(s,n,len(qs),dict(Counter(q['difficulty']for q in qs)))
assert len(allids)==len(set(allids))==1200
(HERE/'FOUNDATIONS.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
