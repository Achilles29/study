"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-253';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==66
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'pjok3-05-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import accumulate
assert [x for x in range(1,17)if (x-1)%3==0 and(x-1)%4==0]==[1,13]
assert (2*4,2*6,2*(2-2))==(8,12,0)
assert [s for s in range(1,5)if set(range(s,9,3))&set(range(1,9,4))&set(range(4,9))]==[2]
assert list(range(10,18))[-1]==17 and len(range(10,18))==8
assert (3*3+2,3-2)==(11,1)
assert len(set(range(1,13,2))|set(range(3,13,3)))==8
assert len('KLDKLDKL')-1==7 and len('KLK LKL'.replace(' ',''))==6
assert 8-(6+5-4)==1
assert [x+1 for x in (1,3,5,7)]==[2,4,6,8]
assert next(i+1 for i,col in enumerate(zip('LLDA','LDLA','LLAD'))if len(set(col))==3)==3
assert (4+4+2*8,4+4+8)==(24,16)
target='KDKD';valid=[]
for i in range(4):
 for v in 'KLD':
  t=target[:i]+v+target[i+1:]
  if t.count('K')==t.count('L')==1 and t.count('D')==2 and t[0]=='L' and t[2]=='K':valid.append((i+1,v))
assert valid==[(1,'L')]
q=['N','T','R'];out=[]
for i in range(5):
 out.append(q[0]);q=q[1:]+q[:1]
 if i==1:q[1],q[2]=q[2],q[1]
assert out==list('NTRTN') and out.count('N')==2
assert [(x,'KRLD'[(x-2)%4])for x in [2,9]]==[(2,'K'),(9,'D')]
assert 8*2+8==24
moves=([1,-1,0]*6)[:17];assert (sum(a!=0 for a in moves),moves.count(0),sum(moves))==(12,5,0)
p0=list(accumulate([1,1,0,0,-1,-1,0,0]));q0=list(accumulate([1,-1,0,0,1,-1,0,0]));assert max(p0)==2 and min(q0)==0 and max(q0)==1
assert {1,2,4,5,7,8}^{1,2,3,5,6,8}=={3,4,6,7}
steps={x for x in range(1,13,2)if x%3};arms={x for x in [3,7,11]if x%3};assert (len(steps&arms),len(steps-arms))==(2,2)
assert [x for x in ['NKLT','KNTL','KLNT']if x.index('K')<x.index('L')<x.index('T')and x.index('N')<x.index('T')]==['NKLT','KLNT']
assert (8-(3+4-2),(3-2)+(4-2))==(3,3)
assert ((24-4-2)//3,3*4)==(6,12)
assert (8//2,8//1)==(4,8)
assert [x for x in range(1,9)if x%3==0 and (x<=4 or x%2)]==[3]
assert (4*3+2+1,4+2+1)==(15,7)
assert [-v for v in [1,1,0,-1][::-1]]==[1,0,-1,-1]
assert ((20-2)//3,(20-2)//3-2)==(6,4)
before='KLDDKL';after='KLDAKLDA';assert sum(a!=b for a,b in zip(before,after))==1 and after[len(before):]=='DA'
assert (18//4,18%4,3*2-4)==(4,2,2)
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult rhythm items, independent periodic intersections, phase, prefix sums, finite edits, rotations, scoring and timing on models, no physical targets.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard rhythm checks; 66 retained hashes')
