"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-246';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==85
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'ipas3-06-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import permutations
roles={'adult':set('ipb'),'Dewi':set('pb'),'Bimo':{'b'}}
assert [a for a in permutations('ipb')if all(t in roles[k]for k,t in zip(roles,a))]==[('i','p','b')]
assert 17*60-(10+5+10)==16*60+35 and 2*15-4*5==10
available={'N':(0,20),'R':(0,40),'T':(20,60)}
assert [a for a in permutations('NRT')if all(available[c][0]<=i*20 and (i+1)*20<=available[c][1]for i,c in enumerate(a))]==[tuple('NRT')]
assert 6+5-3==8 and 10-8==2
assert max([20,20,20])-min([20,20,20])==0 and max([10,20,30])-min([10,20,30])==20
assert 2012+4+2==2018
skills={'A':set('bp'),'B':set('bs'),'C':set('pa'),'D':{'s'}}
assert [a for a in permutations('bpsa')if all(t in skills[k]for k,t in zip(skills,a))]==[tuple('pbas')]
assert 10+10+30+15-60==5 and max(8,5)+4+1==13
assert 2020-2018==2 and 15+10+20==45
assert 18*60+30+20==18*60+50 and 30+15+10==55
assert 5+15==20 and max(5+10,max(5,5)+3)==15 and 15+25==40 and 40-35==5
cover={'P':set('mb'),'Q':set('mp'),'R':set('bs')}
assert [p for p in [('P','R'),('Q','R'),('P','Q')]if cover[p[0]]|cover[p[1]]==set('mbps')]==[('Q','R')]
assert 15*60+45+10==15*60+55 and 15*4==20*3==60
assert 10+5+15==30 and 2+1+2==5 and 12-(2+1)==9 and 3-1==2
assert (2020-2,2020+1,2020+1-(2020-2))==(2018,2021,3)
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult family-role questions; independent kinship, arithmetic, allocation, coverage, time, dates, rights and evidence reasoning, not empirical Olympiad calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard family-role checks; 85 retained hashes')
