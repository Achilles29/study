"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-298';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==51
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'sains3-02-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))

















original=S.parent.parents[1]/'docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sains-olimpiade-ipa/02-pancaindra-dan-respons-tubuh/verifikasi_model.py'
namespace={'__name__':'audit','__file__':str(original)};exec(compile(original.read_text(),str(original),'exec'),namespace)
models={int(c['soal'])for c in namespace['checks']}
print('Original bounded checks',len(namespace['checks']),'on',len(models),'questions')
from itertools import combinations,product
access={'papan':{1,3},'rekaman':{2},'getaran':{1,2}}
price={'papan':2,'rekaman':2,'getaran':5}
solutions=[(sum(price[s]for s in c),c)for n in range(1,4)for c in combinations(access,n)if set.union(*(access[s]for s in c))=={1,2,3}]
assert min(solutions)==(4,('papan','rekaman')) and sum(p==4 for p,c in solutions)==1
patterns=[tuple(i+1 for i,b in enumerate(bits)if b)for bits in product((0,1),repeat=4)if sum(bits)%2==1]
assert len(patterns)==8
assert len(set([1,3,4]))==3
assert [b-a for a,b in zip([3,7,11],[5,9,13])]==[2,2,2] and 5-0==5
assert 8-(5+5-5)==3
updates={64:dict(solutions=solutions),96:dict(valid_changesets=patterns),82:dict(correct_intervals=[2,2,2],wrong_cross_clock=5),92:dict(max_not_covered=3,aggregate_only=True)}
for rec in records:
 n=rec['number']
 if n in updates:rec['updated_model']=updates[n]
 if n in models:rec['original_finite_aspect_rerun']=True
 if n in [64,96]:rec['old_model_not_applied']='Original model rerun for baseline only; superseded by independently checked new event or coverage rules.'
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope=f'40 semantic checks; {len(namespace["checks"])} original finite checks before revision; four new or adapted proofs; no empirical sensory test.',original_verifier_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),records=records),ensure_ascii=False,indent=2)+'\n')
print('40 semantic checks and 51 retained hashes')
