from pathlib import Path
from collections import Counter
import csv,json
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
ROWS=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
LIVE={int(q['id']):q for q in json.loads(Path('/root/backups/smp7-stage3-20261130/before.json').read_text())['questions']}
USED={int(q['id'])for q in LIVE.values()if any(s['grade']=='smp_7'for s in q['scopes'])};OUT={}
MAP={
'pjok':[(4,'pjok',7),(6,'pjok',2),(6,'pjok',3),(6,'pjok',4),(5,'pjok',5),(5,'pjok',6),(6,'pjok',6),(5,'pjok',8)],
'informatika':[(6,'koding-dan-kecerdasan-artifisial',1),(6,'informatika-dan-literasi-digital',6),(6,'koding-dan-kecerdasan-artifisial',2),(5,'koding-dan-kecerdasan-artifisial',4),(6,'informatika-dan-literasi-digital',1),(6,'informatika-dan-literasi-digital',4),(6,'informatika-dan-literasi-digital',5),(6,'informatika-dan-literasi-digital',8)],
'koding-dan-kecerdasan-artifisial':[(6,'koding-dan-kecerdasan-artifisial-pradasar',1),(6,'koding-dan-kecerdasan-artifisial',3),(6,'koding-dan-kecerdasan-artifisial',4),(6,'koding-dan-kecerdasan-artifisial',5),(6,'koding-dan-kecerdasan-artifisial-pradasar',6),(6,'koding-dan-kecerdasan-artifisial',6),(6,'koding-dan-kecerdasan-artifisial',7),(6,'koding-dan-kecerdasan-artifisial',8)]}
for target,sources in MAP.items():
 for n,(grade,subject,material)in enumerate(sources,1):
  r=next(r for r in ROWS if r['kelas']==f'kelas-0{grade}-sd'and r['mapel']==subject and int(r['nomor_materi'])==material);p=ROOT/r['folder'];ids=json.loads((p/'import-receipt.json').read_text())['question_ids'];items=[];counts=Counter()
  candidates=[(r,no,ident)for no,ident in enumerate(ids,1)]
  fallback={('pjok',7):(5,'pjok',7),('koding-dan-kecerdasan-artifisial',2):(5,'koding-dan-kecerdasan-artifisial',3)}.get((target,n))
  if fallback:
   fg,fs,fn=fallback;fr=next(x for x in ROWS if x['kelas']==f'kelas-0{fg}-sd' and x['mapel']==fs and int(x['nomor_materi'])==fn)
   candidates += [(fr,no,ident)for no,ident in enumerate(json.loads((ROOT/fr['folder']/'import-receipt.json').read_text())['question_ids'],1)]
  for r,no,ident in candidates:
   grade=int(r['kelas'].split('-')[1]);subject=r['mapel']
   q=LIVE[int(ident)];diff={'easy':'mudah','medium':'sedang','hard':'sulit'}[q['question_difficulty']]
   if diff=='sulit' or counts[diff]>=30 or int(ident)in USED:continue
   assert q['status']=='published'and len(q['options'])==4
   scope=next(s for s in q['scopes']if s['grade']==f'sd_{grade}'and s['subject']=={'pjok':'penjaskes','koding-dan-kecerdasan-artifisial':'koding-ka'}.get(subject,subject))
   existing={**q,'subject':subject,'grade':f'sd_{grade}','scope_difficulty':scope['difficulty']}
   alignment=f'Prasyarat {r["materi"]}; konsep awal dipakai sebelum penalaran Fase D yang baru. Bukan pengganti seluruh kedalaman bab SMP.'
   items.append({'existing':existing,'difficulty':diff,'source':{'kind':'shared_reviewed_foundation','folder':r['folder'],'number':no,'question_id':int(ident),'fingerprint':q['fingerprint'],'content_version':int(q['content_version']),'source_subject':subject,'target_subject':target,'target_grade':'smp_7','target_material':n,'alignment':alignment}});USED.add(int(ident));counts[diff]+=1
  OUT.setdefault(target,{})[str(n)]=items
  print(target,n,len(items),dict(counts))
(HERE/'FOUNDATIONS.json').write_text(json.dumps(OUT,ensure_ascii=False,indent=2)+'\n')
