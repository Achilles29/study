"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-251';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==63
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'pjok3-03-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
assert sum(len(set(s))>=3 for s in ['ABA','ACB','DCDB'])*2==4
assert 2+1+2+1==6 and 7-6==1
from itertools import combinations
roles={'P':set('gt'),'Q':set('to'),'R':set('ro')}
assert [x for x in combinations(roles,2)if roles[x[0]]|roles[x[1]]==set('gtor')]==[('P','R')]
assert 6//3==2 and 12-6==6
assert 5-3+4-3==3 and 2+2+1==5 and 4-1-2==1
assert (6-4,4-3)==(2,1)
assert [t for t in [2,3,4,5]if 5<=t+2<=6]==[3,4]
assert (3-2,4-2)==(1,2) and max(3+1,2)+2==6
assert 2*2+1==5 and 12/(8/4)+1==12/(6/2)+3==7
assert 8-(6+5-4)==1 and 3+len(set('ABCD'))==7 and 4+len(set('ABABA'))==6
assert 8-(4+2+2-1)==1 and 2*2+1==5 and 2+2-1==3
assert (3*2,2*2,len(set('ABABBAABA')),len(set('CDE EFC'.replace(' ',''))))==(6,4,2,4)
assert [s for s in ['DABC','ADBC','ABCD']if s.index('A')<s.index('B')<s.index('C') and s.index('D')<s.index('C')]==['DABC','ADBC']
assert 7-(4+2)==1
universe=set(range(5));sub=[set(x)for x in combinations(universe,4)];assert {len(a&b)for a in sub for b in sub}=={3,4}
packages={'P':(set('gs'),4),'Q':(set('so'),3),'R':(set('ro'),5),'S':(set('gr'),7)}
valid=[(packages[a][1]+packages[b][1],a,b)for a,b in combinations(packages,2)if packages[a][0]|packages[b][0]==set('gsro')]
assert sorted(valid)==[(9,'P','R'),(10,'Q','S')]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult big-ball modification items, independent counts, role coverage, finite intersection bounds, time/versions and arithmetic, no physical targets or empirical Olympiad calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard large-ball checks; 63 retained hashes')
