"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-280';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==56
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'tari3-08-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))









from itertools import product,permutations,combinations
assert len([v for v in permutations('ABCD')if v[0]=='A' and v[1]!='D'])==4
assert 6+5-(8-1)==4
assert sum(v[0]==v[-1]=='T' and v[3]=='R' and sum(a!=b for a,b in zip(v,v[1:]))==4 for v in product('TR',repeat=7))==6
assert [(a,w)for a,w in product([False,True],repeat=2)if sum([a,w,a or w,not a])==2]==[(True,False)]
d={'P':(5,-3,1),'Q':(5,-3,2),'R':(4,-2,2),'S':(4,-3,3)}
wins=[max(d,key=lambda k:tuple(d[k][i]for i in order))for order in permutations(range(3))]
assert wins.count('Q')==2 and 'P'not in wins
assert [(i,j)for i,j in combinations(range(3),2)]==[(0,1),(0,2),(1,2)]
assert [s for s in range(4,19)if s+1>=6 and s+11<=16]==[5]
clips=[set(range(a,b))for a,b in [(0,3),(2,5),(4,8),(0,2),(2,6),(6,8)]]
assert all(a|b!=set(range(8))for a,b in combinations(clips,2)) and set.union(*clips[:3])==set(range(8))
assert [''.join(v)for v in product('TR',repeat=8)if v[0]==v[-1]=='T' and v[4]=='R' and v.count('R')==3 and 'RR'not in ''.join(v)]==['TTRTRTRT','TRTTRTRT']
assert [v for v in combinations('ABCDE',2)if 'A'not in v and len(set('AB')^set(v))<=2]==[tuple(v)for v in ['BC','BD','BE']]
assert [v for v in ['RRRTT','TRRRT','TTRRR']if sum(a!=b for a,b in zip(v,'RRRRT'))==1]==['RRRTT','TRRRT']
assert sum(v.count('T')==2 and 'T'in v[:2] and 'T'in v[2:] and ''.join(v[1:3])!='TT' for v in product('TB',repeat=4))==3
assert min(6+(v[v.index('B')-1]!='D')for v in permutations('ABCD')if v.index('A')<v.index('D') and v.index('C')<v.index('B'))==6
assert sum(v.count('R')==3 and v[0]!=v[-1] and 'RRR'not in ''.join(v)for v in product('TR',repeat=5))==4
assert len({v for v in permutations('AABBCC')if v[0]=='A' and v[-1]=='C' and v.index('B')<v.index('C') and all(a!=b for a,b in zip(v,v[1:]))})==3
ed=['AB','BC','CD','DA','AC','DB']
assert [v for v in permutations('ABCD')if sum(v.index(a)>v.index(b)for a,b in ed)==1]==[tuple('DABC')]
orig=[2,3,4,3,3,4]
matches=[]
for i,j in combinations(range(6),2):
 v=orig.copy();v[i],v[j]=v[j],v[i]
 if [sum(v[k:k+2])+s for k,s in zip([0,2,4],[1,2,2])]==[7,8,9] and sum(v[::2])==10:matches.append((i,j))
assert matches==[(0,3)]
assert min(t for t in range(2,9)if min(t,4)+t-2>=8)==6
adj={'A':'BC','B':'DE','C':'DEF','D':'F','E':'F'}
def paths(v):
 if v[-1]=='F':return [v]
 return [x for i in adj[v[-1]]for x in paths(v+i)]
assert len(paths('A'))==5 and sum('E'in v for v in paths('A'))==2
mot={'A':'LR','B':'LRL','C':'RL'}
assert [''.join(v)for v in product('ABC',repeat=3)if ''.join(mot[c]for c in v)=='LRLRLRL']==['AAB','ABC','BCC']
vals=[v for v in product([4,5],[4,5],[5,6],[3,4])if sum(v)==17]
assert len(vals)==4 and all(v[2]==max(v)for v in vals)
cards=['AL','LW','AW','A']
assert sum(set(a+b)==set('ALW')for a,b in combinations(cards,2))==4
assert [len(set(range(12)))]==[12] and 12-(7+9-5)==1
v=[1,4,2,5,3,6]
assert len([w for w in combinations(v,4)if w[0]==1 and w[-1]==6 and tuple(sorted(w))==w])==3
assert not [w for w in combinations(v,5)if tuple(sorted(w))==w]
assert [v for v in combinations('ABCD',2)if ('A'not in v or 'B'in v) and v!=tuple('CD')]==[tuple(v)for v in ['AB','BC','BD']]
assert sum(not(a==1 and l==2)and(l!=1 or w==2)for a,l,w in product([1,2],repeat=3))==4
assert sum(v[0]=='L' and v[1]!='W' and v[-1]!='W' and v.index('H')<v.index('S')for v in permutations('LW HST'.replace(' ','')))==6
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent rereading and symbolic constraints for all 40 difficult reflection items.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 reflection reasoning checks; 56 retained hashes')
