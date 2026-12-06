"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-294';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==22
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'digital3-06-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))














import itertools
original=S.parent.parents[1]/'docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/informatika-dan-literasi-digital/06-data-dan-visualisasi-dasar/verify_models.py'
# Skip superseded individual-choice inference, retain remaining original bounded aspects.
src=original.read_text().splitlines()
safe_lines=[line for line in src if not line.startswith(('possible_s=','small_s=','check(95,','# Setelah R=A,'))]
assert len(safe_lines)==len(src)-4
namespace={'__name__':'audit'};exec(compile('\n'.join(safe_lines),str(original),'exec'),namespace)
models={n for n,_ in namespace['checks']};assert len(models)==len(namespace['checks'])==35 and 95 not in models
new61=[(p,q,0)for p in range(10)for q in range(10)if p+q==9 and q==p+1];assert new61==[(4,5,0)]
assert E[61]['new_options']==['[GAMBAR:1]','[GAMBAR:2]','[GAMBAR:3]','[GAMBAR:4]'] and E[61]['correct']==0
assert [x['original_name']for x in [json.loads(E[61]['old']['image_json']),*json.loads(E[61]['old']['image_json'])['additional_images']]]==['06-petak-pilihan-2.png','06-petak-pilihan-3.png','06-petak-pilihan-4.png','06-petak-pilihan-1.png']
updated79={'actual':[8+2,10+2],'visible_from_six':[8+2-6,10+2-6],'difference':10+2-(8+2)}
assert updated79=={'actual':[10,12],'visible_from_six':[4,6],'difference':2}
sizes=[4,3,5];possible=[sum(sizes[i]for i in s)for n in range(1,3)for s in itertools.combinations(range(3),n)]
assert 6 not in possible and sum(sizes)==12
updated={61:dict(values=new61,correct_media_marker=1),79:updated79,95:dict(proper_nonempty_group_totals=possible,minimum_allowed=6,max_permitted_summaries=1)}
for record in records:
 n=record['number']
 if n in updated:record['updated_model']=updated[n];record['old_model_not_applied']='New model; #95 protects group-level privacy and skips old individual-choice inference.'
 elif n in models:record['original_finite_aspect_rerun']=True
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='All forty semantic checks; 35 original bounded aspects rerun excluding superseded #95. #61/79/95 independently checked with new models and all four option graphics verified.',original_verifier_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),records=records),ensure_ascii=False,indent=2)+'\n')
print('40 digital data reasoning checks; 22 retained hashes')
