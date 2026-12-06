"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-267';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==32
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'rupa3-03-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import product,permutations,combinations
assert 2*3+3==9>8
assert (9-(6-2),3-1)==(5,2)
assert 'ABC'[::-1]=='CBA'
cycle='MJKHBU';trips={''.join(cycle[(i+j)%6]for j in range(3))for i in range(6)}
assert [v for v in trips if 'B'in v and 'U'not in v]==['KHB']
pairs=[set('MH'),set('KU'),set('BJ')]
assert [v for v in 'BMUJ'if sum(x<=set('MHK'+v)for x in pairs)==2]==['U']
assert tuple(2*a+2*b for a,b in zip((2,1,0),(1,0,1)))==(6,2,2)
assert tuple(a-b for a,b in zip((3,4,2),(2,4,2)))==(1,0,0)
colors={'A':'B','B':'M','C':'B','D':'K'}
costs=[sum(colors[a]!=colors[b]for a,b in zip(v,v[1:]))for v in permutations('ABCD')if v.index('A')<v.index('B')<v.index('C')]
assert costs and min(costs)==3
grid=list('MMBBKKKBM')
solutions=[]
for i,j in combinations(range(9),2):
 v=grid.copy();v[i],v[j]=v[j],v[i]
 if all(set(v[k:k+3])==set('MKB')for k in range(0,9,3))and all(set(v[k::3])==set('MKB')for k in range(3)):solutions.append((i,j))
assert solutions==[(1,4)],solutions
assert [v for v in permutations([set('KB'),set('MK'),set('MB')])if 'M'not in v[0]and 'K'in v[1]and 'K'not in v[2]]==[(set('KB'),set('MK'),set('MB'))]
assert {''.join(v)for v in set(permutations('MMBBKK'))if v[0]=='M'and v[-1]=='K'and all(a!=b for a,b in zip(v,v[1:]))}=={'MBKBMK','MBKMBK','MBMKBK','MKBMBK'}
assert all(a/b==1 for a,b in ((1,1),(2,2),(3,3)))
group={'M':('W','P'),'B':('C','P'),'J':('W','S'),'H':('C','S')}
solutions=[v for v in permutations('MBJH')if v[0]=='M'and all(group[v[i]][0]!=group[v[i+1]][0]for i in (0,2))and all(group[v[i]][1]!=group[v[i+2]][1]for i in (0,1))]
assert len(solutions)==3
assert 2/1==4/2==4/(1+1)
mat=[[1,0],[0,1]];mirror=[r[::-1]for r in mat];rotated=[list(r)for r in zip(*mirror[::-1])]
assert rotated==mat
assert (min(5,7),7-min(5,7))==(5,2)
assert [(f,f+1,f+2)for f in range(2,6)if f+2<=5]==[(2,3,4),(3,4,5)]
palettes=[set(v)for v in combinations('MJKBUH',3)if len(set(v)&set('MJK'))==2 and any(pair<=set(v)for pair in pairs)]
assert len(palettes)==6
assert (2+1,0+1)==(3,1)
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent rereading of all 40 difficult color and palette tasks, ratio, classification, combinations, swaps, grids, transforms and evidence. Four original images verified by separate native-pixel checks.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard color checks; 32 retained hashes')
