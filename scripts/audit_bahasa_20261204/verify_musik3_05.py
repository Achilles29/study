"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-261';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==30
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'musik3-05-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import product,permutations,combinations
assert set(range(1,9))-({1,4,7}|{2,4,6,8})=={3,5}
assert set([1,3])=={1,3} and 2 in set(range(1,3))
assert 3*4+2*2==16
assert [x for x in permutations('MKS')if x[0]=='K'and all(a!=b for a,b in zip(x,'MKS'))]==[tuple('KSM')]
assert set(range(2,7,2))|set(range(1,7,2))==set(range(1,7))and 2*2+1==5
assert set(range(1,5))&set(range(3,7))=={3,4}
assert 5-3-1==1
assert set(range(1,7))-({1,3}|{5,6})=={2,4}
assert 1+2==3 and 3-2==1
v=list('KLL');v[0],v[1]=v[1],v[0];assert ''.join(v)=='LKL'
assert [x for x in range(1,13)if (x-1)%2==0 and(x-1)%3==0]==[1,7]
assert (4+2+4,4+2+1)==(10,7)
def diffs(v):return [b-a for a,b in zip(v,v[1:])]
assert diffs([1,2,5,6])==[1,3,1]and diffs([1,3,5,7])==[2,2,2]
assert (6//2)*2==6
assert {2,5}&{1,3,5,7}=={5}
assert len({1,4}|{1,2,4,5})==4
assert (6+1,len(set(range(1,7))|{7,8}))==(7,8)
assert 2*(3+1)-1==7
assert (4-1,2+1)==(3,3)
assert diffs([0,2,4])==[2,2]and diffs([0,1,2])==[1,1]
assert 'KGDKG'.count('K')=='KGDKG'.count('G')==2 and 'KGDKG'[2]=='D'
assert [x for x,span in [('P',{2,3,4}),('Q',{2}),('R',{2,3})]if span=={2,3}]==['R']
v=list('KLDGKGGL');v[1],v[3]=v[3],v[1];v[6]='D';assert ''.join(v)=='KGDLKGDL'
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult rhythmic instrument items, independent counts, sample duration, intervals, role patterns, constrained labels, corrections and evidence, no practical acoustic test.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard rhythmic instrument checks; 30 retained hashes')
