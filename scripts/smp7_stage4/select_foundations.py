from pathlib import Path
from collections import Counter
import csv,json,re,unicodedata
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
ROWS=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
LIVE={int(q['id']):q for q in json.loads(Path('/root/backups/smp7-stage4-20261130/before.json').read_text())['questions']}
USED={int(q['id'])for q in LIVE.values()if any(s['grade']=='smp_7'for s in q['scopes'])};OUT={}
def select(target,n,grade,subject,material,alignment):
 r=next(r for r in ROWS if r['kelas']==f'kelas-0{grade}-sd'and r['mapel']==subject and int(r['nomor_materi'])==material);p=ROOT/r['folder'];ids=json.loads((p/'import-receipt.json').read_text())['question_ids'];items=[];counts=Counter()
 numbers=list(range(1,61)) + ([] if target=='seni-musik' and n==1 else list(range(81,101)))
 for no in numbers:
  ident=ids[no-1]
  q=LIVE[int(ident)];diff={'easy':'mudah','medium':'sedang','hard':'sulit'}[q['question_difficulty']]
  if ident in USED or int(ident)in USED:continue
  assert q['status']=='published'and len(q['options'])==4
  scope=next(s for s in q['scopes']if s['grade']==f'sd_{grade}'and s['subject']=={'pendidikan-pancasila':'ppkn'}.get(subject,subject))
  existing={**q,'subject':subject,'grade':f'sd_{grade}','scope_difficulty':scope['difficulty']}
  items.append({'existing':existing,'difficulty':diff,'source':{'kind':'shared_reviewed_foundation','folder':r['folder'],'number':no,'question_id':int(ident),'fingerprint':q['fingerprint'],'content_version':int(q['content_version']),'source_subject':subject,'target_subject':target,'target_grade':'smp_7','target_material':n,'alignment':alignment}});USED.add(int(ident));counts[diff]+=1
 OUT.setdefault(target,{})[str(n)]=items

MAPPING={
'seni-musik':{1:(6,1),3:(6,3),6:(6,5),7:(6,6),8:(6,8)},
'seni-rupa':{1:(6,1),2:(5,1),3:(6,3),4:(6,4),5:(6,5),6:(6,6),7:(6,8),8:(5,8)},
'seni-tari':{1:(6,2),2:(6,1),3:(5,3),4:(6,4),5:(6,3),6:(5,5),7:(6,5),8:(6,7)}}
for subject,items in MAPPING.items():
 for n,(grade,src)in items.items():select(subject,n,grade,subject,src,'Dasar terkurasi sebagai prasyarat; pendalaman FaseD pada kasus baru. Isi dan versi sumber tetap.')
(HERE/'FOUNDATIONS.json').write_text(json.dumps(OUT,ensure_ascii=False,indent=2)+'\n')
for s,items in OUT.items():
 for n,a in items.items():print(s,n,len(a),dict(Counter(q['difficulty']for q in a)))
