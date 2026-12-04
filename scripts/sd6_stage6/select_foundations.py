"""Select relevant reviewed logic prerequisites; exclude all existing grade6 IDs."""
from pathlib import Path
from collections import Counter
import json
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent;BACKUP=Path('/root/backups/sd6-stage6-20261125');S='logika-dan-berpikir-kritis'
BASE=ROOT/'docs/kurikulum/pengayaan-sd/kelas-06-sd/bank-soal';assert not(BASE/S).exists(),'Foundations frozen once packages exist.'
live={(int(q['id']),q['subject']):q for q in json.loads((BACKUP/'before-grade5.json').read_text())['questions']};old={int(q['id'])for q in json.loads((BACKUP/'before-grade6.json').read_text())['questions']};manifest={S:{}}
def add(target,source,numbers):
 p=next((ROOT/'docs/kurikulum/pengayaan-sd/kelas-05-sd/bank-soal'/S).glob(f'{source:02}-*'));r=json.loads((p/'import-receipt.json').read_text());out=manifest[S].setdefault(str(target),[])
 for num in numbers:
  ident=int(r['question_ids'][num-1]);q=live[ident,S];assert q['status']=='published'and q['question_difficulty']!='hard'and ident not in old
  level={'easy':'mudah','medium':'sedang'}[q['question_difficulty']]
  out.append({'existing':q,'difficulty':level,'source':{'kind':'shared_reviewed_foundation','folder':str(p.relative_to(ROOT)),'number':num,'question_id':ident,'fingerprint':q['fingerprint'],'content_version':int(q['content_version']),'source_subject':S,'target_subject':S,'target_grade':'sd_6','target_material':target}})
for target,source in [(1,2),(2,8),(5,5),(6,7),(7,1)]:add(target,source,range(1,61))
add(3,3,[*range(1,16),*range(31,46)])
add(4,4,[2,3,4,8,9,10,12,17,18,20,26,27,28,29,30,32,33,35,36,38,41,44,48,49,51,52,54,55,57,60])
add(4,6,[*range(1,16),*range(31,46)])
ids=[int(q['existing']['id'])for rows in manifest[S].values()for q in rows];assert len(ids)==len(set(ids))==390
for n,rows in manifest[S].items():print(n,len(rows),dict(Counter(q['difficulty']for q in rows)))
(HERE/'FOUNDATIONS.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
