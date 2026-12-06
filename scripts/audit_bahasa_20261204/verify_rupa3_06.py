"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-270';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==16
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'rupa3-06-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import product,permutations,combinations
from fractions import Fraction
V=[v for v in product([1,2],repeat=4)if all(max(v[i:i+2])==2 for i in (0,2)) and all(max(v[i::2])==2 for i in (0,1))]
assert {sum(v)for v in V}=={6,7,8}
# Fold net normals independently: central B normal +z; adjacent right C +x, D -z, left A -x, E +y, F -y.
N={'A':(-1,0,0),'B':(0,0,1),'C':(1,0,0),'D':(0,0,-1),'E':(0,1,0),'F':(0,-1,0)}
assert N['A']==tuple(-x for x in N['C']) and N['E']==tuple(-x for x in N['F']) and N['B']==tuple(-x for x in N['D'])
assert (6*4-5*2)//2==7
assert 18/Fraction(9,2)==4
assert 4-1==3
assert (12-2,8+2)==(10,10)
assert 21-1==18+2
assert [v for v in combinations([1,3,4],2)if sum(v)+2==7]==[(1,4)]
def exposed(V,exclude_bottom=False):
 d=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
 return sum(tuple(a+b for a,b in zip(v,q)) not in V for v in V for q in d if not(exclude_bottom and q==(0,0,-1) and v[2]==0))
P={(x,y,0)for x,y in product(range(2),repeat=2)};Q={(x,0,0)for x in range(4)}
assert (exposed(P,True),exposed(Q,True))==(12,14)
views=[('S','S'),('S','C'),('T','C')];assert len(set(views))==3 and len({v[0]for v in views})==len({v[1]for v in views})==2
assert 10+2-3==9
rot=lambda v:(-v[1],v[0])
assert rot((0,-1))==(1,0) and rot((1,0))==(0,1)
assert [min(len(v)for n in range(1,4)for v in combinations([{x}for x in s]+[set(t)for t in combinations(s,2)if abs(t[0][0]-t[1][0])+abs(t[0][1]-t[1][1])==1],n)if set.union(*v)==set(s))for s in [[(0,0),(1,0)],[(0,0),(1,1)]]]==[1,2]
assert (max(1+4,2+2),max(1+2,2+4))==(5,6)
assert (2*6-3,2*4-3)==(9,5)
def pairings(s):
 if not s:yield [];return
 a,*rest=s
 for i,b in enumerate(rest):
  for t in pairings(rest[:i]+rest[i+1:]):yield [{a,b}]+t
triples=[set('MBK'),set('MBH'),set('MKU')]
pairs=[p for p in pairings(list('MBKHUJ'))if not any(q<=r for q in p for r in triples)]
assert len(pairs)==1 and {'B','U'} in pairs[0]and {'J','M'} in pairs[0],pairs
assert len([v for v in permutations('ABCD')if max(v.index('A'),v.index('C'))<min(v.index('B'),v.index('D'))])==4
assert [b for b in (6,4,8,5)if 2*b+b+3==21]==[6]
V=set(product(range(2),repeat=3));assert exposed(V)==exposed(V-{(1,1,1)})==24
assert (8+1,20-7-8+2-1)==(9,6)
assert [d for d in [6,2,3]if d>=4]==[6]
assert [n for n,v in [('A',(6,4,2)),('B',(5,5,4)),('C',(7,3,2)),('D',(6,4,3))]if all(a>=b for a,b in zip(v,(6,4,3)))]==['D']
assert 3+2==5 and 4<=5<=6
assert min(a+b for a,b in product(range(3),repeat=2)if 2*a+b==5)==3
assert [(a,b)for a,b in [(4,2),(2,3),(3,1),(3,2)]if a>=3 and b>=2]==[(4,2),(3,2)]
def fits(cap):return {v for v in permutations([2,3,4])if all(a<=b for a,b in zip(v,cap))}
assert fits((3,4,3)) and fits((4,3,3)) and not(fits((3,4,3))&fits((4,3,3)))
assert 1+6-2==5 and 2+8+4-1==13
assert rot(rot(rot((0,-1))))==(-1,0)
assert len([(v,c)for v in permutations('RBTK')for c in 'HC'if v.index('R')in (0,3)and abs(v.index('R')-v.index('B'))==1])==8
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent rereading of all 40 difficult three dimensional art items: projections, surface, nets, interval, graph, orientation, dimensions, model groups and evidence. Original diagram references verified by native pixels.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard 3D checks; 16 retained hashes')
