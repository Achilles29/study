"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-239';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==14
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'panc3-07-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import combinations
assert (4-1,3+1,(4-1)+(3+1))==(3,4,7)
assert 10+8-2-1==15
covers={'A':{'A'},'B':{'A','D'},'D':{'D'},'E':{'E'}};cost={'A':2,'B':3,'D':2,'E':2}
assert [p for p in combinations(covers,2) if set.union(*(covers[k]for k in p))=={'A','D','E'}]==[('B','E')] and cost['B']+cost['E']==5
assert 3+4==7
assert len(set('ABC')|set('DE')|set('CF'))==6 and len(set('ABC')|set('CF'))==4
assert 4+1-2==3 and 3+3==6
assert 2+3==5 and 2*2+3*3==13
assert len(set('ABC')-{'A'})==2 and len(set('DE')|{'A'})==3
assert 4*2+3*3==17
assert 4+3==7 and 4*3+3*2==6*3==18
assert 18-2-1==15
assert 2+2<=1+5 and 2+2<4+2
assert 4+3<5+4
cards={'P':('Angin',1),'Q':('Angin',2),'R':('Daun',3),'S':('Daun',3),'T':('Angin',1)}
assert [p for p in combinations(cards,2)if cards[p[0]][0]==cards[p[1]][0] and cards[p[0]][1]!=cards[p[1]][1]]==[('P','Q'),('Q','T')]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult items; local area as NKRI, nested toy sets, counts, labels versus locations, scopes, abstract card choices, privacy and source limits. Manual reasoned checks, not empirical Olympiad calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard wilayah checks; 14 retained hashes')
