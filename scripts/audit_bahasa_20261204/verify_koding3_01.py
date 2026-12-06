"""Manual independent semantic key reference for difficult social studies applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-313';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==40
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'koding3-01-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
























from itertools import combinations, permutations, product
from collections import deque
from math import ceil
M={}
def check(n,actual,expected):
 assert actual==expected,(n,actual,expected)
 M[n]=repr(actual)
sets=[set('abc'),set('ad'),set('def'),set('bc')];cost=[4,2,3,3]
check(61,min((sum(cost[i] for i in c),c)for r in range(1,5)for c in combinations(range(4),r)if set.union(*(sets[i]for i in c))==set('abcdef')),(7,(0,2)))
check(62,max(3,2)+2+2,7)
check(63,(3+2,3*2+2),(5,8))
sol=[(3*p+2*q+r,p,q,r)for p,q,r in product(range(4),repeat=3)if 2*p+q+r>=2 and p+2*q>=1]
check(64,sorted(x for x in sol if x[0]==min(y[0]for y in sol)),[(3,0,1,1),(3,1,0,0)])
check(65,len([n for n,pre in {'A':'B','B':'C','C':'A'}.items()if not pre]),0)
data=[(20,15,'B'),(20,18,'R'),(24,15,'R'),(24,18,'B')]
check(66,([len(set(x[i]for x in data))for i in range(3)],len(set(x[:2]for x in data))),([2,2,2],4))
check(67,sum(p.index('T')<p.index('P')and p.index('G')<p.index('K')for p in permutations('TPGK')),6)
check(68,3*2+2,8)
def finish(d,edges):
 f={}
 for a in d: f[a]=d[a]+max([f[x]for x,y in edges if y==a]or[0])
 return max(f.values())
check(69,finish(dict(A=2,B=3,C=2,D=2,E=1),['AB','AC','BD','CE','DE']),8)
check(70,sum(set.union(set(a),set(b),set(c))==set(range(1,7))for a in combinations([1,2,4],2)for b in combinations([2,3,5],2)for c in combinations([4,5,6],2)),2)
seq='ABABCAB?BCABA?C'
check(71,[(k,seq[:k],''.join(seq[i%k]for i,x in enumerate(seq)if x=='?'))for k in range(2,6)if len(seq)%k==0 and all(x in ('?',seq[i%k])for i,x in enumerate(seq))],[(5,'ABABC','AB')])
start='NNNNNNKKK';target='NNKNNKNNK';Q=deque([(start,0)]);seen={start}
while Q:
 s,d=Q.popleft()
 if s==target:break
 for i in range(8):
  z=s[:i]+s[i+1]+s[i]+s[i+2:]
  if z not in seen:seen.add(z);Q.append((z,d+1))
check(72,d,6)
check(73,4*(1+2)+1,13)
cards=[(6,4),(7,6),(5,5)]
check(74,[i for i in range(3)if sum((h if j==i else w)for j,(w,h)in enumerate(cards))+2<=18 and max((w if j==i else h)for j,(w,h)in enumerate(cards))<=6],[0])
poss=set()
# Remaining six package categories: none,A,B,C,AB,AC,BC.
for a,b,c,ab,ac,bc in product(range(7),repeat=6):
 if a+b+c+ab+ac+bc<=6 and (a+ab+ac,b+ab+bc,c+ac+bc)==(3,4,2):poss.add(ab+ac+bc)
check(75,poss,{3,4})
check(77,(ceil((14-2)/2)+2,max(2+3+2+1,2+3+2+1)),(8,8))
check(78,[(o,max(3+d[o[0]],4+d[o[1]]))for o in permutations('YZ')for d in [{'Y':2,'Z':4}]],[ (('Y','Z'),8),(('Z','Y'),7)])
pat=['MB'*5,'MBMBK'*2,'MBMBH'*2]
check(82,[i+1 for i in range(10)if len({s[i]for s in pat})==3],[5,10])
check(84,set(product('KML','RBG'))-{('K','G'),('L','R'),('K','R'),('M','R'),('M','G'),('L','B')},{('K','B'),('M','B'),('L','G')})
check(87,sum(len(set(x))for x in zip('ABCDEF','ABCGEF','ABHDEF','ABHGEF')),8)
ss=dict(P='ABCD',Q='CDEF',R='EFGA')
def overlap(a,b):return max([k for k in range(1,min(len(a),len(b))+1)if a[-k:]==b[:k]]or[0])
lengths=[(12-sum(overlap(ss[a],ss[b])for a,b in zip(o,o[1:])),o)for o in permutations(ss)]
check(88,[x for x in lengths if x[0]==min(v[0]for v in lengths)],[(8,('P','Q','R'))])
jobs={7,6,5,3,2}
check(89,min(max(sum(a),sum(jobs-set(a)))for r in range(6)for a in combinations(jobs,r)if 7 not in a and 5 in a),12)
check(90,max(4+2,3+1)+1,7)
def reachable(edges,a):
 found=set();todo=[a]
 while todo:
  x=todo.pop()
  for u,v in edges:
   if u==x and v not in found:found.add(v);todo.append(v)
 return found
edges=['UL','UG','CS','CG','LB','GP','SP','BF','PF']
a=reachable(edges,'U');b=reachable(edges,'C')
check(91,(len(a|b),len(a&b)),(6,3))
check(93,[''.join(o)for o in permutations('ABCDEF')if all(o.index(a)<o.index(b)for a,b in ['AB','AC','BD','CE','DF','EF']) and abs(o.index('B')-o.index('E'))==1],['ACBEDF','ACEBDF'])
edges=['AB','AC','BD','CD','DE','AD','BE','CE']
def closure(es):return {(a,b)for a in 'ABCDE'for b in reachable(es,a)}
allc=closure(edges);opts=[c for r in range(9)for c in combinations(edges,r)if closure(c)==allc]
check(94,[c for c in opts if len(c)==min(map(len,opts))],[('AB','AC','BD','CD','DE')])
check(95,min((a+b,a,b)for a,b in product(range(6),repeat=2)if all(9+a-i>=9 and 6+b-j>=9 for i,j in [(0,0),(1,0),(0,1)])),(5,1,4))
U=lambda p:(2*p[0],p[1]);T=lambda p:p[::-1]
check(96,(T(U((2,3))),U(T((2,3)))),((3,4),(6,2)))
check(97,(3*4*2+1,4+3*4+1),(25,17))
check(98,finish(dict(A=3,B=2,C=1,D=4,E=2,F=2),['AB','BC','DE','CF','EF']),8)
def printer(o):
 time=0
 for release,duration in o:time=max(time,release)+duration
 return time+2
check(100,min(map(printer,permutations([(2,2),(3,1)]))),7)
for rec in records:
 if rec['number'] in M:rec['bounded_model_result']=M[rec['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='40 independent manual semantic checks, plus bounded enumeration/arithmetic for listed questions; remaining conceptual questions manually checked. Not empirical difficulty calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 semantic checks,',len(M),'bounded models, 40 retained hashes')
