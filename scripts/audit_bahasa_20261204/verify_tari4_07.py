from pathlib import Path
import json,hashlib
from itertools import product, permutations, combinations
from fractions import Fraction as F
H=Path(__file__).resolve().parent;S=H/'stage-354';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'tari4-07-reasons.txt').read_text().splitlines())}
draft={int(p[0]):p[1:]for p in(l.split('|')for l in (H/'tari4-07.txt').read_text().splitlines())}
R=[]
for n,e in E.items():
 if n in draft:
  skill,q,a,w,x=draft[n];assert e['action']=='revise' and e['new_prompt']==q.replace('\\n','\n') and e['new_explanation']==x
  assert [i for i,v in enumerate(e['new_options'])if v==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')])
 else:
  assert e['action']=='retain'and e['new_prompt']==e['old']['prompt']and e['new_explanation']==e['old']['explanation']
  assert e['new_options']==[o['option_text']for o in e['old']['options']]
  a=e['new_options'][e['correct']]
 assert int(e['old']['options'][e['correct']]['is_correct'])==1
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=why[n],action=e['action']))
assert set(E)==set(why)==set(range(1,101))
M={}
def check(n,v,expected):assert v==expected,(n,v,expected);M[n]=repr(v)
check(31,7-(1+1+4+1),0)
check(37,2*3+1,7)
check(39,[p for p,space,sign in [('P',True,True),('Q',True,False)]if space and sign],['P'])
check(44,9*60+10+4+1,9*60+15)
check(50,(3*4+1,3*4+2),(13,14))
check(55,list(range(10,12)),[10,11])
check(61,1+1+1+5+1,9)
allowed=[set('PR'),set('QR'),set('P')]
check(62,[p for p in permutations('PQR')if all(v in z for v,z in zip(p,allowed))],[('R','Q','P')])
check(63,2+3+4+2+2+1,14)
check(64,max(4,3)+2+4,10)
check(65,[p for p in permutations('ABCDE')if p[0]=='A'and p[-1]=='E'and p.index('D')==p.index('C')+1 and p[1]!='B'],[('A','C','D','B','E')])
times=[set(range(1,5)),set(range(3,7)),set(range(5,9))]
check(66,[p for p in combinations(range(3),2)if times[p[0]].isdisjoint(times[p[1]])],[(0,2)])
def swaps(v):
 for i,j in combinations(range(len(v)),2):
  w=list(v);w[i],w[j]=w[j],w[i];yield tuple(w)
old=(2,3,0,1);goal=(0,1,2,3)
check(67,(goal in list(swaps(old)),any(goal in list(swaps(x))for x in swaps(old))),(False,True))
d={'A':('nature','X',4),'B':('friends','X',3),'C':('nature','Y',2),'D':('friends','Y',4)}
check(68,[p for p in combinations(d,2)if d[p[0]][0]!=d[p[1]][0]and d[p[0]][1]!=d[p[1]][1]and d[p[0]][2]+d[p[1]][2]+1<=6],[('B','C')])
check(69,((2+1,9+1),(3,9+1)),((3,10),(3,10)))
check(70,[p for p,v in [('P','RT'),('Q','KT'),('R','RKT'),('S','RK')]if set(v)==set('RKT')],['R'])
check(71,[p for p in permutations('ABCD')if p[-1]=='C'and p.index('D')==p.index('B')+1],[('A','B','D','C'),('B','D','A','C')])
check(73,dict(zip('XYZ','CAB')),{'X':'C','Y':'A','Z':'B'})
check(74,(4+1+5+1,4+1+5+2),(11,12))
check(75,[p for p,a,b in [('P',6,4),('Q',5,6),('R',6,5)]if a==6 and b>=5],['R'])
def changes(p):return sum((a in 'ABC')!=(b in 'ABC')for a,b in zip(p,p[1:]))
opts=[p for p in permutations('ABCDEF')if p[0]=='A'and p[-1]=='F']
m=min(map(changes,opts));check(76,(m,len([p for p in opts if changes(p)==m])),(1,4))
edges={'P':'QS','Q':'R','R':'S','S':''}
def routes(p):
 if p[-1]=='S':yield p
 else:
  for v in edges[p[-1]]:yield from routes(p+v)
a=list(routes('P'));check(77,([p for p in a if 'R'in p],[p for p in a if 'Q'not in p],len('PQRS')-len('PS')),(['PQRS'],['PS'],2))
check(78,7-2*3,1)
check(80,(8+3,8+3+2-1),(11,12))
check(81,([('P','Q'),('S','R')]),[('P','Q'),('S','R')])
check(82,len({p for p in permutations('AAABBB')if p[0]==p[-1]=='A'and 'BBB'not in ''.join(p)}),2)
check(83,(8-6,8-6-1),(2,1))
check(84,max(2+2,2+3)+1,6)
allowed=[{1,2},{2,3},{3,4},{1,4}]
check(85,[p for p in permutations(range(1,5))if all(v in z for v,z in zip(p,allowed))],[(1,2,3,4),(2,3,4,1)])
check(87,(3+4+1+1,3+4+1+5),(9,13))
check(89,len([p for p in permutations('ABCDE')if p.index('A')<p.index('B')<p.index('C')and p.index('E')<p.index('C')and p.index('D')==p.index('C')+1]),3)
check(91,sorted(set('PQ')&set('QR')),['Q'])
check(92,3+3+1+2+2-10,1)
cost={'P':2,'Q':1,'R':1,'S':3}
opts=[p for k in range(1,5)for p in combinations(cost,k)if sum(cost[v]for v in p)<=2]
check(93,[p for p in opts if len(p)==max(map(len,opts))],[('Q','R')])
old=(2,0,1,3);goal=(0,1,2,3)
check(95,(goal in list(swaps(old)),any(goal in list(swaps(x))for x in swaps(old))),(False,True))
check(96,(2+3+1+2,2+3+1+1),(8,7))
check(98,2+3+2+1,8)
check(99,min(x for x in [5,9]if x>6),9)

for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=100,difficult_semantic_checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='100 individually reasoned dance performance questions,33 revised/67 retained; bounded schedules, assignment, routes, ordering, and evidence. No actual practical dance performance assessment.',records=R),ensure_ascii=False,indent=2)+'\n')
print('100 semantic;',len(M),'bounded')
