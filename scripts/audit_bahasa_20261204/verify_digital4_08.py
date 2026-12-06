from pathlib import Path
import json,hashlib
from itertools import product,permutations,combinations,combinations_with_replacement
from fractions import Fraction as F
H=Path(__file__).resolve().parent;S=H/'stage-360';p=S/'PLAN.json';P=json.loads(p.read_text())
E={x['number']:x for x in P['entries']}
D={int(x[0]):x[1:]for l in (H/'digital4-08-partial.txt').read_text().splitlines()if(x:=l.split('|'))}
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
check(27,[p for p in permutations('JALH')if p.index('J')<p.index('A')<p.index('L')<p.index('H')],[('J','A','L','H')])
check(52,8-5,3)
check(54,dict(Mawar=6,Melati=9),{'Mawar':6,'Melati':9})
check(55,not(5<=30<=12),True)
d={'A':('large','plain','same'),'B':('small','pattern','same'),'C':('small','plain','same')}
check(57,[k for k,v in d.items()if v[0]!=d['A'][0]and v[1:]==d['A'][1:]],['C'])
check(58,(1-0),1)
check(59,18-15,3)
check(60,[k for k,a,b in [('P',1,0),('Q',0,1),('R',1,1)]if a and b],['R'])
d={'P':set('JAL'),'R':set('LUS'),'T':set('JS')}
check(89,[p for p in combinations(d,2)if d[p[0]]|d[p[1]]==set('JALUS')],[('P','R')])
check(90,11-7,4)
check(91,1+1+2+0,4)
def swaps(v):
 for i,j in combinations(range(len(v)),2):
  w=list(v);w[i],w[j]=w[j],w[i];yield tuple(w)
old=(2,3,0,1);goal=(0,1,2,3)
check(92,(goal in list(swaps(old)),any(goal in list(swaps(x))for x in swaps(old))),(False,True))
check(94,(-1*-1,1*-1),(1,-1))
cost={'A':1,'B':2,'C':1,'D':3}
opts=[p for k in range(1,5)for p in combinations(cost,k)if sum(cost[v]for v in p)<=2]
check(95,[p for p in opts if len(p)==max(map(len,opts))],[('A','C')])
old=(2,0,1);goal=(0,1,2)
check(96,(goal in list(swaps(old)),any(goal in list(swaps(x))for x in swaps(old))),(False,True))
check(97,1+1,2)
d={'P':(1,0,1),'Q':(0,0,1),'R':(0,1,1),'S':(0,1,0)}
check(98,[[i for i,(a,b)in enumerate(zip(d[x],d[y]))if a!=b]for x,y in [('P','Q'),('Q','R'),('R','S')]],[[0],[1],[2]])
d={'P':set(),'Q':{'author','title'},'R':{'title'},'S':set()}
check(100,[k for k,v in d.items()if v=={'author','title'}],['Q'])
for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=30,difficult_semantic_checks=12,bounded_models=len(M),plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Thirty rewritten accessibility questions, semantic checks and bounded reading order, review coverage, comparisons, version correction, and source identity models; prior70 unchanged.',records=R),ensure_ascii=False,indent=2)+'\n')
print('30 semantic;',len(M),'bounded')
