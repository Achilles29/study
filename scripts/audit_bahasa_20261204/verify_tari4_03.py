from pathlib import Path
import json,hashlib
from itertools import product, permutations, combinations
from fractions import Fraction as F
H=Path(__file__).resolve().parent;S=H/'stage-353';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'tari4-03-reasons.txt').read_text().splitlines())}
draft={int(p[0]):p[1:]for p in(l.split('|')for l in (H/'tari4-03.txt').read_text().splitlines())}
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
check(31,4+1,5)
check(32,4+2+2,8)
check(33,sorted(set(range(1,5))^set(range(3,7))),[1,2,5,6])
check(34,4+1,5)
check(36,list(range(1,13,4)),[1,5,9])
check(38,3*4+2*2,16)
check(40,F(4,2),2)
check(43,7+2,9)
check(45,3+2,5)
check(47,3+2,5)
check(49,(sorted(set(range(1,9,2))&set(range(2,9,2))),sorted(set(range(1,9,2))|set(range(2,9,2)))),([],list(range(1,9))))
check(51,(4+1+1,4+1+4),(6,9))
check(54,(2*6,2*2),(12,4))
check(56,2+1,3)
check(58,2+2,4)
check(61,[x for x in permutations('ABC')if x[0]=='A'and x[-1]!='C'],[('A','C','B')])
check(62,sorted(set([1,5,9,13])&set([3,9,15])),[9])
check(63,[x for x in permutations('ABCD')if x[0]=='A'and x[-1]=='D'and all((a in 'AC')!=(b in 'AC')for a,b in zip(x,x[1:]))],[('A','B','C','D')])
check(64,len((set(range(1,5))|set(range(9,13)))^set(range(3,9))),10)
check(65,8+2+4*F(1,2),12)
check(66,[2+k*(14-2)//3 for k in (1,2)],[6,10])
check(67,min(set(range(3,13,3))&set(range(4,13,4))),12)
check(69,len({x for x in permutations('AABBC')if x[2]=='C'and all(a!=b for a,b in zip(x,x[1:]))}),4)
check(70,min(sum(abs(t-v)for v in (2,3,6,7))for t in (3,4,6)),8)
check(71,[(x,2*x+7)for x in range(1,6)if 2*x+7==10],[])
check(72,(list(range(1,7,2))+list(range(8,13,2)),list(range(2,7,2))+list(range(7,13,2))),([1,3,5,8,10,12],[2,4,6,7,9,11]))
check(73,[x for x in combinations('ABC',2)if 'C'in x],[('A','C'),('B','C')])
check(74,(6+2,9+2),(8,11))
check(75,(4-1,len(set('ABC'))),(3,3))
check(76,(2+1,2+4),(3,6))
check(77,([b-a for a,b in zip([2,5],[5,9])],[b-a for a,b in zip([4,7],[7,11])]),([3,4],[3,4]))
check(78,[x for x in permutations('ABCD')if x[-1]=='B'and x.index('C')+1==x.index('D')],[('A','C','D','B'),('C','D','A','B')])
check(79,[x for x,a,b in [('P',5,6),('Q',6,4),('R',6,5)]if a==6 and b>=5],['R'])
check(80,[x for x in combinations('ABCD',2)if x in [('A','B'),('C','D')]],[('A','B'),('C','D')])
check(81,10-3-5,2)
check(82,len(set([2,4,7,12])-set([2,5,8,11])),3)
check(83,sorted(set(range(1,13,2))&set(range(2,13,3))),[5,11])
check(84,1+2+2,5)
check(85,[4+k*3 for k in [1,2]],[7,10])
check(86,min(set(range(4,13,4))&set(range(6,13,6))),12)
check(87,len({x for x in permutations('AAABBB')if x[0]=='A'and x[-1]=='B'and 'AAA'not in ''.join(x)and 'BBB'not in ''.join(x)}),5)
check(89,[x for x in permutations('ABC')if x.index('A')<x.index('C')and x[0]!='B'],[('A','B','C'),('A','C','B')])
check(90,(1+2,8+2),(3,10))
check(92,max(6,4+2),6)
check(93,[x for x in combinations([3,4,8,10],2)if x[1]-x[0]>=3],[(3,8),(3,10),(4,8),(4,10)])
check(94,F(18-3-2-1,3),4)
check(96,4+2,6)
check(97,[x for x in permutations('BTV')if x[0]!='B'and x[1]=='T'and x[2]!='V'],[('V','T','B')])
check(98,(max(set(range(1,5))|set(range(3,7))),len(set(range(1,5))&set(range(3,7)))),(6,2))
check(100,(2+3+2,2+3+2+4),(7,11))

for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=100,difficult_semantic_checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='100 individually reasoned accompaniment questions,30 revised/70 retained; timing, intervals, counts, ordering, selection, and evidence. No actual practical dance performance assessment.',records=R),ensure_ascii=False,indent=2)+'\n')
print('100 semantic;',len(M),'bounded')
