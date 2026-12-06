"""Manual independent semantic key reference for difficult social studies applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-318';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==42
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'koding3-06-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
























from itertools import product,combinations
from fractions import Fraction
from collections import Counter
M={}
def check(n,actual,expected):assert actual==expected,(n,actual,expected);M[n]=repr(actual)
def rules(a,b):return bool(a),bool(b),bool(a and b),bool(a or b)
check(61,tuple(zip(rules(1,0),rules(0,1))),((True,False),(False,True),(False,False),(True,True)))
opts=[lambda a,b:a,lambda a,b:b,lambda a,b:a or b];check(62,[i for i,f in enumerate(opts)if f(1,0) and f(0,1)],[2])
samples=[(1,1,1),(0,0,0),(1,0,1),(0,1,1)];check(63,[[i+1 for i,(a,b,l)in enumerate(samples)if (a,b)[j]!=l]for j in [0,1]],[[4],[3]])
A=set('abcde');B=set('abfg');C=set('afhi')
check(64,(len(A|B|C),len(C-(A|B)),len(A&B),len(A&C),len(B&C),len(A&B&C)),(9,2,2,1,2,1))
seen=set('ABC');codes=dict(D='A',E='B',F='A',G='G',H='G',I='I')
check(65,set(codes.values())-seen,{'G','I'})
data={'P':(6,1),'Q':(4,3),'R':(5,3)}
check(66,max((a+b,k)for k,(a,b)in data.items()if min(a,b)>=3),(8,'R'))
data={'A':(1,1,0),'B':(1,0,1),'C':(1,1,1),'D':(0,0,0)}
check(67,[p for p in [('A','B'),('A','C'),('B','D'),('C','D')]if len(set(zip(*(data[x]for x in p))))==3],[('A','B')])
initial={(1,1,1),(1,0,0),(0,1,0),(0,0,1)};missing=set(product([0,1],repeat=3))-initial
def balanced(data):return all(2*sum(x[i]for x in data)==len(data)for i in range(3))
opts=[p for n in range(1,5)for p in combinations(missing,n)if balanced(initial|set(p))]
check(68,min(map(len,opts)),4)
check(69,next(k for k in range(3)if 1+k>4-k),2)
photos=[f'{o}{j}'for o,n in [('R',2),('S',3),('T',2)]for j in range(1,n+1)]
check(70,sum(len({x[0]for x in p})==2 for p in combinations(photos,3)),22)
check(71,min(sum(l!=a for l in [1,1,1,0,0])+sum(l!=b for l in [1,0,0,0])for a,b in product([0,1],repeat=2)),3)
check(72,sum(sum(x in 'ABC'for x in p)==1 for p in combinations('ABCDEF',2)),9)
check(73,[(a,b)for a,b in product([0,1],repeat=2)if bool(a)!=bool(a and b)and bool(b)!=bool(a and b)],[])
# Independent per-label state search: action adds one unique new image, or replaces a duplicate with unique new.
from collections import deque
def min_actions(total,unique):
 q=deque([(total,unique,0)]);visited={(total,unique)}
 while q:
  t,u,c=q.popleft()
  if t==4 and u>=3:return c
  for a,b in [(t+1,u+1),(t,u+1)]:
   if a<=4 and b<=a and (a,b)not in visited:
    visited.add((a,b));q.append((a,b,c+1))
check(74,[min_actions(4,2),min_actions(2,1),min_actions(2,2)],[1,2,2])
data={1:'A',2:'B',4:'B',7:'A'};near=sorted(data,key=lambda n:(abs(n-3),n))[:3]
check(75,(near,Counter(data[n]for n in near).most_common(1)[0][0]),([2,4,1],'B'))
start={(1,0),(0,1)};need=set(product([0,1],repeat=2))-start
check(76,need,{(1,1),(0,0)})
check(77,(4+2+1+2-2,4+1-2,2+2),(7,3,4))
seen={'W'};sets=[{'P','R'},{'S','T','U','V'},{'W','X'}]
check(78,[max(0,3-len(s-seen))for s in sets],[1,0,2])
check(79,[b for b in range(2,6)if not 3>=b and 4>=b],[4])
check(80,(5+4-4,8-(5+4-2)),(5,1))
# file group count before/after replacing one duplicate A with new D
before=['A','A','A','B','C','C'];after=['A','A','B','C','C','D']
def counts(files):
 k=[x for x in files if x in 'AB'];a=[x for x in files if x in 'CD'];return len(k),len(a),len(set(k)),len(set(a))
check(81,(counts(before),counts(after)),((4,2,2,1),(3,3,2,2)))
check(82,(Counter('AABBB').most_common(1)[0][0],Counter('AAB').most_common(1)[0][0]),('B','A'))
a={'P':1,'Q':2,'R':3};b={'S':2,'T':3};check(83,[(p,q)for p in a for q in b if a[p]+b[q]==4],[('P','T'),('Q','S')])
data={'P':(7,1),'Q':(5,3),'R':(6,2)}
check(84,max((min(Fraction(a,8),Fraction(b,4)),k)for k,(a,b)in data.items()),(Fraction(5,8),'Q'))
check(85,next(k for k in range(10)if 3<1+k),3)
check(86,(6+6-3,4+5-2,2+1-1),(9,7,2))
check(87,(min(3+sum(s)for s in product([0,1],repeat=5)),max(3+sum(s)for s in product([0,1],repeat=5))),(3,8))
check(88,[''.join(p)for p in combinations('ABCDEF',3)if 'A'in p and 'E'not in p and sum(x in 'ABC'for x in p)==2 and not('B'in p and'D'in p)],['ABF','ACD','ACF'])
check(89,(6-(7+5-4)//2,(7+5-4)//2),(2,4))
# Reflection of abstract coordinate x around vertical centre, width of 5 cells.
check(90,4-1,3)
check(92,set(range(1,13))-(set(range(1,7))|set(range(4,10))|{2,5,8,11}),{10,12})
check(93,min((a+3*b,a,b)for a,b in product(range(3),range(2))if 1+a+2*b>4),(5,2,1))
check(94,(Fraction(40,10),5),(4,5))
check(95,(sum('A'in s and 'B'not in s and sum(x in 'ACD'for x in s)==2 for s in combinations('ACDBEFG',3)),7-3),(6,4))
data=[(1,1,1),(1,1,1),(1,0,0),(1,0,0),(0,1,1),(0,1,0),(0,0,1),(0,0,0)]
p=min(sum(pred[m]!=l for m,b,l in data)for pred in product([0,1],repeat=2))
q=min(sum(pred[2*m+b]!=l for m,b,l in data)for pred in product([0,1],repeat=4))
check(96,(p,q),(4,2))
rs=[{2,3,4},{3,4,5},{3,4},{2,5}];left=[r for r in rs if 3 in r and 2 not in r]
check(98,[x for x in [5,4,1,3]if len({x in r for r in left})==2],[5])
check(99,{tuple(sorted((2+(v=='A'),2+(v=='B'))))for v in 'AB'},{(2,3)})
check(100,sorted({9-sum(i<9 for i in p)for p in combinations(range(12),4)}),[5,6,7,8])
assert set(M)==set(range(61,101))-{91,97}
for rec in records:
 if rec['number'] in M:rec['bounded_model_result']=M[rec['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='40 independent semantic checks; 38 bounded paper-data/counting and label models or arithmetic aspects; #91/97 limits of inference manually checked. Not empirical difficulty calibration or training of real models.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 semantic, 38 bounded checks; 42 retained hashes')
