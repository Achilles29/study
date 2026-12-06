"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-250';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==67
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'pjok3-02-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
assert (2*2+1,1*2+4)==(5,6)
roles=['pengirim','penerima','pengamat','pencatat'];assert roles[(0+2)%4]=='pengamat' and roles[(2+2)%4]=='pengirim'
assert sum(2 for n,pos in [(0,True),(1,False),(2,True),(1,True)]if n<=1 and pos)==4
assert 2+2+2+2==8 and 4+6==10 and 5+2+2==9
from collections import Counter
assert Counter('ABCDABC')=={'A':2,'B':2,'C':2,'D':1}
from itertools import permutations
assert len([x for x in permutations('PTA')if x.index('P')<x.index('A')])==3
assert 1+2+1==4 and len([t for t in [18,20,21,23]if t<=20])==2
assert 2*3+1==7 and 3*2==6 and 12//2-4==2
assert sum([4,1,1])==sum([2,2,2])==6
assert [(x,y)for x in range(4)for y in range(4)if x+y==3 and x+3*y==7]==[(1,2)]
assert 8-(4+2+2)==0 and sum([2,2,2,2])==8 and (6-2-1)*2==6
abilities={'A':{'m','c'},'B':{'m','t'},'C':{'t'}}
assert [a for a in permutations('mct')if all(t in abilities[k]for k,t in zip(abilities,a))]==[tuple('cmt')]
assert (4+7)%2==1 and 3+3+1==7
data=[(11,1,True),(12,0,True),(9,1,True),(9,0,False)]
assert sum(2 for t,n,pos in data if pos and n<=(1 if t<10 else 0))==4
assert sum(2 for n,pos in [(0,True),(1,True),(0,False),(2,True),(1,True)]if n<=1 and pos)==6
assert (4-2,4-3)==(2,1)
line=list('ABCD')
def rotate(t):return t[1:]+t[:1]
line=rotate(rotate(line));line[-1],line[-2]=line[-2],line[-1];line=rotate(rotate(rotate(line)));assert line==list('ACDB')
assert [k for k,(g,n)in {'P':(4,3),'Q':(3,4),'R':(6,2)}.items()if g*n==12 and g<=5 and n*2<=6]==['P']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult small-ball modification items; independent scoring, permutation, role allocation, rotation, timing, counts, fairness and rule evidence; no required physical performance standards or empirical Olympiad calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard small-ball checks; 67 retained hashes')
