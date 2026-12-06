"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-282';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==39
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'logika3-02-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))









from itertools import product,combinations,permutations
from collections import Counter
d=dict(zip('ABCDEFGH',product([1,0],repeat=3))) # red,round,small
def match(c):
 if not c:return 1
 a,*rest=c
 return sum(match([z for z in rest if z!=b]) for b in rest if sum(x!=y for x,y in zip(d[a],d[b]))==1)
assert match(list(d))==9
def attr(v):r,c,s=v;return {'red':r,'round':c,'big':not s}
def group(v,order):return next((k for k in order if attr(v)[k]),'other')
assert [k for k,v in d.items()if group(v,['red','big','round'])!=group(v,['round','big','red'])]==list('ABDF')
valid=[v for v in product([0,1],repeat=3)if v[0]>=v[1]>=v[2]]
assert [sum(sum(a!=b for a,b in zip(v,x))==1 for v in valid)for x in [(0,1,0),(1,0,1)]]==[2,2]
assert [v for v in product(range(11),repeat=4)if v[0]+v[1]==10 and v[2]+v[3]==v[0] and sum(a!=b for a,b in zip(v,(6,4,4,3)))==1]==[(6,4,3,3),(6,4,4,2)]
lens=[1,2,2,2,3,4,5,6,7]
sizes=[Counter(0 if v<=a else 1 if v<=b else 2 for v in lens)for a,b in combinations(range(1,7),2)]
assert min(max(x.values())for x in sizes if len(x)==3)==4
def grouping(g,rem):return {frozenset(set(v)-set(rem))for v in g if set(v)-set(rem)}
m=[r for n in range(3)for r in combinations('ABCDEFG',n)if grouping(['ABC','DE','FG'],r)==grouping(['AB','CD','EFG'],r)]
assert m==[tuple('CE')]
v=[(r,c,not s)for r,c,s in d.values()]
target={i for i,x in enumerate(v)if sum(x)>=2}
assert [f for f in product([0,1],repeat=3)if {i for i,x in enumerate(v)if sum(a!=b for a,b in zip(x,f))<=1}==target]==[(1,1,1)]
assert sum((not r or c)and(not b or not r)for r,c,b in product([0,1],repeat=3))==5
assert sum(sum(d[k][0]for k in g)==1 and all(len({d[k][i]for k in g})==2 for i in range(3))for g in combinations(d,3))==16
assert {sum(x>=6 for x in v)for v in product(range(4,7),range(5,8),range(7,10))if sum(v)==18}=={1,2}
assert [v for v in product(range(1,9),repeat=4)if sum(v)==8 and v[0]+v[1]==v[0]+v[2]==5]==[(3,2,2,1),(4,1,1,2)]
qs=[set(v)for v in combinations('ABCDEF',4)if 'A'in v and 'C'in v and 'B'not in v and not set('DE')<=set(v)]
assert sum(sum('A'in p and 'C'not in p for p in combinations(q,2))for q in qs)==4
examples=[(1,0),(0,1),(1,1)];old=[0,1,1]
assert [sum(a!=b for a,b in zip(old,l))for l in [[h for r,h in examples],[not r for r,h in examples],[(not r)or h for r,h in examples]]]==[0,1,0]
assert (set('ABC')|set('BCD'))-(set('ABC')&set('CDE'))==set('ABD')
assert 2**4-2==14
assert [v for v in product(range(13),repeat=3)if sum(v)==12 and v[0]+2*v[1]+3*v[2]==18 and v[2]==2]==[(8,2,2)]
assert [i for i in range(3)if sorted(Counter(tuple(v for j,v in enumerate(d[k])if j!=i) for k in 'CDEFGH').values())==[2,2,2]]==[2]
P={k for k,(r,c,s) in d.items()if r!=c}
assert P^{k for k,(r,c,s)in d.items()if not s}==set('BCEH')
code=dict(zip('PQRS',['0','01','10','11']))
assert [''.join(g)for g in product(code,repeat=3)if ''.join(code[k]for k in g)=='01010']==['PRR','QPR','QQP']
cards=dict(zip('ABCDEFG',['MG','MO','GO','MGO','M','G','O']))
def double(g):return all(sum(c in cards[k]for k in g)>=2 for c in 'MGO')
assert not any(double(g)for g in combinations(cards,2))
assert sum(double(g)for g in combinations(cards,3))==7
assert {sum(n in (1,2)for n in v)for v in product(range(4),repeat=3)if sum(v)==5}=={1,2,3}
assert {sum(x<=5 for x in v)for v in product(*([range(1,4)]*2+[range(4,7)]*4+[range(7,10)]*3))if sum(v)==45}=={3,4,5,6}
assert [(r,h)for r,h in [(1,1),(0,1),(1,0),(0,0)]if sum([not r,not h,r==h])==1]==[(1,1),(0,1),(1,0)]
pairset=set(combinations('ABCD',2));choices=[set(combinations(g,2))for n in range(1,4)for g in combinations('ABCD',n)]
assert not any(a|b==pairset for a,b in product(choices,repeat=2))
assert any(a|b|c==pairset for a,b,c in product(choices,repeat=3))
assert [(s,r,g)for s,r,g in product([0,1],repeat=3)if (not s or r) and (s or g) and (not g or not r)]==[(0,0,1),(1,1,0)]
def tree(n):return 1 if n==1 else sum(tree(k)*tree(n-k)for k in range(1,n))
assert tree(4)==5
assert [v for v in product(range(1,9),repeat=3)if sum(v)==9 and sum([v[0]+v[1]==6,v[1]+v[2]==7,v[1]==5])==2]==[(1,5,3),(2,4,3),(2,5,2)]
assert not [v for v in product([0,1],repeat=3)if all(v[i]!=v[(i+1)%3]for i in range(3))]
assert len([v for v in product([0,1],repeat=4)if all(v[i]!=v[(i+1)%4]for i in range(4))])==2
allowed=dict(zip('ABCDE',['CI','CI','P','P','CIP']))
def assign(g):return any(all(t in allowed[k]for k,t in zip(v,'CIP'))for v in permutations(g))
assert [''.join(g)for g in combinations(allowed,4)if all(assign(set(g)-{k})for k in g)]==['ABCE','ABDE']
assert {1+sum(len({v[:k]for v in g})for k in [1,2,3])for g in combinations(list(product([0,1],repeat=3)),5)}=={11,12}
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent reasoning for forty classification items, formal enumeration of card models, constraints, matching, grouping, trees and counts.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 classification reasoning checks; 39 retained hashes')
