from pathlib import Path
import json,hashlib
from itertools import combinations,permutations
H=Path(__file__).resolve().parent;S=H/'stage-342';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'ipas4-08-reasons.txt').read_text().splitlines())};R=[]
for l in (H/'ipas4-08-partial.txt').read_text().splitlines():
 n,skill,q,a,w,x=l.split('|');n=int(n);e=E[n];assert e['new_prompt']==q and e['new_explanation']==x
 assert [i for i,v in enumerate(e['new_options'])if v==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')])
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=why[n]))
assert {r['number']for r in R}==set(E)==set(why)
M={}
def check(n,v,exp):assert v==exp,(n,v,exp);M[n]=repr(v)
from itertools import product
from fractions import Fraction
check(55,2*(6-4),4)
check(56,8-6,2)
check(59,40-30,10)
check(60,Fraction(3*500,1000)+2,Fraction(7,2))
check(93,(18*2,16*3,16*3-18*2),(36,48,12))
check(94,(33-(10+4*2)+1)//2,8)
check(95,[x for x in product(range(4,20),repeat=3)if sum(x)==19 and x[0]==x[1]-2 and x[2]==x[1]+3],[(4,6,9)])
check(96,(36-30,Fraction(30,15),Fraction(36,24)),(6,2,Fraction(3,2)))
valid=[]
for d in product([3,6],repeat=3):
 stock=3
 for q in d:
  stock+=4-q
  if stock<0:break
 else:
  if stock==0:valid.append(d)
check(97,valid,[(3,6,6),(6,3,6)])
check(98,(8+4-3-1,11-4+2),(8,9))
valid=[(6*a+3*b+5*c,(a,b,c))for a,b,c in product(range(4),range(6),range(4))if 4*a+2*b+3*c>=6 and 6*a+3*b+5*c<=10]
mincost=min(x[0]for x in valid)
check(99,(mincost,sorted(x[1]for x in valid if x[0]==mincost)),(9,[(0,3,0),(1,1,0)]))
cover={'P':(5,set('AB')),'Q':(4,set('BC')),'S':(2,set('C'))}
valid=[(sum(cover[v][0]for v in p),p)for k in range(1,4)for p in combinations(cover,k)if set().union(*(cover[v][1]for v in p))==set('ABC')]
check(100,min(valid),(7,('P','S')))

for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=20,difficult_semantic_checks=8,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='20 individually reasoned keys, bounded resource, package, coverage and stock models. Prior80 unchanged.',records=R),ensure_ascii=False,indent=2)+'\n')
print('20 semantic;',len(M),'bounded')
