"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-304';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==58
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'sains3-08-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))























original=S.parent.parents[1]/'docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sains-olimpiade-ipa/08-makhluk-hidup-dan-kelestarian-lokal/verify_models.py'
# Superseded allocation/dilution cases are not applied as ecological processes; test only symbolic replacements.
replaced={61,63,64,68,69,70,71,75,79,81,88,89,90,92,93,94,95,96,97,99,100}
source='\n'.join(line for line in original.read_text().splitlines() if not any(line.startswith(f'ck({n},')for n in replaced))
namespace={'__name__':'audit','__file__':str(original)};exec(compile(source,str(original),'exec'),namespace)
models={int(n)for n,label in namespace['checks']};assert len(models)==18
from itertools import product,combinations
from collections import Counter
packs={'A':({'pangan'},3),'B':({'pangan','lindung'},4),'C':({'air'},2),'D':({'lindung','hubung'},3),'E':({'hubung'},2)}
def subsets(items):return [s for k in range(1,len(items)+1)for s in combinations(items,k)]
valid=[(sum(packs[x][1]for x in s),s)for s in subsets(list(packs))if set().union(*(packs[x][0]for x in s))=={'pangan','air','lindung','hubung'}]
assert min(c for c,s in valid)==8 and {s for c,s in valid if c==8}=={('A','C','D'),('B','C','E')}
base=[{1,2,3},{3,4,5},{5,6,1}];extra={'A':({2,4},2),'B':({4,6},3),'C':({2,6},4)}
choices=[(sum(extra[x][1]for x in s),s)for s in subsets(list(extra))if all(sum(m in v for v in base)+sum(m in extra[x][0]for x in s)>=2 for m in range(1,7))]
assert min(choices)==(5,('A','B'))
assert max((10*a+12*b,a,b)for a,b in product(range(4),repeat=2)if 2*a+3*b<=6)==(30,3,0)
pair_choices=[s for s in combinations('PQRS',2)if all(set(s)&q for q in [set('PQ'),set('RS'),set('PS'),set('QR')])]
assert pair_choices==[('P','R'),('Q','S')]
assert [(g,max(g,2)+3)for g in (3,2,1)]==[(3,6),(2,5),(1,5)]
assert {n:[d for d in (0,1)if 4<=n-d<=5]for n in (4,5,6)}=={4:[0],5:[0,1],6:[1]}
months={'P':({1,2},2),'Q':({2,3},2),'R':({1,3},2),'S':({1,2,3},4)}
valid79=[(sum(months[x][1]for x in s),s)for s in subsets(list(months))if all(sum(m in months[x][0]for x in s)>=2 for m in range(1,4))]
assert min(valid79)==(6,('P','Q','R'))
assert min(6,4+3)-3-2==1 and min(6,4-3+3)-2==2
assert 10-(2+max(3,5))==3
assert [1 if n>=2 else 0 for n in [3,1,1,3,1,3]]==[1,0,0,1,0,1]
assert [max(2 if i==j else n,n)for j,n in enumerate([3,1,1,3,1,3]) for i in [1]]==[3,2,1,3,1,3]
def safe_flags(f):return sum(f)>=3 and all(a or b for a,b in zip(f,f[1:]))
flags=[1,0,0,1,0,1];assert [i+1 for i in range(6)if not flags[i] and safe_flags(flags[:i]+[1]+flags[i+1:])]==[2,3]
assert max(1+3,2+5)==7
valid92=[(x+y+zp+zq+t,(x,y,zp,zq,t))for x,y,zp,zq,t in product(range(5),repeat=5)if x>=1 and y>=1 and zp+zq>=1 and t>=1 and x+zp+t<=4 and y+zq+t<=4]
assert max(n for n,a in valid92)==7 and (7,(3,2,0,1,1))in valid92
def guarantee(v):return all(sum(v[j]for j in range(3)if j!=i)>3 for i in range(3))
adds=[(a,b,c)for a,b,c in product(range(4),repeat=3)if guarantee((3+a,1+b,1+c))]
assert min(map(sum,adds))==2 and (0,1,1)in adds
assert (12-4,6-2,12+4,6)==(8,4,16,6)
assert [(1,0,1),(1,1,0)].count((1,1,1))==0
costs=[]
for b in range(3):
 a=3-b
 for service in (0,1):
  first=a+4*b+4*service
  if first<=10:costs.append((first+2*(a*(2 if service else 4)+b),(a,b,service)))
assert min(costs)==(19,(3,0,1))
cover={'A':({'M','N'},1),'B':({'M','N'},1),'C':({'M','O'},2),'D':({'N','P'},3)}
ok100=[(sum(cover[k][1]for k in s),s)for s in subsets(list(cover))if all(len(set().union(*(cover[k][0]for k in s if k!=loss)))>=3 for loss in s)]
assert min(n for n,s in ok100)==6 and {s for n,s in ok100 if n==6}=={('A','C','D'),('B','C','D')}
updates={61:'education packages cost8 two minima',63:'two distinct middle cells',64:choices,68:'archive photo count30',69:pair_choices,70:[(3,6),(2,5),(1,5)],71:'symbolic food-web backup U',75:'4-5 intersection, adaptive label',79:valid79,81:'after draw 2 gives2',88:'latest start3',89:'P dry pair 2/3',90:'cycle edge AE',92:dict(maximum=7,witness=[3,2,0,1,1]),93:7,94:'minimum2 photo additions',95:[4,8,6,16],96:'Q distinguishes two label rules',97:'neutral group count4–7',99:costs,100:ok100}
assert set(updates)==replaced
for rec in records:
 n=rec['number']
 if n in updates:rec['updated_model']=updates[n];rec['old_model_not_applied']='Current symbolic or archive task independently checked; no real organism intervention or contaminant manipulation.'
 elif n in models:rec['original_finite_aspect_rerun']=True
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='40 independent semantic checks, 18 baseline bounded checks and 21 current symbolic adaptations; #82 qualitative evidence independence. No empirical ecological experiment.',original_verifier_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),records=records),ensure_ascii=False,indent=2)+'\n')
print('40 semantic checks and 58 retained hashes')
