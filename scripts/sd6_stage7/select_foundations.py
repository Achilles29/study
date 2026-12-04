"""Retain relevant published prerequisite identities; exclude already used grade6 IDs."""
from pathlib import Path
from collections import Counter
import json
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent;BACKUP=Path('/root/backups/sd6-stage7-20261126');S='pengayaan-sains-olimpiade-ipa'
assert not(ROOT/'docs/kurikulum/pengayaan-sd/kelas-06-sd/bank-soal'/S).exists(),'Published/draft package foundations frozen.'
live={(int(q['id']),q['subject']):q for q in json.loads((BACKUP/'before-grade5.json').read_text())['questions']};old={int(q['id'])for q in json.loads((BACKUP/'before-grade6.json').read_text())['questions']};manifest={S:{}}
for n in [1,2,3,5,7]:
 p=next((ROOT/'docs/kurikulum/pengayaan-sd/kelas-05-sd/bank-soal'/S).glob(f'{n:02}-*'));receipt=json.loads((p/'import-receipt.json').read_text());out=[]
 numbers=range(1,61)if n!=7 else[*range(16,31),*range(46,61)]
 for num in numbers:
  ident=int(receipt['question_ids'][num-1]);q=live[ident,S];assert q['status']=='published'and q['question_difficulty']!='hard'and ident not in old
  out.append({'existing':q,'difficulty':{'easy':'mudah','medium':'sedang'}[q['question_difficulty']],'source':{'kind':'shared_reviewed_foundation','folder':str(p.relative_to(ROOT)),'number':num,'question_id':ident,'fingerprint':q['fingerprint'],'content_version':int(q['content_version']),'source_subject':S,'target_subject':S,'target_grade':'sd_6','target_material':n}})
 manifest[S][str(n)]=out
ids=[int(q['existing']['id'])for rows in manifest[S].values()for q in rows];assert len(ids)==len(set(ids))==270
(HERE/'FOUNDATIONS.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
for n,a in manifest[S].items():print(n,len(a),dict(Counter(q['difficulty']for q in a)))
