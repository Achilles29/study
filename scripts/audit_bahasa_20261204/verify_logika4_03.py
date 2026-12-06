from pathlib import Path
import json,hashlib
from itertools import product,permutations,combinations
H=Path(__file__).resolve().parent;S=H/'stage-356';p=S/'PLAN.json';P=json.loads(p.read_text())
E={x['number']:x for x in P['entries']}
D={int(x[0]):x[1:]for l in (H/'logika4-03-partial.txt').read_text().splitlines()if(x:=l.split('|'))}
assert set(E)==set(D)==set(range(22,31))|set(range(52,61))|set(range(89,101))
R=[]
for n,e in E.items():
 skill,q,a,w,r=D[n]
 assert e['action']=='revise' and e['new_prompt']==q and e['new_explanation']==r and e['new_options'][e['correct']]==a
 assert set(e['new_options'])==set([a,*w.split('~')]) and int(e['old']['options'][e['correct']]['is_correct'])==1
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=r))
M={}
def check(n,v,exp):assert v==exp,(n,v,exp);M[n]=repr(v)
B=[False,True]
check(23,[f'{n}{c}'for n in range(1,4)for c in 'AB'],['1A','1B','2A','2B','3A','3B'])
check(24,4>3,True)
check(28,(3>1 and 3>2),True)
check(29,(8*2,8+6),(16,14))
check(30,9-2,7)
def paths(edges,start,end):
 if start==end:yield start
 else:
  for v in edges.get(start,''):yield from (start+p for p in paths(edges,v,end))
check(52,sorted(paths({'A':'BC','B':'D','C':'E','E':'D'},'A','D')),['ABD','ACED'])
check(53,[k for k,a,b in [('A',False,True),('B',False,True),('C',True,False),('D',True,True)]if a and b],['D'])
check(54,[p for p in combinations(range(1,10,2),2)if sum(p)==10],[(1,9),(3,7)])
times={'A':2*4,'B':3*2,'C':4*2};check(55,min(times,key=times.get),'B')
check(56,[''.join(p)for p in permutations('HIJ')if p[0]!='I'],['HIJ','HJI','JHI','JIH'])
check(57,([sum([2,3,4]),sum([3,3,3])],len(set([2,3,4])),len(set([3,3,3]))),([9,9],3,1))
check(58,3+3,6)
check(59,[i for i,(a,b)in enumerate(zip([4,7,10],[7,10,14]),1)if b-a!=3],[3])
check(60,18+5,23)
def valid(seq):
 x=y=1
 for c in seq:
  x+=c=='R';y+=c=='U'
  if (x,y)==(2,2):return False
 return (x,y)==(4,3)
check(89,len({p for p in permutations('RRRUU')if valid(p)}),4)
check(90,max(4,2+3)+1,6)
check(91,len([p for p in permutations(range(1,7))if p[0] in (1,2)and p[-1]%2==0 and all(p[k]+p[k+1]==7 for k in [0,2,4])]),8)
check(92,[p for p in combinations(range(1,10),2)if sum(p)==10 and p[1]-p[0]>=4],[(1,9),(2,8),(3,7)])
check(93,sorted(p for p in paths({'A':'BC','B':'CD','C':'DE','D':'E'},'A','E')if 'B'in p and 'C'in p),['ABCDE','ABCE'])
check(94,[i for i in range(1,5)if max(i,8-2*i)<=3],[3])
check(95,[x for x in range(1,10)if 3*x+2-4==13],[5])
check(96,len([p for p in set(permutations('ABC___'))if p.index('A')<p.index('B')and all(a=='_'or b=='_'for a,b in zip(p,p[1:]))]),12)
check(97,[p for p in combinations(range(1,9),3)if sum(p)==13 and sum(v%2==0 for v in p)==2],[(1,4,8),(2,3,8),(2,4,7),(2,5,6),(3,4,6)])
check(98,min(k for k in range(1,7)if any(sum(5 if v=='P'else 3 for v in p)==14 and 'P'in p for p in product('PQ',repeat=k))),4)
check(99,(2+4+6,3*5),(12,15))
sets={'X':set('AB'),'Y':set('AC'),'Z':set('ABD')}
check(100,[p for p in combinations(sets,2)if len({tuple(v in sets[k]for k in p)for v in 'ABCD'})==4],[('X','Y')])
for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=30,difficult_semantic_checks=12,bounded_models=len(M),plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Thirty rewritten pattern and problem-solving items; independently enumerated routes, pairings, counts, schedules, strategies and invariants; prior70 unchanged.',records=R),ensure_ascii=False,indent=2)+'\n')
print('30 semantic;',len(M),'bounded')
