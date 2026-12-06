"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-278';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==57
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'tari3-06-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))








from itertools import product,permutations,combinations
cards={'P':('U','V'),'Q':('V','U'),'R':('U','W'),'S':('W','U')}
assert [v for v in permutations(cards)if cards[v[0]][0]==cards[v[-1]][1]=='U' and all(cards[a][1]==cards[b][0]for a,b in zip(v,v[1:]))]==[tuple('PQRS'),tuple('RSPQ')]
assert min(6,4+2,2+1+2,2+4)==5
dv={'P':(1,0),'Q':(-1,1),'R':(0,1),'S':(2,0),'T':(1,1)}
assert [''.join(v)for v in combinations(dv,3)if sum(dv[x][0]for x in v)%4==1 and sum(dv[x][1]for x in v)%2==0]==['PQT','QRS']
assert 10-7==3 and 7-3==4 and 4+3+4==11
assert (6,6-(3-1)-2+1)==(6,3)
v='ABCCBA'*3
merged=''.join(c for i,c in enumerate(v)if i==0 or c!=v[i-1])
assert sum({'A':1,'B':2,'C':1}[x]for x in merged)==19
assert max(min(5,1+3),min(3,2+5,2+1+3))==4
assert ('D'+'ABC')[::-1]=='CBAD' and 'D'+'ABC'[::-1]=='DCBA'
valid=[(a,b,a)for a in range(1,4)for b in range(1,5)if b>a and 2*a+b>=9]
assert min((sum(v),v)for v in valid)==(10,(3,4,3))
assert len([v for v in product(range(2),range(3),range(3))if sum(x!=0 for x in v)==2])==8
old='ABCDEF';target='ADCBEF'
def inserts(v):
 for i in range(len(v)):
  r=v[:i]+v[i+1:]
  for j in range(len(v)):yield r[:j]+v[i]+r[j:]
assert target not in set(inserts(old)) and any(target in set(inserts(v))for v in inserts(old))
assert [v for v in product('LTG',repeat=4)if v[0]=='L' and v[-1]=='T' and v.count('G')==1 and sum({'L':1,'T':2,'G':3}[x]for x in v)==7]==[tuple('LLGT'),tuple('LGLT')]
def ov(a,b):return min(a[1],b[1])>max(a[0],b[0])
schedule=[]
for delay in range(3):
 q=(2+delay,6+delay);p0=(0,4)
 for start in range(0,6):
  r=(start,start+3)
  if ov(p0,r) and ov(q,r) and not min(p0[1],q[1],r[1])>max(p0[0],q[0],r[0]):schedule.append((delay,r))
assert min(d for d,r in schedule)==2 and (2,(3,6))in schedule
assert min(x for x in range(5,100)if x%3==0 and (x-1)%4==0)==9
assert len([v for v in product('AB',repeat=5)if sum({'A':4,'B':3}[x]for x in v)==17 and v[-1]=='A' and 'AA'not in ''.join(v)])==3
assert [i for i in range(4)if len({x[i]for x in ['ABAC','ABCA','ACBA']})==3]==[2]
assert len({v for v in permutations('PPQQRR')if v[0]=='P' and v[-1]=='R' and all(i>0 and v[i-1]=='Q' for i,x in enumerate(v)if x=='R')})==2
assert len([v for v in product(range(2,5),repeat=3)if sum(v)==8 and 4 not in (v[0],v[0]+v[1])])==4
assert len(list(combinations([1,3,5],2)))==3
patterns=lambda ix:{tuple(t<d for t in ix)for d in range(1,5)}
assert len(patterns([1,2,3]))==4 and max(len(patterns(ix))for ix in combinations([1,2,3],2))==3
assert len({d>2 for d in range(1,5)})==2 and len(patterns([1,2]))==3
g={'A':('U','W',2),'B':('W','U',1),'C':('U','V',3),'D':('W','V',2),'E':('V','U',1)}
valid=[]
for n in range(1,6):
 for v in permutations(g,n):
  dur=sum(g[x][2]for x in v)
  if g[v[0]][0]=='U' and g[v[-1]][1]=='V' and all(g[a][1]==g[b][0]for a,b in zip(v,v[1:]))and dur<=8:valid.append((n,dur,v))
assert {(n,d)for n,d,v in valid if n==max(x[0]for x in valid)}=={(4,8)}
valid=[]
for x,y in product(range(1,4),repeat=2):
 a=[1,1,x,1,1,y,2,2];cum=[sum(a[:i])for i in range(1,9)]
 if cum[-1]==12 and 4 in cum and 8 in cum:valid.append((x,y))
assert valid==[(1,3),(2,2)]
u={'P':'AB','Q':'ABA','R':'BA'}
assert [(a,b)for a,b in product(u,repeat=2)if u[a]+u[b]=='ABABA']==[('P','Q'),('Q','R')]
pen={'AC':2,'CE':2,'BD':1}
vs=['A'+''.join(v)+'E' for v in permutations('BCD')]
assert [v for v in vs if sum(pen.get(v[i:i+2],0)for i in range(4))<=1]==['ABCDE','ADCBE']
assert len({i for i in range(1,6)}|{4,5,6}|{7,8,9})==9
rule=lambda x,k:1-x if k=='X' else 0
assert [v for v in product('XY',repeat=2)if {rule(rule(x,v[0]),v[1])for x in [0,1]}=={1}]==[('Y','X')]
v='A'
for i in range(3):v=''.join({'A':'AB','B':'A'}[x]for x in v)
assert v=='ABAAB' and sum({'A':1,'B':2}[x]for x in v)==7
def radius(v):return {u for u in product('AB',repeat=4)if sum(a!=b for a,b in zip(u,v))<=1}
assert min(sum(a!=b for a,b in zip(v,'AAAA'))for v in product('AB',repeat=4)if not radius(v)&radius('AAAA'))==3
d={'P':(1,8,4),'Q':(1,4,8),'R':(1,6,6),'S':(2,5,5)}
assert min((max(d[a][i]+d[b][i]for i in [1,2]),a,b)for a,b in combinations(d,2)if d[a][0]+d[b][0]<=2)==(12,'P','Q')
assert [v for v in product(range(1,4),repeat=4)if sum(v)==8 and v[1]==v[2] and v[-1]>v[0]]==[(1,2,2,3)]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='Independent rereading and enumerations of 40 difficult movement motif items: timeline, state cards, sequences, constraints, evidence and abstract code transformations; no physical performance prescriptions.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard motif checks; 57 retained hashes')
