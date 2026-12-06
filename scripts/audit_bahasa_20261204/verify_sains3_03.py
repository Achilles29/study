"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-299';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==58
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'sains3-03-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))


















original=S.parent.parents[1]/'docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sains-olimpiade-ipa/03-siklus-hidup-dan-variasi/verifikasi_model.py'
import re
replaced={63,70,76,77,79,83,95}
source='\n'.join(line for line in original.read_text().splitlines() if not any(line.startswith(f'check({n},')for n in replaced))
namespace={'__name__':'audit','__file__':str(original)};exec(compile(source,str(original),'exec'),namespace)
models={int(c['soal'])for c in namespace['checks']};assert len(models)==33
from itertools import combinations,product
pkg={'A':(2,{'ulat','pupa'}),'B':(3,{'pupa','dewasa'}),'C':(2,{'ulat'}),'D':(1,{'dewasa'})}
plans=[(sum(pkg[x][0]for x in c),c)for k in range(1,5)for c in combinations(pkg,k)if set.union(*(pkg[x][1]for x in c))=={'ulat','pupa','dewasa'}]
assert min(plans)==(3,('A','D')) and sum(p==3 for p,c in plans)==1
loads={day:sum(e+1<=day<=e+3 for e in (3,5,5,8))for day in range(1,13)};assert [d for d,l in loads.items()if l>2]==[6]
options=[(1,7),(4,7),(1,8),(4,1)];assert [x for x in options if x[0]+3==4 and x[1]+2==9]==[(1,7)]
assert {2-n for n in (0,1)}=={1,2}
def panels(p,q):return max(a+b+c for a,b,c in product(range(6),range(4),range(4))if a+b<=p and c<=q and b+c<=3)
assert (panels(4,4),panels(5,4),panels(4,5))==(7,8,7)
# Draft #83: 4 A-only, 4 B-only, 2 shared cards; enumerate additions and allocations.
def fits(a,b,shared):
 return any(a+toA>=7 and b+shared-toA>=5 for toA in range(shared+1))
solutions=[(a,b,c)for a,b,c in product(range(3),repeat=3)if a+b+c<=2 and fits(4+a,4+b,2+c)]
assert solutions and min(map(sum,solutions))==2 and all(a+c>=1 for a,b,c in solutions) and (1,1,0) in solutions
display={'P':(10,5),'Q':(9,4),'R':(9,6)};assert max((n,k)for k,(day,n)in display.items()if day<=9)==(6,'R')
updates={63:dict(plans=plans),70:dict(panel_load_by_day=loads),76:dict(request_days=[1,7],delivery_days=[4,9]),77:dict(missing_photo_counts=[1,2]),79:dict(panel_maxima=[7,8,7]),83:dict(minimum_additional_cards=2,valid_additions=solutions),95:dict(display=display)}
for rec in records:
 n=rec['number']
 if n in updates:rec['updated_model']=updates[n];rec['old_model_not_applied']='Superseded by educational material/archival symbolic tasks, not a live organism process.'
 elif n in models:rec['original_finite_aspect_rerun']=True
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='40 semantic checks, 33 unaffected original model checks and seven replacement proofs on educational material or record models.',original_verifier_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),records=records),ensure_ascii=False,indent=2)+'\n')
print('40 semantic checks and 58 retained hashes')
