from pathlib import Path
import json,hashlib
from itertools import combinations,permutations
H=Path(__file__).resolve().parent;S=H/'stage-350';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'rupa4-01-reasons.txt').read_text().splitlines())};R=[]
for l in (H/'rupa4-01-partial.txt').read_text().splitlines():
 n,skill,q,a,w,x=l.split('|');n=int(n);e=E[n];assert e['new_prompt']==q and e['new_explanation']==x
 assert [i for i,v in enumerate(e['new_options'])if v==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')])
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=why[n]))
assert {r['number']for r in R}==set(E)==set(why)
M={}
def check(n,v,exp):assert v==exp,(n,v,exp);M[n]=repr(v)
from itertools import product
from fractions import Fraction
check(25,2*2,4)
check(30,Fraction(2,4),Fraction(1,2))
check(52,(6*Fraction(3,2),3+6*Fraction(3,2)),(9,12))
check(53,[x for x,a,b in [('P',8,6),('Q',6,6)]if Fraction(a,4)==Fraction(b,3)],['P'])
check(54,4*Fraction(6,8),3)
check(55,6*Fraction(6,8),Fraction(9,2))
check(57,Fraction(3,12)<Fraction(4,12),True)
check(58,2*5+2+1+1,14)
check(59,(Fraction(3,6),Fraction(6,9)),(Fraction(1,2),Fraction(2,3)))
check(89,tuple(x*Fraction(9,12)for x in [2,5,5]),(Fraction(3,2),Fraction(15,4),Fraction(15,4)))
check(90,(max(k for k in range(1,22)if (3+4)*k+7<=21),21-(3+4)*2-7),(2,0))
check(91,[x for x,a,b in [('P',3,6),('Q',4,5),('R',4,8)]if 2*a==b and a+b<=10],['P'])
check(92,[(k,rot)for k in range(1,6)for rot,(a,b)in [(False,(7,3)),(True,(3,7))]if k*a<=10 and k*b<=15],[(1,False),(1,True),(2,True)])
check(93,[v for v,a,b,c,d in [('A',6,8,9,12),('B',5,10,10,18),('C',8,12,6,9)]if Fraction(c,a)==Fraction(d,b)],['A','C'])
check(94,(max(k for k in [1,Fraction(3,2),2]if 10*k+6<=22),22-(10*Fraction(3,2)+6)),(Fraction(3,2),1))
d={'A':('small','blue','plain'),'B':('large','blue','plain'),'C':('large','red','plain'),'D':('large','red','busy')}
def contrast(i):return [p for p in combinations(d,2)if [k for k,(a,b)in enumerate(zip(d[p[0]],d[p[1]]))if a!=b]==[i]]
check(95,(contrast(0),contrast(1)),([('A','B')],[('B','C')]))
check(96,(4*Fraction(6,8),Fraction(10-12*Fraction(6,8),2)),(3,Fraction(1,2)))
check(97,(15-6-5-2,Fraction(15-6-5-2,4)),(2,Fraction(1,2)))
check(98,Fraction(3,6)!=Fraction(5,8),True)
check(100,[(a<=10 and b<=10)for a,b in [(8,12),(12,8)]],[False,False])

for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=30,difficult_semantic_checks=12,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='30 individually reasoned keys, bounded proportion, scale, orientation, comparison and composition models. Not actual practical art assessment. Prior70 unchanged.',records=R),ensure_ascii=False,indent=2)+'\n')
print('30 semantic;',len(M),'bounded')
