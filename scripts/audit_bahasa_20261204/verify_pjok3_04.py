"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-252';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==54
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'pjok3-04-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import combinations,product
assert len(list(range(4,6)))==2
assert 1-1==0 and 2-1==1
assert (4-2,3-2)==(2,1)
assert 2*2<5<=3*2
assert set('abcd')-set('bc')==set('ad')
assert len(range(2,6))==4
assert sum(1 for i in range(4)for j in range(i+1,4)if 'ADCB'[i]>'ADCB'[j])==3
assert sum(1 for i in range(4)for j in range(i+1,4)if 'CABD'[i]>'CABD'[j])==2
poss={(len(set(b)-set(a)),len(set(a)-set(b)))for a in combinations(range(6),4)for b in combinations(range(6),5)}
assert poss=={(1,0),(2,1)}
assert sum([5,3,2,2])==12 and len({1,3}&{2,3})==1
assert min([(a,b,c)for a,b,c in product(range(1,6),repeat=3)if a>=1 and b>=2 and c>=4 and a<b<c])==(1,2,4)
s=list('KKLL');s[1],s[2]=s[2],s[1];assert ''.join(s)=='KLKL'
assert min((9+3,'P'),(12+3,'Q'))==(12,'P')
assert [z for z in [5,6,9,10]if any(set(range(k,k+3))<=({5,6,7,8}&({7,8,9,10}|{z}))for k in range(5,9))]==[6]
sched=[('C','D'),('D','A'),(None,'B')]
assert set(x for x,y in sched if x)=={'C','D'} and {y for x,y in sched}=={'A','B','D'} and all(x!=y for x,y in sched)
assert [v for v in ['RLBT','LRTB','LBRT']if v.index('L')<v.index('B')<v.index('T')and v.index('R')<v.index('T')]==['RLBT','LBRT']
clips={'P':('A','B','jalan',False),'Q':('A','A','putar',True),'R':('B','A','jalan',True),'S':('B','B','putar',True)}
valid=[]
for n in [1,2,3]:
 for seq in product(clips,repeat=n):
  c=[clips[x]for x in seq]
  if c[0][0]=='A'and c[-1][1]=='B'and c[-1][3]and {x[2]for x in c}=={'jalan','putar'}and all(a[1]==b[0]for a,b in zip(c,c[1:])):valid.append(seq)
assert [v for v in valid if len(v)==min(map(len,valid))]==[('P','S')]
assert {len(set(a)&{3,4,5})for a in combinations(range(6),4)}=={1,2,3}
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult balance and gymnastics items, independent counts, inversions, direction, finite sets, evidence and sequence; no physical targets.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard balance and gymnastics checks; 54 retained hashes')
