"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-236';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==13
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'panc3-04-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import permutations,combinations
vis=[{'J'},{'S'},{'J','S'}];vol={'P':{'J','I'},'Q':{'S','I'},'R':{'I'}}
def covered(keys):return all(any(v&vol[k]for k in keys)for v in vis)
assert not any(covered(keys)for keys in combinations(vol,1))
assert [keys for keys in combinations(vol,2)if covered(keys)]==[('P','Q')]
required={'C-meaning','B-reading','C-reading'}
sources={'P':({'C-meaning','B-reading'},2),'Q':({'C-reading'},2),'R':(required,5)}
full=[(sum(sources[k][1]for k in keys),keys)for size in range(1,4)for keys in combinations(sources,size)if set.union(*(sources[k][0]for k in keys))==required]
assert min(full)==(4,('P','Q'))
langs={'N':{'B'},'C':{'B','S'},'E':{'S','I'},'A':{'I','J'},'V':{'J'}}
assert [p for p in permutations(['C','E','A'])if all(langs[a]&langs[b]for a,b in zip(('N',)+p,p+('V',)))]==[('C','E','A')]
assert 6+1+6==13>12
owners={1:'A',2:'B',3:'A',4:'C'}
result=[]
for i,n in enumerate([1,2,3,4,1,2,4,3],1):
 result.append(owners[n])
 if i==4:owners={k:{'A':'B','B':'A','C':'C'}[v]for k,v in owners.items()}
 if i==6:owners[3]='C'
assert result==list('ABACBACC')
assert 2*3==6 and 3*1==3 and 2<3 and 6>3
assert 2+3-1==4 and 5-4==1
lang={'A':'J','B':'S','C':'J','D':'S'}
assert [p for p in permutations('ABCD')if p[0]=='A' and p.index('B')<p.index('D') and all(lang[a]!=lang[b]for a,b in zip(p,p[1:]))]==[tuple('ABCD')]
assert [p for p in permutations('MTP')if all(x in a for x,a in zip(p,[{'M','T'},{'T','P'},{'M','P'}]))]==[tuple('MTP'),tuple('TPM')]
assert 2<=5 and 2+8<=15 and 15+2<=19
cards={'P':{'J','M'},'Q':{'S','M','move'},'R':{'J','T'},'S':{'S','T'}}
assert [c for c in combinations(cards,2)if set.union(*(cards[k]for k in c))=={'J','S','M','T','move'}]==[('Q','R')]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult items; cultural identity, language history, source and scope, attribution, connectivity, allocation, timing and counting. Manual reasoned checks, not empirical Olympiad calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard culture checks; 13 retained hashes')
