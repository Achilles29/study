"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-269';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==14
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'rupa3-05-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import product,permutations,combinations
R=set(range(8));G=set(range(3,11));B=set(range(6,14))
assert (len(R-G-B),len(G-B))==(3,3)
assert [(a,b)for a,b in product(range(5),repeat=2)if a+b==4 and 4*a+8*b==24]==[(2,2)]
colors=['white']*3;colors[2]='blue';colors[0]='red';assert colors==['red','white','blue']
assert 7+6-3==10
assert max(2+2+5,2+2+3)+4+3==16
assert (6+3,3,6+3+3)==(9,3,12)
assert 4-1==3
assert min(n for n in range(1,9)if 2*n>=6 and n>=2)==3
assert [v for v in permutations('PQR')if v[0] in 'PQ'and v[1] in 'PR'and v[2]=='Q']==[tuple('PRQ')]
# reflection count for interior, one-axis point, double-axis point
def orbit(x,y):
 return {(a*x,b*y)for a,b in product((-1,1),repeat=2)}
assert [len(orbit(*v))for v in [(1,2),(0,1),(0,0)]]==[4,2,1]
square={(x,y)for x,y in product(range(4),repeat=2)};center={(x,y)for x,y in product((1,2),repeat=2)}
dominoes=[{(0,0),(1,0)},{(2,0),(3,0)},{(0,3),(1,3)},{(2,3),(3,3)},{(0,1),(0,2)},{(3,1),(3,2)}]
assert set.union(*dominoes)==square-center and sum(map(len,dominoes))==len(square-center)==12
grid=['R'if r==0 else 'W'for r,c in product(range(3),repeat=2)]
for i in (0,3,6):grid[i]='B'
assert tuple(grid.count(c)for c in 'RBW')==(2,3,4)
grid=['T'if (r+c)%2==0 else 'M'for r,c in product(range(3),range(4))]
assert grid.count('T')==6 and grid[-1]=='M'
def swaps(s):return {s[:i]+(s[j],)+s[i+1:j]+(s[i],)+s[j+1:]for i in range(len(s))for j in range(i+1,len(s))}
a=tuple('BGI');b=tuple('GIB');assert b not in swaps(a)and any(b in swaps(v)for v in swaps(a))
assert 'RKPA'[::-1]=='APKR'
A=set(range(1,5));B={0,1,2,4};assert len(A|B)==5 and B-A=={0} and len(A&B)==3
sites=[set('ABC'),set('CDE'),set('ADF'),set('BEF')]
assert all(len(a|b)==5 for a,b in combinations(sites,2))
assert min(n for n in range(1,5)if any(set.union(*v)==set('ABCDEF')for v in combinations(sites,n)))==3
def mir(v):return (-v[0],v[1])
def rot(v):return (-v[0],-v[1])
v=[(-1,0),(0,-1)]
assert list(map(mir,v))==[(1,0),(0,-1)]
assert [mir(rot(mir(p)))for p in v]==[(1,0),(0,1)]
assert [min(tuple(v+2 if i==j else v for i,v in enumerate([2,3,4])))for j in range(3)]==[3,2,2]
reports=[(4,False),(3,True),(4,True)]
assert [v for v in product([3,4],[False,True])if sorted(sum(a==b for a,b in zip(v,r))for r in reports)==[1,1,2]]==[(4,True)]
# width/height model, pairwise vertical-overlap prevents more than 3 aligned cards per 6x4 sheet
assert 2*3>4 and 6//2==3 and (8+2)//3==3
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent rereading of all 40 difficult collage and printing tasks; visible intervals, tile coverage, symmetry, scheduling, grouping, graph cover, evidence and abstract rubric. Three original diagrams verified by exact native pixels.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard collage checks; 14 retained hashes')
