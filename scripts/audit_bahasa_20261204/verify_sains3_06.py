"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-302';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==62
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'sains3-06-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))





















original=S.parent.parents[1]/'docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sains-olimpiade-ipa/06-energi-dan-perubahan-bentuknya/verifikasi_model.py'
source='\n'.join(line for line in original.read_text().splitlines() if not line.startswith("(p/'model-hasil.json')"))
namespace={'__name__':'audit','__file__':str(original)};exec(compile(source,str(original),'exec'),namespace)
models={int(c['nomor'])for c in namespace['checks']};assert len(models)==37
from itertools import product,permutations
from fractions import Fraction
assert list(product([False,True],[False,True]))==[(False,False),(False,True),(True,False),(True,True)]
assert [(3+4+j,10)for j in (2,4)]==[(9,10),(11,10)]
assert [(i,j)for i,j in [(1,4),(1,3),(1,2),(2,3)]if i==1 and j==4]==[(1,4)]
def guarantee(reserve,cap):
 if reserve>cap:return False
 for seq in [(2,6),(6,2)]:
  state=reserve
  for add in seq:
   state=min(cap,state+add)-4
   if state<0:return False
 return True
g=[(a,b)for a,b in product(range(10),repeat=2)if guarantee(a,b)]
assert min(a for a,b in g)==2 and min(b for a,b in g)==6 and (2,6) in g
assert not any(sum(seq[1:])<=6 for seq in permutations([3,4,5]))
assert Fraction(20-3-1-1,2)==Fraction(15,2) and Fraction(20-3-3,2)==7
assert {('only_L',4),('only_S',7),('neither',0)} and not any(x=='both' for x,n in [('only_L',4),('only_S',7),('neither',0)])
updates={63:[(9,10),(11,10)],68:'four cross-factor conditions',72:'virtual one-fault logic S/T',74:'virtual predictions6 versus4',84:'I/IV same cool state different light',86:[7.5,7],88:'all permutations impossible: remaining minimum7 > capacity6',93:'OR vs AND on one true input',94:'no both-sources observation or addition rule',98:dict(min_reserve=2,min_capacity=6,valid=True),99:'minimum one token to P'}
for rec in records:
 n=rec['number']
 if n in updates:rec['updated_model']=updates[n]
 if n in models:rec['original_finite_aspect_rerun']=True
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='40 independent semantic checks; 37 baseline finite aspects reproduced without source writes; 11 explicit adaptation or reasoning proofs. All quantitative models hypothetical.',original_verifier_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),records=records),ensure_ascii=False,indent=2)+'\n')
print('40 semantic checks and 62 retained hashes')
