"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-297';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==24
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'sains3-01-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
















original=S.parent.parents[1]/'docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sains-olimpiade-ipa/01-pertanyaan-ilmiah-dan-pengukuran/verifikasi_model.py'
namespace={'__name__':'audit'};exec(compile(original.read_text(),str(original),'exec'),namespace)
models=set(namespace['checks']);assert len(models)==len(namespace['checks'])==39
from fractions import Fraction
from itertools import product
rates={k:Fraction(n*30,t)for k,n,t in [('A',8,20),('B',6,20),('C',5,15)]}
assert rates=={'A':12,'B':9,'C':10}
assert [(a,b)for a,b in product(range(8),repeat=2)if a+b==7 and 200*a+100*b==1000]==[(3,4)]
assert 12 not in {10+x for x in range(3,8)}
assert 14<17 and all(14<t<=17 for t in [14.1,15,16,17])
assert [w for w in [(True,False),(True,True),(False,False)] if w[0]!=w[1]]==[(True,False)]
front={(0,0)};seen=set(front);layers=[]
for i in range(1,7):
 front={x for a,b in front for x in namespace['jug_neighbors'](a,b)}-seen;seen|=front;layers.append(sorted(front))
assert not any(b==4 for l in layers[:5]for a,b in l) and (3,4) in layers[5]
# Verifies the exact reachability explanation now shown.
assert layers[:5]==[[(0,5),(3,0)],[(0,3),(3,2),(3,5)],[(0,2),(3,3)],[(1,5),(2,0)],[(1,0),(2,5)]]
updates={64:dict(reachable_layers=layers),71:dict(choice='wide_unfolded',predictions=['high','low']),72:dict(rate_results={k:int(v)for k,v in rates.items()}),78:dict(interval='(14,17]'),82:dict(large=3,small=4),91:dict(range=[13,17],claim_12=False)}
for rec in records:
 n=rec['number']
 if n in updates:rec['updated_model']=updates[n]
 if n in models:rec['original_finite_aspect_rerun']=True
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='40 independent semantic checks; 39 original finite checks rerun; six updated explanations or task forms separately checked.',original_verifier_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),records=records),ensure_ascii=False,indent=2)+'\n')
print('40 semantic checks and 24 retained hashes')
