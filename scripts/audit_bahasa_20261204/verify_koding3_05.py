"""Manual independent semantic key reference for difficult social studies applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-317';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==37
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'koding3-05-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
























from itertools import combinations,permutations,product,accumulate
from collections import deque
M={}
def check(n,actual,expected):assert actual==expected,(n,actual,expected);M[n]=repr(actual)
check(61,[(start,skip)for start,skip in product([0,1],repeat=2)if all(start+max(x-skip,0)==x for x in range(6))],[(0,0)])
fail=[{1,2},{2,3},{3,4},{4,5}]
check(62,[p for p in [(1,3),(2,3),(2,4),(3,5)]if all(set(p)&x for x in fail)],[(2,4)])
check(63,next(n for n in range(5)if len({n+1,n+2,2*n,n})==4),3)
D=[(0,1),(1,0),(0,-1),(-1,0)]
def trace(s):
 x=y=f=0;r=[(x,y,f)]
 for c in s:
  if c=='K':f=(f+1)%4
  elif c=='L':f=(f-1)%4
  else:dx,dy=D[f];x+=dx;y+=dy
  r.append((x,y,f))
 return r
target=[''.join(s)for s in set(permutations('MMMMKK'))if trace(s)[-1]==(2,2,2)]
def swapdist(s,t):
 q=deque([(s,0)]);seen={s}
 while q:
  u,d=q.popleft()
  if u==t:return d
  for i in range(len(u)-1):
   v=u[:i]+u[i+1]+u[i]+u[i+2:]
   if v not in seen:seen.add(v);q.append((v,d+1))
check(64,(target,swapdist('MKMKMM',target[0])),(['MMKMMK'],3))
seq=[0,1,1,2,4,5];check(65,[i+1 for i,(a,b)in enumerate(zip(seq,seq[1:]))if b-a!=1],[2,4])
def outcomes(n,f):return (n%2==0,f=='E',n==2)
pairs=[((4,'N'),(3,'E')),((4,'E'),(6,'E')),((3,'N'),(5,'N')),((2,'E'),(2,'N'))]
check(66,[i for i,(a,b)in enumerate(pairs)if len(set(zip(outcomes(*a),outcomes(*b))))==3],[0])
check(67,(3*2,3*2*2),(6,12))
data=[(3,3,0),(2,4,0),(3,0,3)];check(68,[i+1 for i in range(3)if len({x[i]for x in data})==3],[2])
c=0
for t in 'BBR':c=c+1 if t=='B'else 0
check(69,(c,'BBR'.count('B')),(0,2))
target=lambda n:min(n+2,6);p=lambda n:min(n,6)+2;q=lambda n:min(n+2,7)
check(70,next((n,p(n),q(n),target(n))for n in range(9)if p(n)!=target(n)and q(n)!=target(n)),(5,7,7,6))
def binary(a,b):
 if a==b:return 0
 return 1+min(max(binary(a,k),binary(k+1,b))for k in range(a,b))
check(71,binary(1,8),3)
data=list(map(lambda s:list(accumulate(s)),[(1,0,2,1),(1,1,0,2),(1,0,1,2)]))
check(72,[p for p in [(2,3),(1,2),(1,4),(3,4)]if len({tuple(r[i-1]for i in p)for r in data})==3],[(2,3)])
g=lambda n:n%2==0 and n<5
opts=[lambda n:n%2==0,lambda n:n<4,lambda n:n%2==0 or n<5,lambda n:n>2 and n%2==0]
check(73,[i for i,f in enumerate(opts)if all(f(n)==g(n)for n in range(6))],[0])
exp=[1,2,3];check(74,([i for i,(a,b)in enumerate(zip([0,2,3],exp))if a!=b],[i for i,(a,b)in enumerate(zip([1,2,2],exp))if a!=b]),([0],[2]))
check(75,(2*1+1*2,2*2+1*1),(4,5))
check(76,([n for n in range(4)if (n>=2)!=(n==3)],[n for n in range(4)if (n>=2)!=(n>=1)]),([2],[1]))
check(77,([2*i for i in range(3)],[2*(i+1)for i in range(3)],6),([0,2,4],[2,4,6],6))
check(78,set(product(range(3),'AB'))-{(0,'A'),(1,'A'),(2,'B'),(1,'B')},{(2,'A'),(0,'B')})
check(79,[(a,b,c)for a,b,c in product(range(6),repeat=3)if a==b+1 and b==c and a+b+c==5],[])
check(80,(3*2,2*3,(3,2)==(2,3)),(6,6,False))
def lamps(seq):
 state=[0]*4
 for n in seq:state[n-1]^=1
 return state
s=[1,2,2,4];check(81,[(i+1,x)for i in range(4)for x in range(1,5)if lamps(s[:i]+[x]+s[i+1:])==[1]*4],[(2,3),(3,3)])
check(82,([n for n in range(20)if 3*n==2*n+2],2*4+2),([2],10))
data=['MMM','MBB','BMB','BBM'];check(83,[len({tuple(s[i]for i in ix)for s in data})for ix in combinations(range(3),2)],[4,4,4])
old={'M','B'};new=['B','H'];check(84,(len(set(new)-old),len(set(new))),(1,2))
def copy(seq,values):
 a=list(values)
 for f,t in seq:a[t]=a[f]
 return tuple(a)
opts=list(permutations([(0,1),(1,2),(2,3)]));check(85,[s for s in opts if copy(s,['A','B','C',''])==('A','A','B','C')],[((2,3),(1,2),(0,1))])
# Bounded paper-record copying search, not system memory.
q=deque([((1,2,3,0),0)]);seen={(1,2,3,0)}
while q:
 v,n=q.popleft()
 if v[:3]==(2,3,1):break
 for i,j in permutations(range(4),2):
  w=copy([(i,j)],v)
  if w not in seen:seen.add(w);q.append((w,n+1))
check(86,(n,copy([(0,3),(1,0),(2,1),(3,2)],(1,2,3,0))[:3]),(4,(2,3,1)))
a=[('A',2),('B',1),('C',1),('D',3)];choice=a[0]
for x in a[1:]:
 if x[1]<choice[1]:choice=x
check(87,choice,('B',1))
s='BBRRR';v=0;i=0
for c in s:
 i+=1;v+=c=='B'
 if v==2:break
check(88,(i,3 if v==2 else v,s.count('B')),(2,3,2))
fail=[{1,2},{2,3},{3,4}];cost={1:1,2:4,3:2,4:3};check(89,min((sum(cost[x]for x in p),p)for r in range(1,5)for p in combinations(cost,r)if all(set(p)&x for x in fail)),(3,(1,3)))
check(90,(max([3,4,5,3]),[3,4,5,3][-1]),(5,3))
check(91,(len(set([7,7])),len(set([7,8]))),(1,2))
s='MKMKMKM';check(92,[(i+1,trace(s[:j]+'L'+s[j+1:])[-1])for i,j in enumerate([1,3,5])],[(1,(0,2,1)),(2,(2,2,1)),(3,(2,0,1))])
g=lambda n:(n+2)//3;opts=[(2,6),(3,6),(2,5),(1,8)]
check(93,[p for p in opts if any(n//3!=g(n)for n in p)and any(n//3+1!=g(n)for n in p)],[(2,6)])
s='ABABBA';check(94,len([p for p in combinations(range(6),2)if all(''.join(c for i,c in enumerate(s)if i not in p).count(a)%2==1 for a in 'AB')]),6)
check(95,{(2*n+2==2*(n+1),2*(n+2)-(2*n+2))for n in range(6)},{(True,2)})
p=trace('MK'*4);q=trace('ML'*4);check(96,(next(i for i,(a,b)in enumerate(zip(p,q))if a!=b),p[-1],q[-1]),(2,(0,0,0),(0,0,0)))
s=[0,1,1,0,1];check(97,sum(a==0 and b==1 for a,b in zip(s,s[1:])),2)
check(98,[[n//2*2+2+(n%2==k)for n in range(6)] for k in [1]][0],list(range(2,8)))
check(99,swapdist('CADB','ABCD'),3)
vals={'P':(0,0,1),'Q':(0,1,1),'R':(1,1,0),'S':(1,1,1)}
check(100,{k:(v[0],v[1]if not v[0]else v[2])for k,v in vals.items()},{'P':(0,0),'Q':(0,1),'R':(1,0),'S':(1,1)})
assert len(M)==40
for rec in records:rec['bounded_model_result']=M[rec['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='40 independent semantic checks and 40 finite abstract paper-card, arithmetic, counting, and evidence models. No real-system testing, vulnerability reproduction, intrusion, exploit development or empirical difficulty calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 semantic and bounded checks; 37 retained hashes')
