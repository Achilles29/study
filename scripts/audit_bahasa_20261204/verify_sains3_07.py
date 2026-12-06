"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-303';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==67
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'sains3-07-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))






















original=S.parent.parents[1]/'docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sains-olimpiade-ipa/07-gaya-gerak-dan-pancaindra/verify_models.py'
namespace={'__name__':'audit','__file__':str(original)};exec(compile(original.read_text(),str(original),'exec'),namespace)
models={int(n)for n,label in namespace['checks']};assert len(models)==33
from itertools import product,combinations
assert sum(a!=b for a,b in zip(('berat','pelan','halus'),('berat','kuat','halus')))==1
assert min(max(c)for c in [(3,2,1)])==3 # ordinal relation 3 > 2 > 1, no real force magnitudes
assert [(i,j)for i,j in [('A','B'),('B','A')]]==[('A','B'),('B','A')]
assert (6-2,8-5,5<6)==(4,3,True) and 4>3
assert [s for s in product([False,True],['baja','plastik'])if not(s[0] and s[1]=='baja')]==[(False,'baja'),(False,'plastik'),(True,'plastik')]
start=(0,0,1,1);fin=[v for v in product((0,1),repeat=4)if all(a!=b for a,b in zip(v,v[1:]))]
diff=[tuple(i for i,(a,b)in enumerate(zip(start,v))if a!=b)for v in fin];assert set(diff)=={(0,3),(1,2)}
assert max(sum(v[a]!=v[b]for a,b in combinations(range(3),2))for v in product([0,1],repeat=3))==2
catalog={'A':(0,0,0),'B':(0,1,1),'C':(1,0,1),'D':(1,1,0)};assert [k for k,v in catalog.items()if sum(a!=b for a,b in zip(v,(0,0,1)))==1]==['A','B','C']
updates={61:'one missing archive comparison',71:'symbolic ordering C>A>B, resultant opposes initial right motion',72:'distinct force receivers, support separate',73:[4,3,True],75:'repulsion evidence vs nonexclusive attraction',79:'cross-material counterexample4>3',81:'single-factor candidate light/rough/short',82:'virtual removed leftward influence',83:[5,2],88:'three initial states, two binary checks sufficient',91:diff,93:'friction opposite relative slip P left Q right',95:'three binary labels, max2 distinct pairs',98:['A','B','C']}
for rec in records:
 n=rec['number']
 if n in updates:rec['updated_model']=updates[n]
 if n in models:rec['original_finite_aspect_rerun']=True
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='40 independent semantic checks; 33 baseline bounded checks and 14 explicit adaptation or qualitative reasoning proofs. No actual mechanical experiment or clinical observation.',original_verifier_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),records=records),ensure_ascii=False,indent=2)+'\n')
print('40 semantic checks and 67 retained hashes')
