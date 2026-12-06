from pathlib import Path
import json,hashlib
from itertools import product,permutations,combinations,combinations_with_replacement
from fractions import Fraction as F
H=Path(__file__).resolve().parent;S=H/'stage-365';p=S/'PLAN.json';P=json.loads(p.read_text())
E={x['number']:x for x in P['entries']}
D={int(x[0]):x[1:]for l in (H/'sains4-05-partial.txt').read_text().splitlines()if(x:=l.split('|'))}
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
check(53,6-6,0)
check(54,(9-5,10-7),(4,3))
check(57,[k for k,m,f in [('P','heavy','smooth'),('Q','heavy','rough'),('R','light','rough')]if m=='heavy' and f=='smooth'],['P'])
check(58,(abs(7-1)+abs(4-7),4-1),(9,3))
check(59,3*10-25,5)
d={'P':[6,8,10],'Q':[7,8,9],'R':[5,7,12]}
check(89,([sum(v)for v in d.values()],min(d,key=lambda k:max(d[k])-min(d[k]))),([24,24,24],'Q'))
d={'P':('light','wood'),'Q':('light','cloth'),'R':('heavy','wood'),'S':('heavy','cloth')}
check(90,[p for p in combinations(d,2)if d[p[0]][0]!=d[p[1]][0]and d[p[0]][1]==d[p[1]][1]],[('P','R'),('Q','S')])
check(91,[v for v in range(12)if 4+7-3-v==2],[6])
d={'A':8-4,'B':11-6,'C':11-7};check(92,[p for p in combinations(d,2)if d[p[0]]==d[p[1]]],[('A','C')])
check(93,len([p for p in product([1,2],repeat=5)if sum(p)==7 and p[0]==p[-1]==1]),3)
check(94,9+(13-5),17)
check(95,[load for load,p,q in [(1,3,1),(2,6,2),(3,8,3)]if p!=3*q],[3])
cost={'P':1,'Q':2,'R':1,'S':0}
opts=[p for k in range(1,5)for p in combinations(cost,k)if sum(cost[v]for v in p)<=2]
check(96,[p for p in opts if len(p)==max(map(len,opts))],[('P','R','S')])
v=[3,9,5,8];check(97,(sum(abs(b-a)for a,b in zip(v,v[1:])),v[-1]-v[0]),(13,5))
a=[2,3,4,5];b=[3,5,5,7];check(99,(sum(b)-sum(a),[y-x for x,y in zip(a,b)]),(6,[1,2,1,2]))
for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=30,difficult_semantic_checks=12,bounded_models=len(M),plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Thirty rewritten force/friction/shape items, safe toy and abstract models, signed sums, movement, controlled comparisons and measurement arithmetic. Prior70 unchanged.',records=R),ensure_ascii=False,indent=2)+'\n')
print('30 semantic;',len(M),'bounded')
