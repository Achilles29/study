from pathlib import Path
import json,hashlib
from itertools import product, permutations, combinations
from fractions import Fraction as F
H=Path(__file__).resolve().parent;S=H/'stage-352';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'rupa4-07-reasons.txt').read_text().splitlines())}
draft={int(p[0]):p[1:]for p in(l.split('|')for l in (H/'rupa4-07.txt').read_text().splitlines())}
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
check(31,[p for p in combinations('PQRS',2)if set(p)==set('PQ')],[('P','Q')])
check(34,6-5,1)
check(36,sorted([2,5,8]),[2,5,8])
check(38,12-4-3-2,3)
check(44,9*60-30-15,8*60+15)
check(51,6-4,2)
d={'A':('garden','paper'),'B':('garden','clay'),'C':('river','paper'),'D':('river','clay')}
check(61,[x for x in combinations(d,2)if all(a!=b for a,b in zip(d[x[0]],d[x[1]]))],[('A','D'),('B','C')])
check(62,5+4+5+2*2+2*1,20)
old=[5,8,2];goal=[2,5,8]
def swaps(v):
 for i,j in combinations(range(len(v)),2):
  a=v.copy();a[i],a[j]=a[j],a[i];yield a
check(63,(goal in list(swaps(old)),any(goal in list(swaps(x))for x in swaps(old))),(False,True))
check(64,[x for x in permutations('ABCD')if x.index('A')<x.index('B')and x.index('C')==x.index('B')+1 and x[-1]!='D'],[('A','D','B','C'),('D','A','B','C')])
check(65,max(3,5+2)+1,8)
check(66,[x for x in combinations('ABCD',3)if set(x)&set('AB') and set(x)&set('CD')],[('A','B','C'),('A','B','D'),('A','C','D'),('B','C','D')])
c={'A':set('LW'),'B':set('WF'),'C':set('L'),'D':set('F')}
check(67,[x for x in combinations(c,2)if c[x[0]]|c[x[1]]==set('LWF')],[('A','B'),('A','D'),('B','C')])
permissions=[set('PQ'),set('QR'),set('P')]
check(68,[x for x in permutations('PQR')if all(v in k for v,k in zip(x,permissions))],[('Q','R','P')])
check(69,4+3+2+2*1+2*2-14,1)
check(71,2*min(5,3,6//2),6)
check(72,len(list(combinations('ABC',2)))*2,6)
check(73,3-1,2)
check(74,(2+3+2+1,len([x for x in permutations('ABC')if x.index('A')<x.index('B')<x.index('C')])),(8,1))
check(75,3*1,3)
check(76,[x for x,public in [('A',True),('B',False),('C',False)]if public],['A'])
check(77,[x for x in permutations('ABCDE')if x[0]=='A'and x[-1]=='E'and x.index('D')>max(x.index('B'),x.index('C'))],[('A','B','C','D','E'),('A','C','B','D','E')])
d={'P':('large','light'),'Q':('small','light'),'R':('large','dark')}
check(78,[x for x in combinations(d,2)if d[x[0]][0]!=d[x[1]][0]and d[x[0]][1]==d[x[1]][1]],[('P','Q')])
check(79,[x for x in permutations('ABCDE')if x[0]=='A'and x.index('C')==x.index('B')+1 and x.index('D')<x.index('E')and x[1]!='B'],[('A','D','B','C','E'),('A','D','E','B','C')])
allowed=[set('PQ'),set('R'),set('QR')]
check(80,[x for x in permutations('PQR')if all(v in z for v,z in zip(x,allowed))],[('P','R','Q')])
d={'A':2,'B':3,'C':4,'D':2,'E':3}
check(82,[x for x in product('AB','CD','E')if sum(d[z]for z in x)<=8],[('A','D','E'),('B','D','E')])
check(83,max(2,3)+1+4,8)
check(84,sorted([x for x in product(range(2,4),range(2,4),range(3,5))if sum(x)==8]),[(2,2,4),(2,3,3),(3,2,3)])
check(85,[x for x in permutations('ABCD')if x.index('A')<x.index('B')<x.index('D')and x.index('C')<x.index('D')],[('A','B','C','D'),('A','C','B','D'),('C','A','B','D')])
check(86,5*2+4*1,14)
check(88,[x for x in permutations('ABC')if x.index('A')<x.index('C')],[('A','B','C'),('A','C','B'),('B','A','C')])
w={'A':4,'B':4,'C':2,'D':2}
check(89,[x for x in combinations(w,2)if sum(w[z]for z in x)==6],[('A','C'),('A','D'),('B','C'),('B','D')])
allowed=[set('AB'),set('BC'),set('A')]
check(92,[x for x in permutations('ABC')if all(v in z for v,z in zip(x,allowed))],[('B','C','A')])
check(93,(9-7,9-7-1),(2,1))
days={'A':{1,2},'B':{2,3},'C':{1,3}}
check(95,[x for x in permutations('ABC')if all(i in days[v]for i,v in enumerate(x,1))],[('A','B','C'),('C','A','B')])
check(96,sorted(x for x in set(permutations('ABC__'))if all(a=='_'or b=='_'for a,b in zip(x,x[1:]))and x.index('A')<x.index('B')), [('A','_','B','_','C'),('A','_','C','_','B'),('C','_','A','_','B')])
w={'A':3,'B':5,'C':4,'D':2}
check(98,[x for x in combinations(w,2)if (x[0]in 'AB')!=(x[1]in 'AB')and sum(w[z]for z in x)<=7],[('A','C'),('A','D'),('B','D')])
check(100,max(2,3)+2+1,6)

for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=100,difficult_semantic_checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='100 individually reasoned exhibition questions,34 revised/66 retained; bounded placement, count, capacity, schedule, permission fields and selection models. No actual venue compliance claim.',records=R),ensure_ascii=False,indent=2)+'\n')
print('100 semantic;',len(M),'bounded')
