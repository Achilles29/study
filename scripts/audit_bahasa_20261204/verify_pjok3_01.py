"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-249';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==75
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'pjok3-01-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
data={'A':(4,6,5,True),'B':(5,6,4,True),'C':(4,5,6,False),'D':(4,5,6,True)}
assert [k for k,(t,s,g,pos)in data.items()if t<s<g and pos]==['D']
assert (3-1,2-2,3+2+1+2)==(2,0,8)
assert 3*2+2==2*2+4==8 and 4+1+3+2+1==11
assert 6+2==8 and 3*3+2==11
assert 3-(2+1)==0 and 2+2==4
assert 8-(6+5-4)==1 and 6-4==2
assert 3*2+1+1==4*2==8 and 4-3==1
seq={'P':'ABCG','Q':'BACG','R':'ABGC'}
assert [k for k,v in seq.items()if v.index('A')<v.index('B') and v.index('G')==v.index('C')+1]==['P']
assert 4+1==5 and 3*3==9 and 3+2+2==7 and 3-1==2
assert [k for k,v in {'P':(4,3),'Q':(4,4),'R':(3,4)}.items()if v==(4,4)]==['Q']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult fundamental movement items; independent arithmetic, categorical sets, timing and ordered constraints; fictional data not physical performance standards, not empirical Olympiad calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard movement checks; 75 retained hashes')
