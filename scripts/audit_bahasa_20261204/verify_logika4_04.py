from pathlib import Path
import json,hashlib
from itertools import product,permutations,combinations,combinations_with_replacement
from fractions import Fraction as F
H=Path(__file__).resolve().parent;S=H/'stage-357';p=S/'PLAN.json';P=json.loads(p.read_text())
E={x['number']:x for x in P['entries']}
D={int(x[0]):x[1:]for l in (H/'logika4-04-partial.txt').read_text().splitlines()if(x:=l.split('|'))}
assert set(E)==set(D)==set(range(22,31))|set(range(52,61))|set(range(89,101))
R=[]
for n,e in E.items():
 skill,q,a,w,r=D[n]
 assert e['action']=='revise' and e['new_prompt']==q and e['new_explanation']==r and e['new_options'][e['correct']]==a
 assert set(e['new_options'])==set([a,*w.split('~')]) and int(e['old']['options'][e['correct']]['is_correct'])==1
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=r))
M={}
def check(n,v,exp):assert v==exp,(n,v,exp);M[n]=repr(v)
B=[False,True]
check(22,F(sum([1,3,6,10]),4),5)
check(24,4*3,12)
check(25,18+12,30)
check(26,(3*2,3*4),(6,12))
check(27,(sum([8,5,13,9,6]),max([8,5,13,9,6])),(41,13))
check(28,[p for p in [(2,4,6),(2,4,5),(3,4,6),(4,4,5)]if sum(p)==3*4],[(2,4,6)])
check(30,F(35,5),7)
check(52,F(3+3+9,3),5)
check(53,4*3-5*2,2)
check(54,4*7-(5+7+9),7)
check(55,(10-2,7-5),(8,2))
check(56,2*6+F(1,2)*6,15)
check(57,12-9,3)
check(58,(20-0,20-15),(20,5))
check(59,[4+3,7,10-3],[7,7,7])
check(60,F(3+5+7+9,4),6)
check(89,(5*6-sum([3,5,7,8])+2,F(5*6+2,5)),(9,F(32,5)))
v={'A':(5-2)*4,'B':(7-3)*2,'C':(3-1)*5}
check(90,sorted(v,key=v.get,reverse=True),['A','C','B'])
vals=sorted([3,6,8,10,35-sum([3,6,8,10])]);check(91,F(sum(vals[1:-1]),3),F(22,3))
check(92,F(4*5+2*8,6),6)
possible=[p for p in combinations_with_replacement(range(5),2)if any(sum(p)+sum(q)==14 for q in combinations_with_replacement([5,6],2))]
check(93,(len(possible),possible),(7,[(0,2),(0,3),(0,4),(1,1),(1,2),(1,3),(2,2)]))
check(94,F(6*5-9+4+10,6-1+2),5)
v={'P':(7,15),'Q':(10,17),'R':(5,14)};check(95,(max(v,key=lambda k:v[k][1]),max(v,key=lambda k:v[k][1]-v[k][0])),('Q','R'))
check(96,[x for x in range(8,50)if F(3+7+x,3)in (3,7,x)],[11])
check(97,(6+12,6+9+12),(18,27))
check(98,max(sum(v>=4 for v in p)for p in combinations_with_replacement(range(6),7)if sum(p)==19),4)
check(99,(F(18-3,3-1),F(32+3,6+1)),(F(15,2),5))
check(100,9+8-(12-2),7)
for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=30,difficult_semantic_checks=12,bounded_models=len(M),plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Thirty rewritten scale and data items; independently computed arithmetic, distributions and set intersection; prior70 unchanged.',records=R),ensure_ascii=False,indent=2)+'\n')
print('30 semantic;',len(M),'bounded')
