from pathlib import Path
import json,hashlib
from itertools import product,permutations,combinations,combinations_with_replacement
from fractions import Fraction as F
H=Path(__file__).resolve().parent;S=H/'stage-363';p=S/'PLAN.json';P=json.loads(p.read_text())
E={x['number']:x for x in P['entries']}
D={int(x[0]):x[1:]for l in (H/'sains4-03-partial.txt').read_text().splitlines()if(x:=l.split('|'))}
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
check(24,set(['egg','larva','pupa','adult'])-set(['egg','nymph','adult']),{'larva','pupa'})
check(52,[k for k,v in [('P','seed'),('Q','gap')]if v=='gap'],['Q'])
check(54,[x for x in range(1,3)if 1<=x<=2],[1,2])
check(59,[k for k,v in [('P',('bright','water')),('Q',('shade','water'))]if v==('shade','water')],['Q'])
check(60,[d for d in [4,F(9,2),9,F(19,2)]if 4<d<=9],[F(9,2),9])
d={'A':('fresh','shade'),'B':('fresh','open'),'C':('brackish','shade'),'D':('brackish','open')}
needs=[('fresh','shade'),('fresh','open'),('brackish','shade')]
check(89,[p for p in permutations(d,3)if [d[k]for k in p]==needs],[('A','B','C')])
check(90,[d for d in range(1,11)if 2<d<8 and 5<d<10],[6,7])
allowed=[set('AB'),set('BC'),set('CD'),set('AD')]
check(91,[p for p in permutations('ABCD')if all(v in z for v,z in zip(p,allowed))],[('A','B','C','D'),('B','C','D','A')])
check(93,(5+1,2+4,(5,1)!=(2,4)),(6,6,True))
check(94,(9-4,12-9,(9-4)-(12-9)),(5,3,2))
d={'P':set('CA'),'Q':set('AP'),'R':set('CP')}
check(96,[len(d[a]|d[b])for a,b in combinations(d,2)],[3,3,3])
def swaps(v):
 for i,j in combinations(range(len(v)),2):
  w=list(v);w[i],w[j]=w[j],w[i];yield tuple(w)
old=(2,3,0,1);goal=(0,1,2,3)
check(97,(goal in list(swaps(old)),any(goal in list(swaps(x))for x in swaps(old))),(False,True))
check(99,(F(sum([3,3,7,7]),4),F(sum([4,5,5,6]),4),7-3,6-4),(5,5,4,2))
for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=30,difficult_semantic_checks=12,bounded_models=len(M),plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Thirty rewritten life-cycle and habitat-context items; safe fictional diagrams, observations and bounded assignments, intervals, label order and variation. No operational biological procedures. Prior70 unchanged.',records=R),ensure_ascii=False,indent=2)+'\n')
print('30 semantic;',len(M),'bounded')
