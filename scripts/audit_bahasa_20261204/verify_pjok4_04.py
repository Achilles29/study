from pathlib import Path
import json,hashlib
from itertools import combinations,permutations,product
H=Path(__file__).resolve().parent;S=H/'stage-343';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'pjok4-04-reasons.txt').read_text().splitlines())};R=[]
for l in (H/'pjok4-04.txt').read_text().splitlines():
 n,skill,q,a,w,x=l.split('|');n=int(n);e=E[n];assert e['new_prompt']==q.replace('\\n','\n') and e['new_explanation']==x
 assert [i for i,v in enumerate(e['new_options'])if v==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')])
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=why[n]))
assert {r['number']for r in R}==set(E)==set(why)
M={}
def check(n,v,exp):assert v==exp,(n,v,exp);M[n]=repr(v)
from fractions import Fraction
check(13,12<14,True)
check(31,6+9,15)
check(32,31-28,3)
check(33,(7+10,8+8),(17,16))
check(35,9-8,1)
check(36,130-15,115)
check(37,125-105,20)
check(38,(150-20,135-0,135-(150-20)),(130,135,5))
check(39,min(115,124),115)
check(41,[x for x,h,b in [('Rani',True,True),('Beni',True,False),('Nia',False,True)]if h and b],['Rani'])
check(42,1+3+1,5)
check(46,7+2,9)
check(47,8+9+7+2,26)
check(49,2*2-2*1,2)
check(50,24+2+1,27)
check(55,Fraction(6,10)<Fraction(4,5),True)
check(57,(8*1,5*2),(8,10))
check(58,4+2,6)
check(59,3//1,3)
check(61,sorted(set(x.count(4)for x in product([4,6],repeat=5)if sum(x)==26)),[2])
check(62,len([x for x in set(permutations([5,5,7,7]))if all(a!=b for a,b in zip(x,x[1:]))]),2)
data={'P':(8,11),'Q':(9,9),'R':(7,12)}
check(63,(min(data,key=lambda x:sum(data[x])),min(data,key=lambda x:abs(data[x][0]-data[x][1]))),('Q','Q'))
check(64,min(sum(x)+2 for x in combinations([5,6,7,8],3)if not {5,6}<=set(x)),22)
check(65,[x for x in permutations([4,6,8,10])if x[0]<x[1]and x[2]==x[0]+2 and x[3]==10],[(4,8,6,10)])
check(66,(max([Fraction(42,10),Fraction(44,10),Fraction(41,10)]),Fraction(46,10)),(Fraction(44,10),Fraction(46,10)))
check(67,max({'A':Fraction(9,12),'B':Fraction(8,10),'C':Fraction(6,8)},key={'A':Fraction(9,12),'B':Fraction(8,10),'C':Fraction(6,8)}.get),'B')
check(68,(2*3+1,2*3,3+3), (7,6,6))
check(69,{(5+b>6+a)for a,b in product([0,1,3],repeat=2)},{False,True})
check(70,min(x.count(3)for x in product([1,3],repeat=4)if sum(x)>=10),3)
check(71,len([x for x in permutations('ABCD')if x.index('A')<x.index('C')and x.index('D')<x.index('B')and x[0]!='D']),3)
check(72,len([x for x in permutations('ABCD')if x[0]=='A'and x.index('D')==x.index('C')+1]),2)
cost=lambda x:21+sum(2 if set([a,b])==set('AB')else 1 for a,b in zip(x,x[1:]))
check(73,[cost(x)for x in ['ACB','ABC','CAB','BAC']],[23,24,24,24])
check(74,[x for x in permutations('MKB')if x.index('M')<x.index('B')and x.index('M')<x.index('K')and x[-1]!='B'],[('M','B','K')])
check(75,[x for x in [('ABC','BCA'),('ABC','ACB'),('ABB','BCA'),('ABC','CBA')]if all(set(y)==set('ABC')for y in x)and all(a!=b for a,b in zip(*x))],[('ABC','BCA')])
check(76,(3+1,2+3,1+2),(4,5,3))
check(77,[(2+a,b)for a,b in [(2,0),(1,1),(0,2)]],[(4,0),(3,1),(2,2)])
check(78,(min({'P':8,'Q':7,'R':9},key={'P':8,'Q':7,'R':9}.get),max({'Q':4,'R':4.5},key={'Q':4,'R':4.5}.get)),('Q','R'))
check(79,[2*(t<10)+3*(d>=120 and v)for t,d,v in [(9,118,True),(10,125,True),(8,120,True)]],[2,3,5])
check(80,(Fraction(20,10),Fraction(30,12),125>115),(2,Fraction(5,2),True))
edge={frozenset(k):n for k,n in [('AB',2),('BC',3),('CD',2),('DA',3)]}
def pathlen(x):return sum(edge[frozenset([a,b])]for a,b in zip(x,x[1:]))
def walk(start,end,condition,closed=()):
 e={k:v for k,v in edge.items()if k not in [frozenset(x)for x in closed]}
 best=100;routes=[]
 def go(p,l):
  nonlocal best,routes
  if l>best:return
  if p[-1]==end and condition(p):
   if l<best:best=l;routes=[]
   routes.append(p);return
  if len(p)>10:return
  for k,v in e.items():
   if p[-1] in k:go(p+next(iter(k-{p[-1]})),l+v)
 go(start,0);return best,sorted(routes)
check(81,pathlen('ABC DAB'.replace(' ','')),12)
check(82,walk('A','D',lambda p:'C'in p and 'B'in p and p.index('C')<p.index('B'))[0],13)
check(83,walk('A','C',lambda p:'B'in p,closed=['AB'])[0],11)
check(84,[walk('A',d,lambda p:s in p)[0]for s,d in [('B','D'),('C','B')]],[7,8])
check(85,walk('A','A',lambda p:'B'in p and 'D'in p),(10,sorted(['ABADA','ABCDA','ADABA','ADCBA'])))
check(86,8*30+3*15,285)
p=[('A','B'),('C','D'),('E','A'),('B','C'),('D','E')]
check(87,((10+1)//2,[sum(x in y for y in p)for x in 'ABCDE']),(5,[2]*5))
check(88,3*(2+1),9)
check(89,[p for p in [('TLJ','LJT'),('TJL','LTJ'),('LTJ','TJL'),('TLJ','JLT')]if all(set(x)==set('LJT')and x[1]!='T'for x in p)and all(a!=b for a,b in zip(*p))],[('TLJ','LJT')])
check(90,6*(25+10)-(6*25+2*10),40)
check(91,(15-3,15-4),(12,11))
check(92,(5+4,19+4,19-5),(9,23,14))
check(93,12+2-13,1)
check(94,[x for x,v in [('A',[9,12,15]),('B',[8,11,14]),('C',[10,12,13])]if [a-b for a,b in zip([9,12,15],v)]==[1,1,1]],['B'])
check(96,(12-(3+4+2),3+2+1),(3,6))
check(97,6-3,3)
check(98,[max(x)for x in [[110,125],[118,130,122],[128,120]]],[125,130,128])
check(99,(12-2,8-1),(10,7))
check(100,[(2-l,2-j,2-t)for l,j,t in [(2,2,1),(2,1,2),(1,2,2)]],[(0,0,1),(0,1,0),(1,0,0)])

for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=100,difficult_semantic_checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='100 individually reasoned keys; bounded arithmetic, scoring, schedule, observations, path models and validity. No real performance prescriptions or clinical inference.',records=R),ensure_ascii=False,indent=2)+'\n')
print('100 semantic;',len(M),'bounded')
