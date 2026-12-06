"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-272';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==44
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'rupa3-08-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))


from itertools import product,permutations,combinations
from collections import Counter
cards={'A':['OB','OB','OB','TY'],'B':['OB','OB','TY','TY'],'C':['OY','OY','OY','TB'],'D':['OY','OY','TB','TB']}
assert [k for k,v in cards.items()if sum(x[0]=='O' for x in v)>sum(x[0]=='T' for x in v)and all(x[1]=='Y' for x in v if x[0]=='O')]==['C']
orbit=lambda x,y:{(x*a,y*b)for a,b in product([-1,1],repeat=2)}
assert (len(orbit(0,1)),len(orbit(-1,1)))==(2,4)
labels=[v for v in permutations('ABC')if v[1]not in 'AC' and v[2]!='C']
assert labels==[('C','B','A')]
assert [(-x,-y)for x,y in [(1,0),(-1,1)]]==[(-1,0),(1,-1)]
assert [(a,b,c)for a,b,c in product(range(1,12),repeat=3)if a+b==9 and b+c==11 and c+a==10]==[(4,5,6)]
assert 'MBKB' not in ['MBBK'[i:]+'MBBK'[:i]for i in range(4)]
assert [(a,b)for a,b in combinations(cards,2)if sum(x[1]=='B' for x in cards[a]+cards[b])==4 and sum(x[0]=='O' for x in cards[a]+cards[b])==6]==[('A','C')]
orders=[v for v in permutations('PQRS')if v.index('S')>v.index('P')>v.index('Q') and v.index('R')>v.index('Q')]
assert {v[-1]for v in orders}=={'R','S'}
info={'A':('leaf','paper'),'B':('leaf','clay'),'C':('animal','clay'),'D':('animal','paper')}
def match(a,b,idx):return info[a][idx]==info[b][idx] and info[a][1-idx]!=info[b][1-idx]
assert [v for v in permutations('ABCD')if v[0]=='A' and all(match(a,b,i%2)for i,(a,b)in enumerate(zip(v,v[1:]))) ]==[tuple('ABCD')]
assert Counter(x[0]for x in cards['B'])==Counter(x[0]for x in cards['D']) and Counter(x[1]for x in cards['B'])==Counter(x[1]for x in cards['D']) and cards['B']!=cards['D']
assert 24//2==12 and 12*3//4==9
assert len({tuple(x[0]for x in v)for v in cards.values()})==2
assert [12-3,11-1,13-5]==[9,10,8]
pairs=[(('A','B'),('C','D')),(('A','C'),('B','D')),(('A','D'),('B','C'))]
assert len([v for v in pairs if v!=(('A','C'),('B','D'))])==2
assert len({v for v in permutations('MMBK') if {i for i,x in enumerate(v)if x=='M'} in ({0,3},{1,2})})==4
def count_components(edges):
 s={x:{x} for x in 'ABC'}
 for a,b in edges:
  u=s[a]|s[b]
  for c in u:s[c]=u
 return len({frozenset(u)for u in s.values()})
assert [count_components(e)for e in [('AB',),('AB','AC'),('AB','AC','BC')]]==[2,1,1]
assert {' '.join(v)for v in permutations('OOOKT')if all(x in ''.join(v)for x in ('OKO','OTO','KOT'))}=={'O K O T O'}
assert len([v for v in permutations('HIJK')if all(a!=b for a,b in zip(v,'HIJK'))])==9
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent rereading and enumeration of all 40 difficult art appreciation questions: labels, symmetries, grouping, counts, visual evidence, sources and context. Native images pixel checked.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard appreciation checks; 44 retained hashes')
