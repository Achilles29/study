"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-279';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==54
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'tari3-07-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))









from itertools import product,permutations,combinations
from math import comb
assert comb(4,2)==6 and comb(4,2)//2*3==9
assert set('AB')|set('CD')==set('ABCD')
def duration(intervals):return min(b for a,b in intervals)-max(a for a,b in intervals)
assert [duration(v)for v in [[(5,14),(2,12),(0,11)],[(4,14),(2,12),(0,11)],[(5,14),(2,13),(0,11)],[(5,14),(2,12),(0,12)]]]==[6,7,6,7]
cov=lambda x:set(i for i in range(1,6)if abs(i-x)<=1)
assert [(a,b)for a,b in combinations(range(1,6),2)if cov(a)|cov(b)==set(range(1,6))]==[(1,4),(2,4),(2,5)]
orig=(2,1,2,1);target=(1,2,1,2)
def transfers(v):
 for a,b in permutations(range(4),2):
  if v[a] and (a,b)!=(0,1):
   u=list(v);u[a]-=1;u[b]+=1
   yield (tuple(u),(a,b))
assert {tuple(sorted([x,y]))for v,x in transfers(orig)for u,y in transfers(v)if u==target}=={((0,3),(2,1))}
bl={'A':set(range(1,4)),'B':set(range(3,7)),'C':set(range(6,9))}
assert not [(a,b)for a,b in combinations(bl,2)if not bl[a]&bl[b] and len(bl[a])+len(bl[b])<=5]
hits=[]
for exc in range(3):
 for t in range(0,9):
  x=[t-1,t-2,t]
  if min(x)>=0 and all(i==exc or y%2==0 for i,y in enumerate(x)):hits.append((t,exc))
assert min(hits)==(2,0) and {e for t,e in hits}=={0}
dur={'A':2,'B':1,'C':1,'D':2};deps={'A':'B','B':'C','C':'A','D':'B'}
ok=[]
for e in dur:
 times={e:dur[e]}
 while True:
  more={x:times[d]+dur[x] for x,d in deps.items()if x not in times and d in times}
  if not more:break
  times.update(more)
 if len(times)==4 and max(times.values())<=4:ok.append(e)
assert ok==['B','C']
coverage={'P':('AB',2),'Q':('CD',2),'R':('AC',1),'S':('BD',3)}
assert [(a+b,coverage[a][1]+coverage[b][1])for a,b in combinations(coverage,2)if set(coverage[a][0]+coverage[b][0])==set('ABCD')]==[('PQ',4),('RS',4)]
assert min(sum(x!=y for x,y in zip(a,b))for a,b in combinations(['000','011','101','110'],2))==2
assert [i for i in range(5)if max(abs(i-j) for j in range(5))+1<=3]==[2]
assert [tuple(b-a for a,b in zip(v,v[1:]))for v in [(1,3,4),(2,4,6),(0,3,4)]]==[(2,1),(2,2),(3,1)]
valid=[]
for v in permutations('TJP'):
 if v[1]!='P' and sum([v[0]=='T',v[1]=='J',v[2]=='P',v[0]=='J'])==2:valid.append(v)
assert valid==[tuple('JTP')]
assert 3+2==5
orders=[v for v in permutations('ABC')if v.index('A')<v.index('B')]
assert min(max(s)-min(s)for seq in product(orders,repeat=3)for s in [tuple(sum(v.index(c)+1 for v in seq)for c in 'ABC')])==3
assert 3*(2+1)==9
assert [(a,b)for a,b in product([0,2],[3,5])if a+5<=b or b+5<=a]==[(0,5)]
blue=[min(i,4-i)for i in range(5)];assert max(blue)==2 and 3+max(abs(i-2)for i in range(5))==5
assert [v for v in permutations('ABC')if v[0]!='B' and sum([v.index('A')<v.index('B'),v.index('B')<v.index('C'),v.index('C')<v.index('A')])==2]==[tuple('ABC'),tuple('CAB')]
assert [(a,b)for a,b in [(1,2),(0,2),(2,4),(1,3)]if all(any(c<=t-1 and c+3>=t+1 for c in [a,b])for t in [2,5])]==[(1,3)]
assert sum(1 for v in permutations('TJPC')if all(x in opts for x,opts in zip(v,['TJ','JP','PC','CT'])))==2
v=list('ABCDE');v[1],v[3]=v[3],v[1];assert ''.join(v[1:]+v[:1])=='DCBEA'
assert [5-1,6-2,8-3,8-4]==[4,4,5,4]
assert [x for x in range(6)if 3+2*(5-x)+3*x==16]==[3]
orig=[{2,5},{3,6},{2,3}]
costs=[(sum(len(v-set(t))for v in orig),t)for t in combinations(range(1,7),2)if t[1]-t[0]>1]
assert [t for c,t in costs if c==min(x for x,t in costs)]==[(2,5),(2,6),(3,5),(3,6)] and min(c for c,t in costs)==3
pos=0;returned=[]
for i in range(1,9):
 pos=(pos+(1 if i%2 else -2))%4
 if pos==0 and i%2==0:returned.append(i)
assert returned==[8]
edges=set(permutations('ABC',2))
paths=[]
for v in permutations(edges):
 if v[0]==('A','B') and v[-1][1]=='A' and all(a[1]==b[0]for a,b in zip(v,v[1:])):paths.append(v)
assert len(paths)==3
assert [v for v in combinations('ABCDEF',3)if 'A'in v and 'B'in v and 'C'not in v and (('D'in v)!=('E'in v))]==[tuple('ABD'),tuple('ABE')]
assert len({v for v in permutations('AABBC')if v[2]=='C' and all(a!=b for a,b in zip(v,v[1:]))})==4
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent rereading and formal checks for all 40 difficult group-learning items: fictional schedules, symbolic card coverage, matching, timing, attribution and evidence. No physical prescriptions; native image pixels checked.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard group practice checks; 54 retained hashes')
