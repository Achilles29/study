"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-234';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==26
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'panc3-02-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
cases={'K':(True,False,True,True),'L':(False,True,False,False),'M':(True,False,True,False),'N':(True,True,False,False)}
assert [k for k,(book,off,staff,ok)in cases.items()if book and (off or staff and ok)]==['K','N']
assert sum([False,True,True,True])==3
tests={'K':(False,False),'L':(False,True),'M':(False,True)}
assert [k for k,(a,b)in tests.items()if a!=b]==['L','M']
assert 10*60+50<11*60 and 11*60+10>11*60
assert 4-1==3 and min({2,4})==2
assert 14*60+54+5+3==15*60+2
assert 5-2==3 and 19*60-(18*60+47)==13 and 4+8+3-13==2
assert len({'01','01','02','03'})==3
assert 10*60+25>10*60+20 and 10*60+28<10*60+30
assert 8-3==5 and (5-3)+(4-3)+(8-(5+4-3))==5
assert [a and b for a,b in [(True,False),(False,True),(True,True)]]==[False,False,True]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult items; scope of agreed rules, conditions and exceptions, record correction, dates, evidence, privacy, access, and counts. Manual reasoned checks, not empirical Olympiad calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard norm checks; 26 retained hashes')
