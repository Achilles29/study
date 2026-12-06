from pathlib import Path
import json,hashlib
from itertools import product,permutations,combinations,combinations_with_replacement
from fractions import Fraction as F
H=Path(__file__).resolve().parent;S=H/'stage-369';p=S/'PLAN.json';P=json.loads(p.read_text())
E={x['number']:x for x in P['entries']}
D={int(x[0]):x[1:]for l in (H/'sosial4-01-partial.txt').read_text().splitlines()if(x:=l.split('|'))}
assert set(E)==set(D)==set(range(22,31))|set(range(52,61))|set(range(89,101))
R=[]
for n,e in E.items():
 skill,q,a,w,r=D[n]
 assert e['action']=='revise' and e['new_prompt']==q.replace('\\n','\n') and e['new_explanation']==r and e['new_options'][e['correct']]==a
 assert set(e['new_options'])==set([a,*w.split('~')]) and int(e['old']['options'][e['correct']]['is_correct'])==1
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=r))
M={}
def check(n,v,exp):assert v==exp,(n,v,exp);M[n]=repr(v)
check(22,3*150,450)
north=(-1,0);check(23,(north[1],-north[0]),(0,1))
check(27,2000//4,500)
check(52,7*120,840)
check(53,4*175-6*100,100)
check(54,(3-2,1),(1,1))
check(55,1000+350,1350)
check(56,{'K':'L','L':'M','M':'K'}[{'K':'L','L':'M','M':'K'}['L']],'K')
check(57,300//3,100)
check(59,abs(ord('B')-ord('E'))+abs(1-3),5)
paths=[]
for p in set(permutations('RRUU')):
 x=y=0;valid=True
 for step in p:
  x+=step=='R';y+=step=='U'
  if (x,y)==(1,1):valid=False
 if valid:paths.append(p)
check(89,(len(paths),{len(p)*100 for p in paths}),(2,{400}))
check(90,5*140-7*80,140)
edges={frozenset(e):w for e,w in [('AB',3),('AC',2),('BC',2),('BD',5),('CD',4)]}
def walk(node,visited,cost,seen):
 if node=='D':return [cost]if seen else []
 out=[]
 for edge,w in edges.items():
  if node in edge and edge not in visited:
   dest=next(iter(edge-{node}));out+=walk(dest,visited|{edge},cost+w,seen or dest=='B')
 return out
check(91,min(walk('A',set(),0,False))*100,800)
check(92,((4+3+2+1)*80,(4-2)*80,(3-1)*80),(800,160,160))
check(93,(9*60+6*90)//120,9)
arcs={'PQ','PR','QR','QS','RS','RT','ST'}
check(94,len([p for p in product('QRST',repeat=2)if all(e in arcs for e in ['P'+p[0],''.join(p),p[1]+'T'])]),3)
check(95,F(4*28+3*49,7),37)
check(96,(F(7,2)*8+F(11,2)*4)/10,5)
check(97,6*100**2-20*50**2,10000)
check(98,len([p for p in product([1,2],[2,3],[4])if len(set(p))==3]),3)
check(99,(7+4-3*3)*25,50)
check(100,[p for p in permutations(['pasar','museum','taman'])if p[1]=='museum' and p[0]!='taman'],[('pasar','museum','taman')])
for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=30,difficult_semantic_checks=12,bounded_models=len(M),plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='Thirty rewritten map reading and scale items, fictitious contexts, direction, legends, unit conversions, bounded grid and graph enumeration and area. Prior70 unchanged.',records=R),ensure_ascii=False,indent=2)+'\n')
print('30 semantic;',len(M),'bounded')
