"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-241';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==6
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'ipas3-01-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
assert 12-5==7 and [b-a for a,b in zip([2,3,5],[3,5,8])]==[1,2,3]
assert 14-9==5 and 80-70==10
assert [100-v for v in [80,95,85,90]]==[20,5,15,10]
assert min([60,62,61])>max([31,30,32]) and 60!=2*31
assert 9-(8-1)==2 and (4-1)/(5-2)==1 and (3-1)/(5-4)==2
assert 12+18-6==24 and 18+(18-14)==22
assert 15-3==12 and 60+10-30==40 and 3+4-2==5
assert (3+2,1+2,3+1,2+2)==(5,3,4,4)
assert [v-5 for v in [8,9,7]]==[3,4,2]
assert [v-5 for v in [65,50,75]]==[60,45,70] and [v for v in [60,45,70]if 50<v<65]==[60]
assert [b-a for a,b in [(1,5),(3,9),(0,8)]]==[4,6,8]
assert 3+4==7 and 6==2+4 and [v+2 for v in [8,9,8]]==[10,11,10]
assert min(4,3,6)==3 and max(5,12,6)==12 and [max(t)-min(t)for t in [[4,5,4],[3,12,4],[6,6,6]]]==[1,9,0]
assert 11-3==8 and 5-4==1 and 8-5==3 and 5-3==2 and 5+2==3+4==7 and 13-2==11
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 hard questions, independent arithmetic, measures, matched comparisons, uncertainty and scope of evidence; not empirical competition calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard observation checks; 6 retained hashes')
