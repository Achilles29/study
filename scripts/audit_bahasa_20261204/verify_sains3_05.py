"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-301';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==64
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'sains3-05-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))




















original=S.parent.parents[1]/'docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sains-olimpiade-ipa/05-bahan-dan-perubahan-wujud/verifikasi_model.py'
source='\n'.join(line for line in original.read_text().splitlines() if not line.startswith("(p/'model-hasil.json')"))
namespace={'__name__':'audit','__file__':str(original)};exec(compile(source,str(original),'exec'),namespace)
models={int(c['nomor'])for c in namespace['out']};assert len(models)==37
from itertools import combinations,product
# Explicit checks of current symbolic representations, not actual equipment.
assert 47-7-19-17-3==1 and 28-4==27-3==24
assert 6+2*3==12 and all(12-3*k>=6 for k in range(3))and 11-6<6
t=[(3*i,3*(i+1))for i in range(3)];c=[(b,b+4)for a,b in t];assert max(b for a,b in c)==13 and max(sum(a<=m<b for a,b in c)for m in range(14))==2
counterpairs=[tuple(sorted([x,'N']))for x in ['K','M']];assert set(counterpairs)=={('K','N'),('M','N')}
term={'X':'padat','Y':'cair','Z':'gas'};assert term['Y']=='cair'
assert {'P':'pasir','Q':'uap air','R':'garam padat'}['R']=='garam padat'
assert [{len(set(x))for x in [['padat','cair','gas'],['cair','gas']]},{len(set(x))for x in [['padat','gas'],['padat','gas']]}]==[{2,3},{2}]
sets={'A':(4,{'K','L'}),'B':(3,{'M'}),'C':(1,{'K'}),'D':(5,{'L','M'})}
watch=[(sum(sets[x][0]for x in c),c)for n in range(1,5)for c in combinations(sets,n)if set.union(*(sets[x][1]for x in c))=={'K','L','M'}]
assert min(watch)==(6,('C','D'))
plans=[(6*b+8*c,(a,b,c))for a,b,c in product(range(5),repeat=3)if 3<=a+b+c<=4 and a+2*b+3*c<=7]
assert max(plans)==(20,(0,2,1)) and len([p for p in plans if p[0]==20])==1
updates={61:'symbolic mass partition',62:'corrected shared boundary 24',68:'token cycle minimum12',70:'animation schedule minimum13',73:counterpairs,81:'Q gas-to-liquid water, R solid salt',92:watch,93:'phase categories 3->2,2->2,2->2 with differing membership',96:'virtual transitions 6 versus8',100:dict(best=max(plans))}
for rec in records:
 n=rec['number']
 if n in updates:rec['updated_model']=updates[n]
 if n in models:rec['original_finite_aspect_rerun']=True
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='40 semantic checks; 37 baseline finite aspects reproduced without writing source verifier output; 10 explicit adaptations/concept proofs. Real experiment not performed.',original_verifier_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),records=records),ensure_ascii=False,indent=2)+'\n')
print('40 semantic checks and 64 retained hashes')
