"""Manual independent semantic key reference for difficult social studies applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-312';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==64
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'sosial3-08-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
























original=S.parent.parents[1]/'docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sosial-olimpiade-ips/08-data-sosial-dan-cerita-yang-berimbang/verify.py'

# Use the later original verify.py, which checks corrected models 68/77/80/88/95.
# Q91 uses a new dataset; do not count its old assertion.
s=original.read_text();start=s.index('# 91.');stop=s.index('oldP=',start)
source=s[:start]+s[stop:]
namespace={'__name__':'audit','__file__':str(original)};exec(compile(source,str(original),'exec'),namespace)
models=set(namespace['passed']);assert models==set(range(61,101))-{70,91,94}
from collections import Counter
votes=[('ABC',5),('BCA',4),('CAB',3)];first=Counter();points=Counter()
for order,n in votes:
 first[order[0]]+=n
 for i,k in enumerate(order):points[k]+=n*(2-i)
assert dict(first)=={'A':5,'B':4,'C':3} and dict(points)=={'A':13,'B':13,'C':10}
for rec in records:
 if rec['number'] in models:rec['original_finite_aspect_rerun']=True
 elif rec['number']==91:rec['updated_model']=dict(first=dict(first),points=dict(points))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='40 independent semantic checks, 37 unchanged finite model aspects from later verify.py; #91 independently recalculated new dataset; #70/94 evidence and neutral wording manual.',original_verifier_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),records=records),ensure_ascii=False,indent=2)+'\n')
print('40 semantic checks, 37 bounded originals, 1 new model and 64 retained hashes')
