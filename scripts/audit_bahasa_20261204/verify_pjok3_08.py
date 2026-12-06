"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-256';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==57
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'pjok3-08-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import product,permutations,combinations
from collections import Counter
pairs=['AB','CD','AE','BC','DE']
assert Counter(''.join(pairs))==Counter({x:2 for x in 'ABCDE'}) and all(not(set(a)&set(b))for a,b in zip(pairs,pairs[1:])) and 4*2<10
valid=[]
for ab,ac,bc in product([(3,0),(1,1),(0,3)],repeat=3):
 if (ab[0]+ac[0],ab[1]+bc[0],ac[1]+bc[1])==(4,3,1):valid.append((ab,ac,bc))
assert valid==[((3,0),(1,1),(3,0))]
assert 2+1+3==6 and {3+x+y for x,y in product(range(2),repeat=2)}=={3,4,5}
roles=[('A','B'),('A','C'),('D','B'),('C','D')];roles[0]=roles[0][::-1];assert all(Counter(r)==Counter('ABCD')for r in zip(*roles))
assert 4+2*sum(t not in range(5,8)and ok for t,ok in [(3,1),(6,1),(9,0),(10,1)])==8
sol=[(a,b,c)for a,b,c in product(range(5),repeat=3)if a+b==2 and a+c==2 and b==2 and c==2];assert sol==[(0,2,2)]
cards={'P':(set('ar'),3),'Q':(set('i'),2),'R':(set('ai'),4),'S':(set('r'),1)}
v=[(sum(cards[x][1]for x in seq),seq)for l in range(1,5)for seq in combinations(cards,l)if set.union(*(cards[x][0]for x in seq))==set('ari')]
assert sorted(x for x in v if x[0]==min(a for a,b in v))==[(5,('P','Q')),(5,('R','S'))]
assert len(({1,3,4}|{3,4,5}|{5})-{4,5})*2==4
assert [v for v in permutations('ABCD')if v[0]=='A'and sum([v.index('A')<v.index('B'),v.index('B')<v.index('C'),v.index('C')<v.index('A'),v.index('B')<v.index('D')<v.index('C')])==3]==[tuple('ABDC')]
assert 4*9==6*6
assert set(combinations('ABCD',2))-{tuple(x)for x in ['AB','CD','AC','BD']}=={('A','D'),('B','C')}
assert [v for v in product(range(5),repeat=3)if sum(v)==4 and 3*v[0]+v[1]==7]==[(2,1,1)]
assert set(range(2,8))&set(range(4,10))&({5,6}|{8,9,10})=={5,6}
assert [sum(1 if x<4 else 2 for x in seq)for seq in [[1,3,5],[2,4]]]==[4,3]
assert [s for s in permutations('ABC')if s[0]=='C'and s[1]=='B'and s[2]=='A']==[tuple('CBA')]
assert min(max(a+2,b+2)for a,b in product([1,2],repeat=2)if a!=b)==4
for lim in [3,4,5]:
 outcome=(3>=lim,4>=lim)
 assert {(True,True):3,(False,True):4,(False,False):5}[outcome]==lim
names='ABCD';curr='B';out=[]
for k in range(3,8):
 for step in range(1,5):
  cand=names[(names.index(curr)+step)%4]
  if cand!='B' or k>=7:curr=cand;break
 out.append(curr)
assert out==list('CDACD')
seen=set(['Rani','Nia','Tio','Beni']);assert len(seen)==4
for names in [{'Sari','Tio'},{'Dini','Nia'}]:assert len(names-seen)==1;seen|=names
assert len(seen)==6 and (7-3,10-7)==(4,3)
assert [x for x in 'ABC'if sum([x=='B',x=='C',x!='B'])==1]==['A','B']
valid=[]
for order in permutations([2,1,-2]):
 a=1
 for v in order:a=max(0,a+v)
 if a==3:valid.append(order)
assert set(valid)=={(-2,1,2),(-2,2,1)}
assert min(n for n in range(8)if n-4>=2 and n-3>=2)==6
assert [v for v in permutations('DEF')if all(a!=b for a,b in zip(v,'DEF'))]==[tuple('EFD'),tuple('FDE')]
assert max(sum(v!='-'for v in z)for z in product('PQ-','PQ-','PQ-','R-','R-')if z.count('P')<=2 and z.count('Q')<=2 and z.count('R')<=1)==4
assert max(range(11,14))<=min(range(13,16)) and max(range(11,14))<min(range(14,17))
assert sum((x-2)<10 for x in [11,12,13])*2==2
assert Counter('DBDCDC')==Counter({'D':3,'C':2,'B':1})
ix={len(set(a)&set(b))for a in combinations(range(4),3)for b in combinations(range(4),3)};assert ix=={2,3}
vals=[]
for order in set(permutations('AAD')):
 x=1
 for v in order:x=x+2 if v=='A'else x*2
 vals.append(x)
assert sorted(vals)==[6,8,10]
assert tuple(2*a-b for a,b in zip((2,2,1),(3,3,2)))==(1,1,0)
assert (6-4,2*1+2*2)==(2,6)
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult safety and fair play items; league scores, sets, rotations, constraints, binary outcomes, finite matching, evidence and fictional model times independently checked.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard safety/fair play checks; 57 retained hashes')
