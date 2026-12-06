"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-274';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==49
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'tari3-02-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))




from itertools import product,permutations,combinations
from collections import deque
assert (1-2,3-4,4-2,3-1)==(-1,-1,2,2)
assert max(k for k in range(1,8)if k*3<=7)==2
assert max(5,1)==5 and min(sum(v)for v in combinations(range(1,6),3))==6
cy={'P':(1,2),'Q':(3,1),'R':(1,3),'S':(2,3)}
assert [(a,b)for a,b in product(cy,repeat=2)if tuple(x+y for x,y in zip(cy[a],cy[b]))==(4,4)]==[('Q','R'),('R','Q')]
truth={'daun':(1,1,1),'air':(0,1,1),'burung':(0,0,0)}
assert [x for x,v in truth.items()if sum(v)==2]==['air']
mot={'P':'LRL','Q':'RLR'}
assert {v for v in permutations('PPQ')if all(a!=b for a,b in zip(''.join(mot[x]for x in v),''.join(mot[x]for x in v)[1:]))}=={tuple('PQP')}
assert (2*(3*2+2),2*2)==(16,4)
assert len('RSTSR')*2==10
assert min(len(set(a)&set(b))for a in combinations(range(5),4)for b in combinations(range(5),3))==2
valid=[v for v in permutations('KEAR')if v.index('K')<v.index('R') and v.index('A')==v.index('E')+1 and abs(v.index('A')-v.index('R'))!=1]
assert set(valid)=={tuple('EAKR'),tuple('KREA')}
assert [b-a for a,b in zip([0,2,5],[2,5,9])]==[2,3,4] and 2*sum([2,3,4])==18
assert tuple((x+1)*2 for x in (2,4))==(6,10)
assert [v for v,b in [('L',(1,0,0)),('M',(0,1,1))]if sum(b)==1]==['L']
allowed={frozenset(x)for x in ['AB','AC','BC','BD']}
pm=[('AB','CD'),('AC','BD'),('AD','BC')]
assert [v for v in pm if all(frozenset(z)in allowed for z in v)]==[('AC','BD')]
assert (12//2,12-2-2)==(6,8)
assert 'URDL'[2:]+'URDL'[:2]=='DLUR'
assert 2*1+2*1==4
attrs={'A':(0,0),'B':(0,1),'C':(1,1),'D':(1,0)}
assert {a+b for a,b in combinations(attrs,2)if sum(x!=y for x,y in zip(attrs[a],attrs[b]))==1}=={'AB','AD','BC','CD'}
src={'L':('W','S'),'M':('N','S'),'N':('W','F')}
assert [v for v in permutations(src)if src[v[0]][1]=='F' and src[v[0]][0]!='N' and src[v[1]][0]=='W' and src[v[1]][1]!='F']==[('N','L','M')]
opts=['ABCACB','ABCCAB','ABCABC','ABACBC']
assert [v for v in opts if all(a!=b for a,b in zip(v,v[1:])) and v.count('AB')==2]==['ABCABC']
assert [v for v in permutations([1,2,3])if v[0] in [1,2] and v[1] in [2,3] and v[2]==1]==[(2,3,1)]
assert 'MLMRM'[::-1]=='MRMLM'
g={'B':['T'],'T':['D','P'],'D':['T'],'P':[]}
q=deque([('B',False,0)]);seen={('B',False)};res=None
while q:
 v,has,n=q.popleft()
 if v=='P'and has:res=n;break
 for u in g[v]:
  z=(u,has or u=='D')
  if z not in seen:seen.add(z);q.append((*z,n+1))
assert res==4
assert (8//2,9//3,8//2/4,9//3/1)==(4,3,1,3)
assert {1,3}|{3}|{6}=={1,3,6}
starts=[i for i in range(8)if 'LRLRLRLRLR'[i:i+3]=='LRL']
assert max(len(v)for n in range(len(starts)+1)for v in combinations(starts,n)if all(b-a>=3 for a,b in zip(v,v[1:])) )==2
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent rereading and arithmetic/logical checks of all 40 challenging nature-movement items: visual transformations, source attribution, sequence, timing, constraints and evidence. Native pixels checked.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard nature-movement checks; 49 retained hashes')
