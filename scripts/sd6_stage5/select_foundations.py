"""Select reviewed digital-literacy prerequisites, excluding existing grade6 IDs."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent;BACKUP=Path('/root/backups/sd6-stage5-20261124')
s='informatika-dan-literasi-digital';BASE=ROOT/'docs/kurikulum/pengayaan-sd/kelas-06-sd/bank-soal';assert not(BASE/s).exists()
live={(int(q['id']),q['subject']):q for q in json.loads((BACKUP/'before-grade5.json').read_text())['questions']};old6={int(q['id'])for q in json.loads((BACKUP/'before-grade6.json').read_text())['questions']};manifest={s:{}}
for n,src in [(1,1),(2,3),(3,4),(4,5),(5,6),(7,7),(8,2)]:
 p=next((ROOT/'docs/kurikulum/pengayaan-sd/kelas-05-sd/bank-soal'/s).glob(f'{src:02}-*'));receipt=json.loads((p/'import-receipt.json').read_text());out=[]
 for number,ident in enumerate(receipt['question_ids'],1):
  q=live[int(ident),s]
  if q['question_difficulty']=='hard' or int(ident)in old6:continue
  assert q['status']=='published';level={'easy':'mudah','medium':'sedang'}[q['question_difficulty']]
  out.append({'existing':q,'difficulty':level,'source':{'kind':'shared_reviewed_foundation','folder':str(p.relative_to(ROOT)),'number':number,'question_id':int(ident),'fingerprint':q['fingerprint'],'content_version':int(q['content_version']),'source_subject':s,'target_subject':s,'target_grade':'sd_6','target_material':n}})
 assert len(out)==60,(n,len(out));manifest[s][str(n)]=out
# Visual prerequisites belong in unit6; keep quality/sampling items in unit3.
move={4,5,6,12,14,15,17,18,19,20,23,25,27,29,30,32,34,37,39,44,46,50,53,56,57,59,60}
source=manifest[s]['3'];manifest[s]['6']=[q for q in source if q['source']['number']in move];manifest[s]['3']=[q for q in source if q['source']['number']not in move]
for q in manifest[s]['6']:q['source']['target_material']=6
ids=[int(q['existing']['id'])for a in manifest[s].values()for q in a];assert len(ids)==len(set(ids))==420
(HERE/'FOUNDATIONS.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n');print('420 source IDs selected, no overlap prior grade6.')
