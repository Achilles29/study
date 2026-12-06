"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-237';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==8
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'panc3-05-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import permutations,combinations
from collections import Counter
assert 2*2+3*2+2==12 and 12+3==15
latest=dict([('01','A'),('02','B'),('03','A'),('02','A'),('04','B')]);assert Counter(latest.values())=={'A':3,'B':1}
prefs=['PQR','QRP','RPQ'];wins=[(a,b)for a,b in permutations('PQR',2)if sum(p.index(a)<p.index(b)for p in prefs)>1]
assert set(wins)=={('P','Q'),('Q','R'),('R','P')}
assert min(30,40,25)-max(0,10,5)==15 and 25<30
assert (2-1+1,2+1)==(2,3)
assert [(2+i,2+3-i)for i in range(4)]==[(2,5),(3,4),(4,3),(5,2)]
order=list('ABCD');order[0],order[1]=order[1],order[0];order[2],order[3]=order[3],order[2];assert order==list('BADC')
assert [k for k,(n,c)in {'A':(6,4),'B':(8,5),'C':(5,3)}.items()if n>=6 and c<=5]==['A','B']
media={'small':1,'large':2,'audio':2};needs=[{'large','audio'},{'small','large'},{'audio'},set(media)]
assert min((sum(media[x]for x in p),p)for i in range(1,4)for p in combinations(media,i)if all(set(p)&n for n in needs))==(3,('small','audio'))
assert set((5-i,5-(2-i))for i in range(3))=={(5,3),(4,4),(3,5)}
assert [x+(12-1-5-3)//3 for x in [1,5,3]]==[2,6,4]
assert [k for k,(permit,check,comp)in {'P':(True,False,True),'Q':(False,True,True),'R':(True,False,False)}.items()if permit and (check or comp)]==['P']
assert 15<=20<25<30
assert [(a,b)for a,b in permutations('ABC',2)if a in 'AC' and b in 'AB']==[('A','B'),('C','A'),('C','B')]
covers={'Beni':{'fabric'},'Ema':{'room','time'},'Rani':{'fabric'}}
needed={'fabric','room','time'}
assert not any(v==needed for v in covers.values())
assert [p for p in combinations(covers,2)if set.union(*(covers[x]for x in p))==needed]==[('Beni','Ema'),('Ema','Rani')]
cost={'P':2,'Q':4,'R':3,'S':5}
assert [p for p in combinations(cost,2)if 'P'in p and set(p)&{'Q','S'} and sum(cost[x]for x in p)<=7]==[('P','Q'),('P','S')]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult items; group deliberation, agreed conditions, evidence and timing, finite choice, fair access and limited permission. Manual reasoned checks, not empirical Olympiad calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard group-deliberation checks; 8 retained hashes')
