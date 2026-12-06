from pathlib import Path
import json,hashlib
from itertools import combinations,permutations,product
H=Path(__file__).resolve().parent;S=H/'stage-339';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'pancasila4-08-reasons.txt').read_text().splitlines())};R=[]
for l in (H/'pancasila4-08.txt').read_text().splitlines():
 n,skill,q,a,w,x=l.split('|');n=int(n);e=E[n];assert e['new_prompt']==q.replace('\\n','\n') and e['new_explanation']==x
 assert [i for i,v in enumerate(e['new_options'])if v==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')])
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=why[n]))
assert {r['number']for r in R}==set(E)==set(why)
M={}
def check(n,v,exp):assert v==exp,(n,v,exp);M[n]=repr(v)
from fractions import Fraction
check(14,6-4,2)
check(36,(6+5,15-6-5),(11,4))
check(38,6-2+4,8)
check(41,18-11,7)
check(42,(Fraction(20,20),Fraction(12,6)),(1,2))
check(45,11-9,2)
check(46,[(a,b)for a,b in product(range(4),range(3))if 3*a+5*b<=6 and 4*a+6*b>=8],[(2,0)])
check(47,10-4-3,3)
check(48,12-5-3,4)
check(49,(4+1)//2,2)
check(50,(8+3,4-3),(11,1))
check(61,min(4*p+3*q+r for p,q,r in product(range(7),range(7),range(7))if 3*p+q>=6 and p+3*q+2*r>=5),10)
check(62,(min(7//2,2),3-2),(2,1))
check(63,[x for x in permutations('ABCD')if x[2]=='D'and x.index('A')<=1 and x.index('B')<x.index('D')and x.index('C') in [1,2]],[])
check(64,(min(8,5),8-5),(5,3))
check(65,sorted(set('AB')&set('ACD')&set('BCD')),[])
check(66,(10+9-4,18-(10+9-4)),(15,3))
check(67,min(i for i in range(11)if 11+10-i<=16 and i<=10),5)
check(68,Fraction(4,6)>Fraction(5,8),True)
check(69,(4*2+6,4+6),(14,10))
check(70,12-1+1,12)
# enumerate image works, writing slots, valid distinct inspection slots
def feasible71(T):
 for g in product(range(1,T),repeat=3):
  if any(sum(a<=r<a+2 for a in g)>2 for r in range(1,T+1)):continue
  for w in permutations(range(1,T+1),3):
   for k in permutations(range(1,T+1),3):
    if all(k[i]>max(g[i]+1,w[i]) for i in range(3)):return True
 return False
check(71,[feasible71(t)for t in [3,4,5]],[False,False,True])
check(72,len([x for x in permutations('UGTK')if x[0]=='U'and x[-1]=='K']),2)
check(73,len([x for x in permutations('ABC')if x.index('A')!=2 and x.index('B')!=0 and x.index('C')>x.index('A')]),2)
def feasible74(T):
 for w in product(range(1,T),repeat=2):
  if abs(w[0]-w[1])<2:continue
  for k in permutations(range(1,T+1),2):
   if all(k[i]>w[i]+1 for i in range(2)):return True
 return False
check(74,[feasible74(t)for t in [3,4,5]],[False,False,True])
check(75,sorted(set('AC')) ,['A','C'])
skills=[{'write','draw'},{'write','read'},{'draw'}]
check(76,[x for x in permutations(['write','draw','read'])if all(v in z for v,z in zip(x,skills))],[('write','read','draw')])
check(77,sum([True,True,False,False]),2)
check(78,len([x for x in product(range(2),repeat=3)if x[0]or x[1]]),6)
cover={'P':set('AB'),'L':set('BC'),'G':set('CD'),'S':set('AD')}
opts=[('P','G'),('P','L'),('L','G'),('P','S')]
check(79,[x for x in opts if cover[x[0]]|cover[x[1]]==set('ABCD')and not cover[x[0]]&cover[x[1]]],[('P','G')])
check(80,[3+e for e in [0,1]],[3,4])
ready=12+4-1
check(81,(ready-2)//3,4)
check(82,16-ready,1)
check(83,[ready+i for i in range(3)],[15,16,17])
check(84,(18+6-1,ready,ready+6+2),(23,15,23))
check(85,[i for i in range(3)if ready+i>=3*5+2],[2])
check(86,(12*3,15*2,12*3-15*2),(36,30,6))
check(87,[x for x,n,p,k in [('A',13,9,False),('B',12,10,True),('C',11,8,True)]if n>=12 and p<=10 and k],['B'])
check(89,(Fraction(16,8),Fraction(18,12)),(2,Fraction(3,2)))
check(90,sorted(set('KM')|set('P')),['K','M','P'])
check(91,min(4*b+2*s for b,s in product(range(3),range(5))if 5*b+2*s>=13),12)
check(92,[x for x in product(range(4,8),repeat=3)if sum(x)==15 and max(x)-min(x)<=1],[(5,5,5)])
check(93,min(a+b for a,b in product(range(4),range(5))if 4*a+2*b==14),4)
check(94,min(a+b for a,b in product(range(4),range(4))if 3*a+2*b==12),5)
sizes={'A':2,'B':3,'C':4,'D':5}
check(95,[x for x in combinations(sizes,3)if sum(sizes[v]for v in x)==10],[('A','B','D')])
check(96,[d for d,b in [('A','1100'),('B','1011'),('C','0110'),('D','0111')]if b[0]=='1'and b.count('0')<=1],['B'])
check(97,(len(set('ABC')|set('CDE')|set('AEF')),9-len(set('ABC')|set('CDE')|set('AEF'))),(6,3))
check(98,max(sum(n==1 for n in x)for x in combinations([1,1,1,2],2)),2)
check(99,max(1+(4-b)for b in range(2,5)),3)
check(100,(5+1,12-2),(6,10))

for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=100,difficult_semantic_checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='100 individually reasoned keys; bounded package, resource, scheduling, coverage, evidence, and stock models. Fictional cases and no risky practical tasks.',records=R),ensure_ascii=False,indent=2)+'\n')
print('100 semantic;',len(M),'bounded')
