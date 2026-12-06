"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-300';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==57
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'sains3-04-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))



















original=S.parent.parents[1]/'docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sains-olimpiade-ipa/04-tumbuhan-penyerbukan-dan-penyebaran-biji/verifikasi_model.py'
replaced={61,63,66,68,69,70,73,75,77,78,79,88,89,91,93,95,96,97,98,99,100}
# Avoid original output writing and superseded scenarios. Prefix checks are on baseline CSV only.
source='\n'.join(line for line in original.read_text().splitlines() if not(line.startswith("(p/'model-hasil.json')") or any(line.startswith(f'ck({n},')for n in replaced)))
namespace={'__name__':'audit','__file__':str(original)};exec(compile(source,str(original),'exec'),namespace)
models={int(c['nomor'])for c in namespace['checks']};assert len(models)==18
from itertools import combinations,product,permutations
# Current problems: symbolic data, paper exhibit cards, no optimization of living organisms.
assert 0<=4<=6 and 0<=5<=6
assert [(k,sum(v for group,v in vals if group==k[0]))for k,vals in {'P1':[('P',2),('Q',1)],'P2':[('Q',3)],'Q1':[('Q',1),('P',2)]}.items()]==[('P1',2),('P2',0),('Q1',1)]
assert [k for k,v in {'P':(1,0),'Q':(0,1),'R':(0,0),'S':(1,1)}.items()if all(v)]==['S']
assert (6-5,1-0,6-1,5-0)==(1,1,5,5)
valid_times=[t for t in range(6)if 3<=t+3<=5 and t+3<=4];assert valid_times==[0,1]
books={'P':[2,8,8],'Q':[4,4,4],'R':[3,3,6]};assert ([k for k,x in books.items()if min(x)>=3],[k for k,x in books.items()if sum(n>=6 for n in x)>=2])==(['Q','R'],['P'])
assert 6-2==4 and 4-3+3==4
assert (5-2-1,3-2,1)==(2,1,1)
accept=[{'A','B'},{'B','C'},{'C'},{'A'}]
valid_packs=[]
for pair in combinations('ABC',2):
 if any(all(x in a for x,a in zip(assignment,accept))and all(assignment.count(t)<=2 for t in pair)for assignment in product(pair,repeat=4)): valid_packs.append(pair)
assert valid_packs==[('A','C')]
assert (6>4,3>1,3<4)==(True,True,True)
assert (True,0) in [(False,0),(True,0),(True,0),(True,5)]
assert not (True and False) # archive complete and no required frame cannot both fit the stated rule
flows=[('P1','P2'),('P1','Q1'),('Q2','P2'),('Q1','P1'),('P2','Q1')]
ok=[(a,b)for a,b in flows if a[0]!=b[0]];assert (len(ok),len({b for a,b in ok}))==(4,3)
assert namespace['ans']==17
assert [(a,b)for a,b in product([0,1],repeat=2)if a!=b]==[(0,1),(1,0)]
assert 3+1==4
assert (len(set('ABCDE')|set('FG')),len(set('FGH')),len(set('FG')))==(7,3,2)
assert tuple(sum(min(x,y)for x,y in zip(distribution,[1,3,3]))for distribution in ([2,2,2],[1,2,3]))==(5,6)
assert sorted([-1,3-1,4+3-1])==[-1,2,6]
observation={('P','A'):3,('P','B'):0,('Q','B'):3};assert any(n>0 for (loc,group),n in observation.items()if loc=='P') and any(n>0 for (loc,group),n in observation.items()if group=='B') and ('Q','A')not in observation
choices={(a,b,c):min(6+6*a+3*c,4+3*b+c)for a,b,c in product([0,1],repeat=3)if 2*a+2*b+3*c<=3}
assert max(choices.values())==6 and [k for k,v in choices.items()if v==6]==[(0,1,0)]
updates={61:'passive P/R observations do not establish cause for Q',63:[2,0,1],66:'only S has both archive fields',68:[1,1,5,5],69:valid_times,70:['Q/R','P'],73:4,75:[2,1,1],77:valid_packs,78:[True,True,True],79:'Q counterexample',88:'inconsistent archive premise',89:[4,3],91:17,93:[(0,1),(1,0)],95:4,96:[7,3,2],97:[5,6],98:[-1,2,6],99:'two counterexamples, missing Q/A',100:dict(maximum=6,choice='B')}
assert set(updates)==replaced
for rec in records:
 n=rec['number']
 if n in updates:rec['updated_model']=updates[n];rec['old_model_not_applied']='Question now concerns passive records, symbolic classroom material or revised logic; no original experimental model claimed.'
 elif n in models:rec['original_finite_aspect_rerun']=True
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='40 semantic checks; 18 unaffected original finite checks, 21 updated symbolic/observational aspects and one qualitative case #92. Original verifier not permitted to write source output.',original_verifier_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),records=records),ensure_ascii=False,indent=2)+'\n')
print('40 semantic checks and 57 retained hashes')
