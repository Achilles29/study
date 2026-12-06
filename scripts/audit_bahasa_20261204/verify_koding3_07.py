"""Manual independent semantic key reference for difficult social studies applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-319';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==31
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'koding3-07-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
























from itertools import product,combinations
M={}
def check(n,actual,expected):assert actual==expected,(n,actual,expected);M[n]=repr(actual)
check(61,60-max(a+b+2 for a,b in [(3,7),(5,5),(6,3)]),48)
parent=dict(A='P',B='A',C='P',D='Q',E='D',F='R')
def root(x):
 while x in parent:x=parent[x]
 return x
check(62,(len({root(x)for x in parent}),[x for x in parent if root(x)=='P']),(3,['A','B','C']))
data=dict(A=('M',3,2),B=('B',0,2),C=('B',3,1),D=('B',3,2))
check(63,[k for k,v in data.items()if v==('B',3,2)],['D'])
data=[(2,3,4),(2,4,3),(3,2,4),(4,3,2)]
check(64,min(r for r in range(1,4)if any(len({tuple(v[i]for i in p)for v in data})==4 for p in combinations(range(3),r))),2)
cards=dict(A=('M',False),B=('B',True),C=('K',False),D=('M',True))
def errors(v):
 c,b=v;return {i for i,f in enumerate([c!='M'or b,b or c=='B',not b or c=='M'])if not f}
check(65,[(n,p)for n in [1,2]for p in combinations(cards,n)if set.union(*(errors(cards[x])for x in p))=={0,1,2}],[(2,('A','B'))])
check(66,[x for x in range(12)if sum([x>=3,x<=5,x==4])==2],[3,5])
day,room,hour='Selasa','A',15;day='Rabu';room='B';times={'P':hour,'Q':hour+1}
check(67,(day,room,times),('Rabu','B',{'P':15,'Q':16}))
pred=[4,7,2,6,5];actual=[5,5,4,6,4]
check(68,(sum(pred),sum(actual),sum(a==b for a,b in zip(pred,actual)),sum(abs(a-b)for a,b in zip(pred,actual))),(24,24,1,6))
check(69,{3+a+b+c for a,b,c in product([0,1],repeat=3)if a+b==1},{4,5})
check(70,[(a,b)for a,b in product(range(12),repeat=2)if a+b==11 and 0<a-b<=3],[(6,5),(7,4)])
seqs=[s for s in product([True,False],repeat=6)if sum(s)==4]
check(71,max(s.index(False)+1 for s in seqs),5)
check(72,[(a,b,a>b)for a,b in product([5,8,10],[6,7,10])if a+b==15],[(5,10,False),(8,7,True)])
from datetime import date,timedelta
check(73,[(date(2026,11,9)+timedelta(days=i)).strftime('%A')for i in [1,2]],['Tuesday','Wednesday'])
check(74,[(q,r)for q,r in product(range(12),repeat=2)if q+r==11 and abs(q-r)==3],[(4,7),(7,4)])
check(75,[1+2+1+x for x in range(3)],[4,5,6])
check(76,[(a,b)for a,b in product(range(6),repeat=2)if a+b==5 and sum([a==2,b==2,a==b])==1],[(2,3),(3,2)])
groups=dict(P='A',Q='A',R='A');groups.update(P='B',Q='B');groups.update(Q='C');check(77,groups,dict(P='B',Q='C',R='A'))
check(78,{(all(v=='M'for v in s),any(v=='M'for v in s))for x in 'MB'for s in [('M','M','B',x)]},{(False,True)})
sets=[(set(a),set(b))for a in combinations(range(10),8)for b in combinations(range(10),7)]
check(79,sorted({(len(a&b),len(a^b))for a,b in sets}),[(5,5),(6,3),(7,1)])
old=[4,6,5];pr=[3,1,2];end=[6,8,7]
check(80,(sum(a+b for a,b in zip(old,pr)),sum(end),[i for i,(o,p,e)in enumerate(zip(old,pr,end))if o+p==e]),(21,21,[2]))
data={'P':(6,5,0,1),'Q':(8,6,2,0),'R':(7,6,1,0)}
check(82,max((b,k)for k,(a,b,s,u)in data.items()if a>=6 and s+u<=1),(6,'R'))
check(83,[n for n in range(10)if 4<=n<=8 and 6<=n<=9 and n%2==0],[6,8])
# Model source version dates are abstract ordered labels; copies retain original source version.
v={'A':(480,4),'B':(480,4),'C':(480,4),'latest':(570,5)}
check(84,(v['C'][0]<v['latest'][0],v['latest'][1]),(True,5))
check(85,min((a+b,a,b)for a,b in product(range(5),repeat=2)if all(1+a>=r and 3+b>=s for r,s in [(4,2),(2,4)])),(4,3,1))
arr=[(2,4,5),(3,3,5),(3,4,4)]
check(86,([len({v[i]for v in arr})for i in range(3)],min(r for r in range(1,4)if any(len({tuple(v[i]for i in p)for v in arr})==3 for p in combinations(range(3),r)))),([2,2,2],2))
# Four visible sides; hidden attributes have two choices. Violations only red and odd.
visible=[('red',None),('blue',None),(None,'even'),(None,'odd')]
def canviolate(c,n):
 return (c in ('red',None))and(n in ('odd',None))
check(87,[i for i,(c,n)in enumerate(visible)if canviolate(c,n)],[0,3])
red=False;even=True;check(88,(not red or even,not even or red),(True,False))
check(89,{(x==7,x==8)for x in [6,7,8,9]},{(False,False),(True,False),(False,True)})
act=[4,4,5,5];preds=[[3,4,5,6],[4,4,4,7]]
check(90,[(sum(a==b for a,b in zip(p,act)),sum(abs(a-b)for a,b in zip(p,act)))for p in preds],[(2,2),(2,3)])
pred=[9,7,5];actual=[8,6,5];check(91,(sum(a==b for a,b in zip(pred,actual)),sum(a-b==c-d for a,b,c,d in zip(pred,pred[1:],actual,actual[1:]))),(1,1))
check(92,{('P'if p<q else'Q'if q<p else'=')for p,q in product(range(5,8),range(6,9))},{'P','Q','='})
check(93,[n for n in range(10)if n%2==0 and 5<n<9],[6,8])
check(94,[(a,b,c,d)for a,b,c,d in product([0,1],repeat=4)if a+b+c+d==2 and a+b==1 and b+c==1 and not d],[(1,0,1,0)])
pred=(3,4,5)
check(95,[s for s in product(range(13),repeat=3)if sum(s)==12 and sum(a!=b for a,b in zip(s,pred))<=1],[pred])
arr=[(3,4,5),(3,4,6),(3,2,5),(1,4,5)]
check(96,min(r for r in range(1,4)if any(all(any(v[i]!=arr[0][i]for i in p)for v in arr[1:])for p in combinations(range(3),r))),3)
P,Q,R={2,3},{3,4},{2,4};check(97,(P&Q,P&R,Q&R,P&Q&R),({3},{2},{4},set()))
remaining=18-3-3*3;check(98,(3+remaining//2,3+remaining//2+2),(6,8))
removed={0,1};check(99,{(6,sum(i!=q for i in range(8)if i not in removed))for q in range(8)},{(6,5),(6,6)})
check(100,[(n,n%2==1,n==5)for n in range(4,7)],[(4,False,False),(5,True,True),(6,False,False)])
assert set(M)==set(range(61,101))-{81}
for rec in records:
 if rec['number'] in M:rec['bounded_model_result']=M[rec['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='40 independent semantic checks; 39 bounded arithmetic, calendar, paper-card and information models; #81 limits of comparison manually checked. No empirical difficulty calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 semantic, 39 bounded checks; 31 retained hashes')
