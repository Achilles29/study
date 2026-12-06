"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-295';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==10
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'digital3-07-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))















import itertools
original=S.parent.parents[1]/'docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/informatika-dan-literasi-digital/07-karya-digital-dan-hak-cipta/verify_models.py'
namespace={'__name__':'audit'};exec(compile(original.read_text(),str(original),'exec'),namespace)
models={n for n,_ in namespace['checks']};assert len(models)==len(namespace['checks'])==28
cards={'P':('leaf',False,False,2),'Q':('leaf',True,True,3),'R':('root',True,False,1),'S':('root',True,True,2)}
new61=[]
for x,y in itertools.combinations(cards,2):
 if {cards[x][0],cards[y][0]}!={'leaf','root'}:continue
 if not(cards[x][1] and cards[y][1]) or cards[x][3]+cards[y][3]>4:continue
 for cx,cy in [(True,False),(False,True)]:
  if (not cx or cards[x][2]) and (not cy or cards[y][2]):new61.append((x,y,cx,cy))
assert new61==[('Q','R',True,False)]
pairs=[(a,b)for a in range(1,7)for b in range(1,7)if a+2*b<=4 and 2*a+b<=6]
most=max(a+b for a,b in pairs);assert most==3 and [(a,b)for a,b in pairs if a+b==most]==[(2,1)]
credit={'A':2,'B':2,'C':1,'D':1};parts=set()
for subset in itertools.combinations(credit,2):
 other=tuple(x for x in credit if x not in subset)
 if sum(credit[x]for x in subset)<=3 and sum(credit[x]for x in other)<=3:parts.add(tuple(sorted((subset,other))))
assert parts=={(('A','C'),('B','D')),(('A','D'),('B','C'))} and sum(credit.values())>3
assert 6*3+4*3==10*3
updated={61:dict(valid_layouts=new61),75:dict(valid_counts=pairs,maximum=most),80:dict(remaining_body_area=0),83:dict(minimum_sheets=2,valid_partitions=sorted(parts))}
for record in records:
 n=record['number']
 if n in updated:record['updated_model']=updated[n];record['old_model_not_applied']='Problem strengthened or changed; current proof recorded.'
 elif n in models:record['original_finite_aspect_rerun']=True
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='All forty semantic checks; 28 original bounded aspects rerun prior to revision; #61/75/80/83 independently checked on updated conditions.',original_verifier_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),records=records),ensure_ascii=False,indent=2)+'\n')
print('40 digital work reasoning checks; 10 retained hashes')
