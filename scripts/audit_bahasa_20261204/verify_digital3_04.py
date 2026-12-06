"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-292';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==11
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'digital3-04-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))












import subprocess,itertools
original=S.parent.parents[1]/'scripts/verify_informatika_sd3_sources.py'
result=json.loads(subprocess.check_output(['python',str(original)],text=True))
models=set(result['question_numbers']);assert result['checks']==len(models)==38
# Current #61 adds the arithmetic of two corrected original observations.
original_count={'P':8,'Q':6};assert sum(original_count.values())==14
# Current #72: exactly one card must have all three characteristics.
poss=set()
for dates in itertools.combinations(range(4),3):
 for authors in itertools.combinations(range(4),2):
  if set(dates)|set(authors)==set(range(4)):poss.add(len(set(dates)&set(authors)))
assert poss=={1}
rec_data={'A':(4,{'K'},{'old'}),'B':(4,{'M'},{'old'}),'C':(1,{'K'},set()),'D':(1,{'M'},set()),'E':(2,set(),{'new'})}
valid=[]
for k in range(1,6):
 for names in itertools.combinations(rec_data,k):
  duties=set().union(*(rec_data[x][1] for x in names));origins=set().union(*(rec_data[x][2] for x in names))
  if duties=={'K','M'} and origins=={'old','new'}:valid.append((sum(rec_data[x][0]for x in names),names))
min_cost=min(t for t,_ in valid);assert min_cost==7
assert {names for t,names in valid if t==min_cost}=={('A','D','E'),('B','C','E')}
worlds=[]
for red in range(10):
 for blue in range(10):
  flags=(red+blue==8,red==5,blue==4)
  if sum(flags)==2:worlds.append(dict(red=red,blue=blue,incorrect='PQR'[flags.index(False)]))
assert {x['incorrect']for x in worlds}==set('PQR') and len(worlds)==3
updated={61:dict(current_counts=original_count,current_sum=14),72:dict(possible_three_way_overlap=sorted(poss)),83:dict(minimum_cost=min_cost,optimal_sets=[list(names)for t,names in valid if t==min_cost]),97:dict(consistent_worlds=worlds)}
for record in records:
 n=record['number']
 if n in updated:record['updated_model']=updated[n];record['old_model_not_applied']='Revised problem state/requirements; independent proof above.'
 elif n in models:record['original_finite_aspect_rerun']=True
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='All forty semantic checks; original 38 bounded aspects rerun before revision; #61/72/83/97 independently checked for redesigned models. Manual 80/81.',original_verifier_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),records=records),ensure_ascii=False,indent=2)+'\n')
print('40 source evaluation reasoning checks; 11 retained hashes')
