"""Manual independent semantic key reference for difficult social studies applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-315';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==33
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'koding3-03-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
























from itertools import product,combinations,permutations
M={}
def check(n,actual,expected):assert actual==expected,(n,actual,expected);M[n]=repr(actual)
bits=lambda n:product((0,1),repeat=n)
check(61,(6+5-2*3,10-(6+5-3)),(5,2))
check(62,[x for x in bits(3)if sum(x)==2],[(0,1,1),(1,0,1),(1,1,0)])
check(63,[(i,10-(5+6-i))for i in range(6)if 5*2+6*3+i==32 and 5+6-i<=10],[(4,3)])
check(64,sum(sum((a,b,c))>=2 and not(a and c)for a,b,c in bits(3)),2)
check(65,{(b,s):bool((0 and b)or(1 and s))for b,s in bits(2)},{(0,0):False,(0,1):True,(1,0):False,(1,1):True})
check(66,sorted({len(set(a)&set(b))for a in combinations(range(8),5)for b in combinations(range(8),6)}),[3,4,5])
cards=[(1,1,1),(0,1,0),(0,0,0)]
check(67,[i for i,(a,b,c)in enumerate(cards)if a+b+1-c==2],[0,1])
check(68,sorted({2+sum(a)for a in bits(3)}),[2,3,4,5])
check(69,[i for i in range(1,13)if ((i%2==0) !=(i%3==0)) and i<=9],[2,3,4,8,9])
def rules(a,b):return (bool(a and b),bool(a or b),a!=b)
pairs=[((1,0),(0,1)),((1,0),(0,0)),((1,1),(1,0)),((1,1),(0,0))]
check(70,[j for j,(a,b)in enumerate(pairs)if len(set(zip(rules(*a),rules(*b))))==3],[2])
check(71,[b for b in range(1,7)if not(2>=b)and 4>=b and 8>=b],[3,4])
check(72,(not(1 and 0),not 1 and not 0),(True,False))
r=lambda a,b:'A'if a else'B'if b else'C';q=lambda a,b:'B'if b else'A'if a else'C'
check(73,[(a,b)for a,b in bits(2)if r(a,b)!=q(a,b)],[(1,1)])
check(74,([2+(0 if b else 4)for b,c in bits(2)],[4+(0 if c else 2)for b,c in bits(2)]),([6,6,2,2],[6,4,6,4]))
color,lines,star='B',False,False
if color=='B':lines=True
if lines:color='M'
if color=='M' and lines:star=True
check(75,(color,lines,star),('M',True,True))
cards=[(1,1,1),(1,0,0),(0,1,0),(0,0,1),(1,1,0),(0,1,1)]
accepted=[c for c in cards if (c[0]or c[2])and(c[1]or not c[0])]
check(76,(sum(c[0]for c in accepted),sum(not c[0]for c in accepted)),(2,2))
check(77,[(a,b)for a,b in bits(2)if not(a and b)and(a or b)],[(0,1),(1,0)])
scores=[2*(i%2==0)+3*(i%3==0)for i in range(1,9)]
check(78,(sum(s>=3 for s in scores),sum(s for s in scores if s>=3)),(2,8))
check(79,[(3<=x<=7,2<x<8)for x in [2.5,7.5]],[(False,True),(False,True)])
check(80,[(a,b,c,d)for a,b,c,d in product(range(10),repeat=4)if a+b+c+d==9 and a+b==6 and a+c==5 and d==2],[(4,2,1,2)])
check(81,[(m,b,l)for m,b,l in bits(3)if not(m or b)and(not l or b)],[(0,0,0)])
def allrules(a,b):return bool(a and b),bool(a or b),a!=b,not(a or b)
pairs=[((1,1),(1,0)),((1,0),(0,1)),((1,1),(0,0)),((0,0),(0,1))]
check(82,[i for i,(a,b)in enumerate(pairs)if len(set(zip(allrules(*a),allrules(*b))))==4],[0])
# Options specified, only unlabeled blue round differs.
opts=[(0,0,0),(1,1,0),(0,0,1),(1,0,1)] # label, red, round
check(83,[i for i,(l,m,b)in enumerate(opts)if (l and m or b)and not(l and(m or b))],[2])
check(84,[(c,b,n)for c,b,n in product('MBK',[0,1],[1,2])if not(c=='M'and n==1) and ((b and c!='K')or(not b and n==2))],[('M',0,2),('M',1,2),('B',0,2),('B',1,1),('B',1,2),('K',0,2)])
check(85,[(a,b,c,d)for a,b,c,d in product(range(8),repeat=4)if a+b+c+d==7 and (a+b,c,d)==(4,2,1) and (b,a+c,d)==(1,5,1)],[(3,1,2,1)])
check(86,[(a,b,c)for a,b,c in bits(3)if c and not(a and b) and (a or c) and b==c],[(0,1,1)])
check(87,next(i for i in range(1,13)if (i%2==0 and i>4)!=(i in [6,8])),10)
check(88,[i for i in range(1,11)if i>3 and not i>7 and i%2==0 and i>=6],[6])
check(89,sum(all(a+b+c+d!=2 for c,d in bits(2))for a,b in bits(2)),0)
base=lambda c,b:c=='M'and b and c!='B'
alts=[lambda c,b:c=='M'and b,lambda c,b:b and c!='B',lambda c,b:c=='M'and c!='B']
check(90,[i for i,f in enumerate(alts)if all(bool(f(c,b))==bool(base(c,b))for c,b in product('MBK',[0,1]))],[0])
from collections import Counter
check(91,(dict(Counter('A'if i>2 else'B'if i>5 else'C' for i in range(1,9))),dict(Counter('B'if i>5 else'A'if i>2 else'C' for i in range(1,9)))),({'C':2,'A':6},{'C':2,'A':3,'B':3}))
check(92,[(c,c!='M',c=='B')for c in 'MBK'],[('M',False,False),('B',True,True),('K',True,False)])
# Existence and unique double count over six nonzero/nontriple category counts, with one triple.
vectors=[x for x in bits(3)if 0<sum(x)<3]
possible=set()
for counts in product(range(7),repeat=6):
 if sum(counts)==6 and all(sum(n*v[j]for n,v in zip(counts,vectors))==3 for j in range(3)):possible.add(sum(n for n,v in zip(counts,vectors)if sum(v)==2))
check(93,possible,{3})
check(94,[(c,b)for c,b in product('MBK',[0,1])if c=='B'or not b],[('M',0),('B',0),('B',1),('K',0)])
check(95,[(m,n)for m,n in product('MB',range(1,7))if (m=='M'or n>5)and(m!='M'or n<4)],[('M',1),('M',2),('M',3),('B',6)])
check(96,[(m,b,k)for m,b,k in bits(3)if (b or m)and(m or k)and(not m or not b)],[(0,1,1),(1,0,0),(1,0,1)])
check(97,[(sum(i!=j for i,j in zip((0,1,1),x)),x)for x in bits(3)if sum(x)==2 and x[0]==x[1]],[(2,(1,1,0))])
check(98,sum(a+b+c+d==2 and (a or not b)for a,b,c,d in bits(4)),4)
check(99,[(m,b,k)for m,b,k in bits(3)if (m and b or k)and not b],[(0,0,1),(1,0,1)])
check(100,[p for p in permutations('MBK')if p[2]=='M' and p[1]!='M' and p[0]!='B'],[('K','B','M')])
assert len(M)==40
for rec in records:rec['bounded_model_result']=M[rec['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='40 independent semantic checks plus 40 bounded Boolean/card arithmetic and enumeration checks. No empirical difficulty calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 semantic and bounded checks; 33 retained hashes')
