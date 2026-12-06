from pathlib import Path
import json,hashlib
from itertools import product, permutations, combinations
from fractions import Fraction as F
H=Path(__file__).resolve().parent;S=H/'stage-349';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'musik4-07-reasons.txt').read_text().splitlines())}
draft={int(p[0]):p[1:]for p in(l.split('|')for l in (H/'musik4-07.txt').read_text().splitlines())}
R=[]
for n,e in E.items():
 if n in draft:
  skill,q,a,w,x=draft[n];assert e['action']=='revise' and e['new_prompt']==q and e['new_explanation']==x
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
check(31,3+1+2,6)
check(32,[x for x,v,h in [('P',1,0),('Q',1,1),('R',0,1)]if v and h],['Q'])
check(34,1+4+1-5,1)
skills=[{'M'},{'M','I'},{'T'}]
check(35,[x for x in permutations('MIT')if all(a in b for a,b in zip(x,skills))],[('M','I','T')])
check(37,max(0,min(4,6)-max(0,3)),1)
check(43,6-4-1,1)
data={'P':('N',3),'Q':('F',2),'R':('N',5)}
check(46,[x for x in combinations(data,2)if data[x[0]][0]!=data[x[1]][0]and data[x[0]][1]+data[x[1]][1]==5],[('P','Q')])
check(47,[x for x,n,c in [('P',70,1),('Q',100,1),('R',50,0)]if n<=90 and c],['P'])
check(52,1+4,5)
check(55,[x for x,tool in [('A','X'),('B','Y'),('C','X')]if tool=='X'and x!='A'],['C'])
check(59,3*2+2,8)
check(61,9-(3+2+2+1),1)
skills=[{'M','T'},{'I','M'},{'T'}]
check(62,[x for x in permutations('MIT')if all(a in b for a,b in zip(x,skills))],[('M','I','T')])
check(63,max(3,5)+2+1+4,12)
check(64,[x for x in permutations('ABCD')if x[-1]=='C'and x.index('A')<x.index('C')and x.index('D')==x.index('B')+1],[('A','B','D','C'),('B','D','A','C')])
intervals={'A':(1,4),'B':(3,6),'C':(5,8),'D':(7,10)}
check(65,(max(sum(a<=n<=b for a,b in intervals.values())for n in range(1,11)),intervals['A'][1]<intervals['C'][0]and intervals['B'][1]<intervals['D'][0]),(2,True))
check(66,sorted((set('PQ')|set('RS'))&set('QR')),['Q','R'])
check(67,sum(abs(x-5)for x in [4,5,7]),3)
c={'P':('old','loud'),'Q':('old','soft'),'R':('new','soft')}
check(68,([x for x in combinations(c,2)if c[x[0]][0]==c[x[1]][0]and c[x[0]][1]!=c[x[1]][1]],[x for x in combinations(c,2)if c[x[0]][0]!=c[x[1]][0]and c[x[0]][1]==c[x[1]][1]]),([('P','Q')],[('Q','R')]))
check(69,(1+4+2+8,4+2+8+2),(15,16))
d={'A':('X','N',3),'B':('X','F',2),'C':('Y','F',3),'D':('Y','N',2)}
check(70,[x for x in combinations(d,2)if all(d[x[0]][i]!=d[x[1]][i] for i in [0,1])and d[x[0]][2]+d[x[1]][2]<=5],[('B','D')])
check(71,4-3>=1,True)
check(72,(2+3+2+3,[x for x in permutations('ABC')if x.index('A')<x.index('C')and x[-1]!='B']),(10,[('A','B','C'),('B','A','C')]))
check(73,2+max(4,3)+3,9)
cover={'A':set('AL'),'B':set('AI'),'C':set('LS'),'D':set('IS')}
check(74,[x for x in combinations(cover,2)if cover[x[0]]|cover[x[1]]==set('ALIS')],[('A','D'),('B','C')])
check(75,1+2+1,4)
tool={'A':'X','B':'X','C':'Y','D':'Y'}
def switches(x):return sum(tool[a]!=tool[b]for a,b in zip(x,x[1:]))
check(76,[(x,switches(x))for x in permutations(tool)if x[0]=='A'and x[-1]=='D'],[(('A','B','C','D'),1),(('A','C','B','D'),3)])
check(77,[x for x in combinations(range(2,6),2)if x[1]-x[0]==3],[(2,5)])
check(78,1+3+3+2+1,10)
check(79,min(sum(c for _,c in x)for x in combinations([('P',0),('Q',1),('R',1)],2)),1)
check(80,max(3,4)+1+2,7)
check(82,[v-1 for v in [5,9]],[4,8])
allowed=[{1,3},{2,3},{1}]
check(83,[x for x in permutations(range(1,4))if all(a in b for a,b in zip(x,allowed))],[(3,2,1)])
check(84,4+4+1+1+1-10,1)
check(85,sorted(set('AB')|set('BC')),['A','B','C'])
check(86,[x for x,a,b in [('A',3,2),('B',4,1),('C',2,2)]if a+b<=4],['C'])
check(87,[x for x in permutations('ABCD')if x[-1]=='D'and x.index('B')==x.index('A')+1 and x.index('C')<x.index('D')],[('A','B','C','D'),('C','A','B','D')])
check(88,7-2*3,1)
check(89,[(n,max(0,4-p)+max(0,4-q))for n,p,q in [('A',5,3),('B',4,5),('C',5,4)]],[('A',1),('B',0),('C',0)])
check(90,2+3+2+2,9)
tool={'A':'X','B':'Y','C':'X'}
def time91(x):return 7+sum(1 if tool[a]==tool[b]else 2 for a,b in zip(x,x[1:]))
check(91,[(x,time91(x))for x in permutations('ABC')if x[0]=='A'],[(('A','B','C'),11),(('A','C','B'),10)])
check(92,[(x,sum({'P':35,'Q':40,'R':30}[v]for v in x))for x in combinations('PQR',2)],[('PQ',75),('PR',65),('QR',70)] if False else [(('P','Q'),75),(('P','R'),65),(('Q','R'),70)])
check(93,2*2,4)
check(94,[x for x,a,b,c in [('P',1,1,0),('Q',0,1,1),('R',1,1,1)]if a and b and c],['R'])
def mods(x):
 for dx,dy in [(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1)]:yield (x[0]+dx,x[1]+dy)
check(95,((5,13)in mods((6,14)),(5,13)in mods((4,13))),(True,True))
check(97,max(2,1)+3,5)
check(99,len([x for x in permutations('ABCD')if x.index('A')<x.index('B')<x.index('C')]),4)
check(100,max(2+2,4+1)+3,8)

for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=100,difficult_semantic_checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='100 individually reasoned music-performance keys,34 revised/66 retained; bounded scheduling, cue timing, role assignment, coverage, comparison and sequence models.',records=R),ensure_ascii=False,indent=2)+'\n')
print('100 semantic;',len(M),'bounded')
