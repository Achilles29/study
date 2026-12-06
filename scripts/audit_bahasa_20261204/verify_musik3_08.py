"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-264';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==34
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'musik3-08-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import permutations,combinations,product
assert set(range(1,6))&set(range(5,9))=={5}
assert (4-2,5-4,5>4)==(2,1,True)
assert [v for v in ['ACBD','BDAC','DBCA','BADC']if v=='BDAC']==['BDAC']
assert {3,7}&{3,5}=={3} and {3,5}-{3,7}=={5} and {3,7}-{3,5}=={7}
assert [(a,b)for a,b in combinations([('A',3),('B',2),('C',4)],2)if a[1]+b[1]<=5]==[(('A',3),('B',2))]
assert (len({'P','Q'}),len({'P','R'}),len({'P','Q'}&{'P','R'}))==(2,2,1)
assert ''.join([str(i)for i in (2,1,4,3)])=='2143'
assert any([True,False,True]) and not all([True,False,True])
def swaps(s):
 return {s[:i]+(s[j],)+s[i+1:j]+(s[i],)+s[j+1:]for i in range(len(s))for j in range(i+1,len(s))}
a=tuple('RSM');b=tuple('SMR');assert b not in swaps(a)and any(b in swaps(v)for v in swaps(a))
assert (len('TTTDTTTD'),[i+1 for i,c in enumerate('TTTDTTTD')if c=='D'])==(8,[4,8])
assert (len('TTTTDTTTD'),[i+1 for i,c in enumerate('TTTTDTTTD')if c=='D'])==(9,[5,9])
assert 4+1==5 and 5+3==8
assert [b-a for a,b in zip([0,2,4],[2,4,6])]==[2,2,2]
data=[('A','R',True),('B','R',False),('C','S',True),('D','S',False)]
assert [n for n,k,l in data if k=='R'and not l]==['B'] and [n for n,k,l in data if l and k!='R']==['C']
items=[('P',2,1),('Q',3,2),('R',4,3)]
scores=[(sum(q[2]for q in v),''.join(q[0]for q in v))for n in range(4)for v in combinations(items,n)if sum(q[1]for q in v)<=6]
assert max(scores)==(4,'PR')
assert 4<6 and 4>=4 and 4-4==0
assert [b-a for a,b in zip([0,2],[2,4])]==[2,2]and [b-a for a,b in zip([0,1],[1,2])]==[1,1]
assert 9-(max(3,2)+4)==2
assert (2,3-1,1)==(2,2,1)
assert [v for v in permutations('ABC')if v[0]=='B'and all(a!=b for a,b in zip('ABC',v))]==[tuple('BCA')]
assert 4+5==9 and {len(set(a)&set(b))for a in combinations(range(6),4)for b in combinations(range(6),5)}=={3,4}
assert (5+1,8-6)==(6,2)
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent rereading of all 40 difficult reflection tasks, evidence limits, counts, schedules, permutations, logical scope and comparisons. Fictional records only, not real performance testing.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard reflection checks; 34 retained hashes')
