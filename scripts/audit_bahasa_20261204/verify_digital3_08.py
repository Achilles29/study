"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-296';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==1
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'digital3-08-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
















import itertools
original=S.parent.parents[1]/'docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/informatika-dan-literasi-digital/08-etika-privasi-dan-keseimbangan-layar/verify_models.py'
src=original.read_text().splitlines()
skip=("records={'R':('A','musik'",'match=lambda cols:','ck(68,','messages94=','flagged94=','ck(94,','# Tujuh peserta nonMira','ck(98,')
safe=[line for line in src if not line.startswith(skip)]
assert len(safe)==len(src)-8
ns={'__name__':'audit'};exec(compile('\n'.join(safe),str(original),'exec'),ns)
models={n for n,_ in ns['checks']};assert len(models)==len(ns['checks'])==32 and not models&{68,94,98}
groups={'A':[2,3,4],'B':[6,2]}
max_reports=sum(sum(values)//5 for values in groups.values())
assert max_reports==2 and [sum(v)for v in groups.values()]==[9,8]
assets={'Q':(4,set('GV')),'R':(3,set('VJ')),'S':(1,set('J')),'T':(2,set('G'))}
solutions=[]
for n in range(1,5):
 for names in itertools.combinations(assets,n):
  if set().union(*(assets[k][1]for k in names))>=set('GVJ'):solutions.append((sum(assets[k][0]for k in names),names))
cost=min(c for c,_ in solutions);best=[p for c,p in solutions if c==cost]
assert cost==5 and best==[('Q','S'),('R','T')]
texts={'P':'Cara membuat jadwal yang rapi','Q':'Lomba membaca dimulai Jumat pukul 09.00','R':'Gambar pelangi buatan tim'}
flagged={n for n,t in texts.items()if 'jadwal' in t.lower().split()};event_times={'Q'}
assert flagged=={'P'} and event_times-flagged=={'Q'}
panels={'P':(3,'grafik',True,'Senin'),'Q':(2,'teks',True,'Senin'),'R':(2,'grafik',False,'Senin'),'S':(1,'teks',True,'Jumat'),'T':(4,'internal',False,'Senin')}
valid=[(a,b)for a,b in itertools.combinations(panels,2)if all(panels[k][2] and panels[k][3]=='Senin' for k in (a,b)) and {panels[a][1],panels[b][1]}=={'grafik','teks'} and panels[a][0]+panels[b][0]<=6]
assert valid==[('P','Q')]
e=E[51];assert e['id']==45142 and {(s['grade'],s['subject'])for s in e['old']['scopes']}=={('sd_3','informatika-dan-literasi-digital'),('sd_4','informatika-dan-literasi-digital'),('sd_5','koding-dan-kecerdasan-artifisial-pradasar'),('sd_6','koding-dan-kecerdasan-artifisial-pradasar')}
correct=e['new_options'][e['correct']]
assert correct=='Gunakan satu daftar langkah untuk mode teks dan audio yang dapat dipilih, lalu uji keduanya bersama pengguna dan guru setelah perubahan isi.'
cross=[dict(number=51,id=e['id'],key='ABCD'[e['correct']],answer=correct,reason='Literasi digital: aksesibilitas dan penghargaan kebutuhan pengguna. Koding/KA proyek: sumber data langkah bersama untuk dua mode keluaran, pilihan pengguna, uji kesetaraan setelah perubahan dan perbaikan berdasarkan masukan. Tidak mengasumsikan diagnosis atau kemampuan pengguna.')]
updated={68:dict(whole_group_counts={name:sum(v)for name,v in groups.items()},max_permitted_reports=max_reports),85:dict(cost=cost,approved_optimal_assets=best),94:dict(word_flagged=sorted(flagged),actual_event_time=sorted(event_times)),98:dict(approved_public_outputs=valid,lines=5)}
for record in records:
 n=record['number']
 if n in updated:record['updated_model']=updated[n];record['old_model_not_applied']='Old matching/person-inference, sensitive keyword or redaction model replaced; new privacy-protective or benign model.'
 elif n in models:record['original_finite_aspect_rerun']=True
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='All forty semantic checks; 32 original bounded aspects rerun excluding superseded #68/94/98, #68/85/94/98 independently checked. #51 additional cross-program check.',original_verifier_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),cross_program_checks=cross,records=records),ensure_ascii=False,indent=2)+'\n')
print('40 digital ethics reasoning checks; 1 retained hash; 1 cross-program competency')
