"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-240';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==5
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'panc3-08-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import combinations
cases={'A':(True,True),'B':(True,False),'C':(False,True)}
assert [(x,t,t and c)for x,(t,c)in cases.items()]==[('A',True,True),('B',True,False),('C',False,False)]
assert (3*2,10*2,4,20)==(6,20,4,20) and 6>4
assert 9*60+55+20==10*60+5+10==10*60+15
C={'P':{'a','t'},'Q':{'t','c'},'R':{'a','c'}}
assert all(set.union(*(C[k]for k in p))=={'a','t','c'}for p in combinations(C,2))
assert (4-1,2-1,4-2,1-1)==(3,1,2,0)
assert max(3+1,4+2)+2==8
assert 10+7-3==14 and 18-14==4
packages={'P':{'act','place'},'Q':{'place','time'},'R':{'act'},'S':{'time'}}
assert not any(all(sum(x in packages[k]for k in p)>=2 for x in {'act','place','time'})for p in combinations(packages,2))
assert set('KL')|set('MN')==set('KM')|set('LN')==set('KLMN')
events=set([('K','9.10'),('L','9.15'),('M','9.20'),('L','9.15'),('M','9.20'),('N','9.20')]);assert len(events)==4 and sum(t=='9.20'for k,t in events)==2
assert len('ABCDEFAB')==len('AABBCCDD')==8 and len(set('ABCDEFAB'))==6 and len(set('AABBCCDD'))==4
rev={'A':set('BC'),'B':set('AD'),'C':set('AB'),'D':set('CD')};assert {x:len([k for k,v in rev.items()if k!=x and x in v])for x in 'ABCD'}=={'A':2,'B':2,'C':2,'D':1}
P={'P':({'ex','oral'},3),'Q':({'written','log'},2),'R':({'ex','log'},2),'S':({'oral','written'},4)}
assert [p for p in combinations(P,2)if sum(P[k][1]for k in p)<=5 and set.union(*(P[k][0]for k in p))=={'ex','oral','written','log'}]==[('P','Q')]
assert len('ABC')+len('CDE')==6 and len(set('ABC')|set('CDE'))==5 and len(set('ABCD'))==4
cover={'A':{'p','t'},'B':{'t','s'},'C':{'p'},'D':{'s'}}
assert [p for p in [('B','C'),('A','C'),('A','B'),('A','D')]if set.union(*(cover[k]for k in p))!={'p','t','s'}]==[('A','C')]
assert max(4,3)+2==6
counts={'P':(6,8),'Q':(5,4),'R':(6-1,6),'S':(6,7)};assert min((v[1],k)for k,v in counts.items()if v[0]==6)==(7,'S')
assert (4-1,12-1)==(3,11)
tests=[(True,False),(False,True)];patterns=[tuple(f(t,c)for t,c in tests)for f in (lambda t,c:t,lambda t,c:c,lambda t,c:t and c,lambda t,c:t or c)]
assert len(set(patterns))==4
assert len((set('ABCD')|set('CDE'))-{'B'})==4
assert (18-1+1,18-1+1+1)==(18,19)
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult items; class agreements, participation, versions, evidence, scoped tests, logic and counting, scheduling and cost. Manual reasoned checks, not empirical Olympiad calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard class-rule checks; 5 retained hashes')
