"""Manual independent semantic key reference for difficult social studies applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-316';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==42
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'koding3-04-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
























from itertools import product,permutations
from collections import Counter
M={}
def check(n,actual,expected):assert actual==expected,(n,actual,expected);M[n]=repr(actual)
a,b=3,5;a=a+b;b=a-b;a=a-b;check(61,(a,b),(5,3))
score,chance,sign=0,2,0
for c in 'AABAAABA':
 if c=='A':
  score+=2
  if score==4:sign+=1;score=0
 else:chance-=1
 if chance==0:break
check(62,(score,chance,sign),(2,0,2))
p=q=4
if p<6:p+=3
if p>6:p-=2
if q<6:q+=3
elif q>6:q-=2
check(63,(p,q),(5,7))
x=1;count=0;history=[]
for _ in range(7):
 x+=2
 if x>=6:x=0;count+=1
 history.append(x)
check(64,(x,count,history),(2,2,[3,5,0,2,4,0,2]))
def trace(x,ops):
 r=[x]
 for o in ops:
  x+=o;r.append(x)
 return r
check(65,[j for j,o in enumerate([(5,-3,2,-1),(5,2,-3,-1),(-3,5,2,-1),(2,-1,-3,5)])if (r:=trace(2,o))[-1]==5 and max(r)==7 and min(r)>=0],[0])
check(66,[(g,r)for g,r in product(range(1,5),repeat=2)if 9-g+r==6 and 3+g-r==6],[(4,1)])
a,b=7,5;a-=3;b+=3;a+=2;b-=2;aa,bb=7,5;aa-=3;aa+=2;bb-=2
check(67,((a,b),(aa,bb),b-bb),((6,6),(6,3),3))
def spin(x,seq,reset=1,mod=4):
 r=[]
 for o in seq:
  x=(x+1)%mod if o=='L' else reset;r.append(x)
 return r
hist=[spin(x,'LRLLL')for x in range(4)];check(68,[i+1 for i in range(5)if all(r[i]==3 for r in hist)],[4])
check(69,(min(9+4,10)-4,min(9-4+4,10)),(6,9))
check(70,[(x,3*x,4*x)for x in range(1,5)if 4*x-3*x==3],[(3,9,12)])
f=lambda x:max(x-4,0)+3
check(71,[x for x in range(11)if f(f(x))==6],[8])
r=[2,4,1,3];check(72,(sum(r),r[-1],max(r)),(10,3,4))
a,b,c=2,5,7;a=b;b=c;c=a;p=(a,b,c);a,b,c=2,5,7;t=a;a=b;b=c;c=t;q=(a,b,c)
check(73,(p,q),((5,7,5),(5,7,2)))
check(74,[(x,2*(2*x+1)+1)for x in range(32)if 2*(2*(2*x+1)+1)+1==31],[(3,15)])
r,s='A','B'
for _ in range(3):r+=s;s+='B'
check(75,(len(r),len(s)),(7,4))
on=False;points=signs=0
for _ in range(7):
 on=not on;points+=2 if on else 1
 if points>=5:points=0;signs+=1
check(76,(on,points,signs),(True,0,2))
check(77,[x for x in range(1,7)if (4 if 2*x>=8 else 2*x)+2==6],[2,4,5,6])
s=[7,7,4,7];check(78,(1+sum(a!=b for a,b in zip(s,s[1:])),len(set(s))),(3,2))
check(79,[x for x in range(9)if min(x+3,7)==7],[4,5,6,7,8])
check(80,[x for x in range(9)if 2*min(x+2,7)==min(2*x+4,15)],[0,1,2,3,4,5])
a=5;b=1
for _ in range(3):a-=1;b+=2
check(81,(a,b),(2,7))
check(82,(5,sum(i%2==0 for i in range(1,6)),sum(i%2==0 for i in range(5))),(5,2,3))
ready=True;signs=0
for score in [5,6,2,5,7]:
 if score>=5 and ready:signs+=1;ready=False
 if score<3:ready=True
check(83,(signs,ready),(2,False))
copies=[4,4];board=4
for c in copies:board=c+1
check(84,(board,6-board),(5,1))
a,b=3,7;c=0
for _ in range(4):
 if a<b:a+=1;b-=1;c+=1
check(85,(a,b,c),(5,5,2))
def run(x,seq):
 for o in seq:x=4 if o=='S'else x+int(o)
 return x
check(86,sorted({run(3,o)for o in permutations('23S')}),[4,6,7,9])
check(87,[(a,b)for a,b in product(range(10),repeat=2)if a+b==9 and a>=2 and a-2==2*(b+2)],[(8,1)])
def penalty(seq):
 x=2
 for c in seq:x=x+3 if c=='B'else max(0,x-2)
 return x
opts=[(penalty(o),''.join(o))for o in set(permutations('PPB'))]
check(88,max(opts),(3,'PPB'))
check(89,[s for s in ['L','RL','RLL','LR']if all(spin(x,s,0,3)[-1]==1 for x in range(3))],['RL'])
s=1;q=0
for _ in range(5):
 s+=3
 if s>=7:s-=7;q+=1
check(90,(s,q),(2,2))
n,c=3,0
while c<n:n-=1;c+=1
check(91,((0,3),(n,c)),((0,3),(1,2)))
# All three reads 4,6,4 require change in both disjoint intervals; witness two and three.
check(92,[sum(a!=b for a,b in zip(s,s[1:]))for s in [[4,6,4],[4,5,6,4]]],[2,3])
x=2;cards=[]
for _ in range(2):cards.append(x);x+=1
check(93,(sum(cards),2*x),(5,8))
real=[3,4,5];rec=real.copy();rec[0],rec[1]=rec[1],rec[0];real[0]+=1;real[2]-=1;rec[2]-=1
check(94,(real,rec),([4,4,4],[4,3,4]))
sol=[(b+c,b,c)for b,c in product(range(5),repeat=2)if 1+3*b+2*c==9 and 10-3*b>=4 and 8-2*c>=4]
check(95,min(sol),(3,2,1))
check(96,[(a,b)for a,b in product(range(6),repeat=2)if a+b==5 and 6+3*a-b==13],[(3,2)])
def hist97(o):
 x=3;r=[x]
 for c in o:x=5 if c=='S'else x+int(c);r.append(x)
 return r[-1],max(r)
check(97,[o for o in [('-2','4','S'),('S','4','-2'),('4','S','-2'),('4','-2','S')]if hist97(o)==(5,7)],[('4','-2','S')])
run=maxrun=total=0
for c in 'BBGBBBGB':
 if c=='B':run+=1;maxrun=max(run,maxrun);total+=1
 else:run=0
check(98,(run,maxrun,total),(1,3,6))
a=b=c=d=1
for _ in range(3):a=a+b;b=a+b;c,d=c+d,c
check(99,((a,b),(c,d)),((13,21),(5,3)))
def execute(seq,x):
 for c in seq:x=0 if c=='Z' else x+1 if c=='A'else x*2
 return x
sol=[(n,''.join(s))for n in range(1,5)for s in product('ZAM',repeat=n)if all(execute(s,x)==4 for x in range(4))]
check(100,(min(n for n,s in sol),(4,'ZAMM')in sol),(4,True))
assert len(M)==40
for rec in records:rec['bounded_model_result']=M[rec['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='40 independent semantic checks and 40 finite paper counter, sequence and arithmetic checks; no empirical difficulty calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 semantic and bounded checks; 42 retained hashes')
