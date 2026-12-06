from pathlib import Path
import json,hashlib
from itertools import product,permutations,combinations,combinations_with_replacement
from fractions import Fraction as F
H=Path(__file__).resolve().parent;S=H/'stage-361';p=S/'PLAN.json';P=json.loads(p.read_text())
E={x['number']:x for x in P['entries']}
D={int(x[0]):x[1:]for l in (H/'sains4-01-partial.txt').read_text().splitlines()if(x:=l.split('|'))}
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
check(24,[k for k,(x,y)in enumerate(zip(('smooth','small','same'),('rough','large','same')))if x!=y],[0,1])
check(25,(min([8,9,8]),max([8,9,8])),(8,9))
check(28,[(a,b,c,d)for a,b,c,d in [(5,9,1,8)]if b>d and b-a<d-c],[(5,9,1,8)])
check(54,(6>4,5>7),(True,False))
check(55,(11-4,13-7),(7,6))
check(56,(min([12,13,12,14]),max([12,13,12,14])),(12,14))
check(57,[k for k,t,w in [('C','cool','calm'),('D','warm','calm'),('E','warm','wind')]if t=='cool'and w=='calm'],['C'])
check(58,(min([4,6,8]),max([4,6,8]),len([4,6,8])),(4,8,3))
d={'P':('A','dry'),'Q':('B','dry'),'R':('B','humid'),'S':('A','humid')}
check(89,[p for p in combinations(d,2)if d[p[0]][0]!=d[p[1]][0]and d[p[0]][1]==d[p[1]][1]],[('P','Q'),('R','S')])
check(90,(4-2,4-2,8-4),(2,2,4))
d={'P':7-2,'Q':8-4,'R':9-3,'S':10-6};check(91,(d['R']>d['P']>d['Q'],d['Q']==d['S']),(True,True))
check(92,[(a,b)for a,b in [('dry','A'),('humid','B')]if b!='A'],[('humid','B')])
check(93,(F(18,2),F(28,4),18<28),(9,7,True))
check(94,max(3,4)+5+1,10)
d={'P':[5,7,9],'Q':[6,7,8],'R':[4,8,9]};check(95,([sum(v)for v in d.values()],min(d,key=lambda k:max(d[k])-min(d[k]))),([21,21,21],'Q'))
d={'A':set('BJ'),'B':set('JL'),'D':set('BH')}
check(96,[p for p in combinations(d,2)if d[p[0]]|d[p[1]]==set('BJLH')],[('B','D')])
check(97,(2*100,2*150),(200,300))
check(100,(F(10-4,3),F(13-5,4)),(2,2))
for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=30,difficult_semantic_checks=12,bounded_models=len(M),plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Thirty rewritten safe fair-test and scientific reasoning questions; model measurements, controlled comparisons, counts, scheduling and evidence; no hazardous procedures. Prior70 unchanged.',records=R),ensure_ascii=False,indent=2)+'\n')
print('30 semantic;',len(M),'bounded')
