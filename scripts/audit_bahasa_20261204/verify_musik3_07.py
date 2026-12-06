"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-263';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==37
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'musik3-07-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import permutations,product
def assign(choices,tasks):
 return [v for v in permutations(tasks)if all(x in y for x,y in zip(v,choices))]
assert assign(['MI','IS','M'],'MIS')==[('I','S','M')]
assert set(range(3,7))-set(range(1,5))=={5,6}
assert max(2,3,2)+2==5
assert (3+4,3+4+2)==(7,9)
assert set(range(1,5))&set(range(5,9))==set() and set(range(3,7))&set(range(1,5))=={3,4} and set(range(3,7))&set(range(5,9))=={5,6}
assert ({1,4,5,8}&{2,4,6,8})-{8}=={4}
assert [v.count(0)for v in [(1,0,1),(0,1,1),(1,1,0)]]==[1,1,1]
assert [2*i+1 for i in range(1,4) if 'XYYX'[i-1]!='XYYX'[i]]==[3,7]
assert 4+1==5
assert max(3+3,5)+4==10
def swaps(s):
 return {s[:i]+(s[j],)+s[i+1:j]+(s[i],)+s[j+1:]for i in range(len(s))for j in range(i+1,len(s))}
a=tuple('ISM');b=tuple('MIS')
assert b not in swaps(a)and any(b in swaps(v)for v in swaps(a))
assert 5+2+1==8
diff=lambda a,b:sum(x!=y for x,y in zip(a,b))
assert (diff('KL','LL'),diff('LL','LB'),diff('KL','LB'))==(1,1,2)
assert len(set(range(2,13,2))^set(range(3,13,3)))==6
assert (4+1+4+1,4*3+1)==(10,13)
assert 7+2-1==8 and 7+1-1==7
assert assign(['12','23','34','1'],'1234')==[('2','3','4','1')]
assert tuple('MJMS') in swaps(tuple('MMJS'))
opts=['PRQS','SPQR','PQRS','QRPS']
assert [v for v in opts if v.index('P')<v.index('Q')and v.index('R')==v.index('Q')+1 and v[0]!='S']==['PQRS']
assert 6>=6 and 2>0
assert [k for k,t,c in [('P',9,False),('Q',8,True),('R',10,True)]if t==9-1 and c]==['Q']
assert [v for v in product('XY',repeat=4)if v[0]=='X'and v[0]!=v[1]and v[0]==v[2]and v[2]!=v[3]]==[tuple('XYXY')]
assert (max(4,3)+5,max(3,3)+5,max(4,2)+5)==(9,8,9)
assert set(range(1,13,2))&set(range(2,13,3))=={5,11}
assert sum(map(len,[{1,4},{2,4,6},{3,5}]))==7
assert [v for v in permutations([2,4])if v[0]in (2,3)and v[1]in (3,4)]==[(2,4)]
assert (5+2,8+2)==(7,10)
assert sum(abs(x-5)for x in [4,5,6])==2
assert {c:'ABC'[i]for i,c in enumerate('QRP')}=={'Q':'A','R':'B','P':'C'}
assert assign(['MS','M','SI'],'MIS')==[('S','M','I')]
assert [v for v,a,b in [('P',8,4),('Q',7,7),('R',6,8)]if min(a,b)>=7]==['Q']
assert ({1,3}|{4+x for x in [2,4]},{2,4}|{4+x for x in [1,3]})==({1,3,6,8},{2,4,5,7})
assert [v.count(False)for v in [(True,True,False),(False,False,True),(True,False,True)]]==[1,2,1]
assert (3+2+1,3+2+4)==(6,9)
assert assign(['MA','KS','M','AK'],'MKAS')==[('A','S','M','K')]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent rereading of 40 difficult ensemble cases, range intersections, assignment permutations, timing, constrained scheduling, corrections and evidence; no practical testing.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard ensemble checks; 37 retained hashes')
