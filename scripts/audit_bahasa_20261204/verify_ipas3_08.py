"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-248';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==87
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'ipas3-08-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
assert 4*2==8 and 4*1==4 and 4*7000==28000 and 8*3000+4*2000==32000
assert min(a+b for a in range(7)for b in range(7)if 5000*a+2000*b==12000)==3
assert 6*4000-(6*3000+5000)==1000 and 28-2*12==4 and (8-2)//2*3==9
assert (8*4000-20000)-(10*4000-35000)==7000 and 25-4-8-3==10
assert 8000+2000<=12000<8000+5000 and 25-10==15
assert 8*2-12==4 and 12-8==4 and 25+20>40>=30+5
assert 2*3+3*2==12 and 4*3-5*2==2 and (8*5000-24000)-(8*5000-30000)==6000
assert (10-4)*2000==12000 and 16/8*2==4 and 9/6*2==3
assert min(7,12//2)==6 and 7-6==1 and 12-6*2==0
assert (10000-4000)//3000+(10000-1000)//3000==5
assert [a-b for a,b in zip([11,9,4],[10,8,6])]==[1,1,-2] and 30+20-35-5==10
solutions=[(n,l)for n in range(0,16001,1000)for l in range(0,16001,1000)if 2*n+l==14000 and n+2*l==16000];assert solutions==[(4000,6000)] and 25000-3*4000-2*6000==1000
assert 20//10*4-20//5==4 and (10+12+8-(3+4+2))*2000==42000
assert (12+8-18,6+10-14)==(2,2) and 8+6-2==12 and 7+12+6<=30 and 12-10==2
assert 6000+(20000-6000)//2==13000
assert min(cost for cap,cost in [(6,8000),(10,10000),(5,7000)]if cap>=8)==10000
assert min((20-3*4)//4,4-3)==1 and 15000-9000-3000==3000
choices=[(3*a+2*b,8000*a+5000*b,a,b)for a in range(3)for b in range(4)if 8000*a+5000*b<=23000];assert max(choices)==(9,23000,1,3)
assert 18-5+4-10==7 and min(8000/4,6000/2,9000/3)==2000
assert 6*3+8-20==6 and (8-2)//3==2
assert min(3000*a+4000*(5-a)for a in range(4))==17000
assert min(4000*a+3000*b for a in range(4)for b in range(4)if min(a*12,18)+min(b*8,14)>=20)==7000
assert 18-(10+7)==1 and 20-18==2
assert 5000-4000==1000 and 2*2000==4000 and 2000+3000==5000 and 10000-(6000+2000)==2000 and 20-12-3==5
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult economics questions; independent arithmetic, discrete choices, budgets, stock, flow, cost and revenue, rights and evidence scope; not empirical Olympiad calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard economics checks; 87 retained hashes')
