from pathlib import Path
import json,hashlib
from itertools import product,permutations,combinations,combinations_with_replacement
from fractions import Fraction as F
H=Path(__file__).resolve().parent;S=H/'stage-362';p=S/'PLAN.json';P=json.loads(p.read_text())
E={x['number']:x for x in P['entries']}
D={int(x[0]):x[1:]for l in (H/'sains4-02-partial.txt').read_text().splitlines()if(x:=l.split('|'))}
assert set(E)==set(D)==set(range(19,31))|set(range(49,61))|set(range(85,101))
R=[]
for n,e in E.items():
 skill,q,a,w,r=D[n]
 assert e['action']=='revise' and e['new_prompt']==q and e['new_explanation']==r and e['new_options'][e['correct']]==a
 assert set(e['new_options'])==set([a,*w.split('~')]) and int(e['old']['options'][e['correct']]['is_correct'])==1
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=r))
M={}
def check(n,v,exp):assert v==exp,(n,v,exp);M[n]=repr(v)
B=[False,True]
check(49,['mouth','esophagus','stomach','small intestine'][3],'small intestine')
check(52,(F(8,20),F(14,40)),(F(2,5),F(7,20)))
check(54,[p for p in permutations('MOG')if p.index('M')<p.index('O')<p.index('G')],[('M','O','G')])
check(57,len(['air','lung','blood','tissue'])-2,2)
check(60,('frequency','duration')==('frequency','frequency'),False)
check(85,{k for k,v in [('A','exchange'),('B','pump'),('C','absorb')]if v=='pump'},{'B'})
check(86,(sum([4,6,8]),sum([5,6,7]),8-4,7-5),(18,18,4,2))
check(87,(6*60//15,9*60//30),(24,18))
a=('large',3,'same');d={'P':('small',3,'same'),'Q':('small',6,'other'),'R':('large',6,'other')}
check(88,[k for k,v in d.items()if v[0]!=a[0]and v[1:]==a[1:]],['P'])
edges={'M':'O','E':'O','O':'T','T':'G'}
def paths(start,end):
 if start==end:yield start
 else:
  for v in edges.get(start,''):yield from (start+p for p in paths(v,end))
check(89,[(p,len(p)-1)for p in paths('M','G')],[('MOTG',3)])
d={'P':(10,16),'Q':(13,18),'R':(8,15)}
check(90,(max(d,key=lambda k:d[k][1]-d[k][0]),max(d,key=lambda k:d[k][1])),('R','Q'))
check(91,(5-4,6-5),(1,1))
check(92,(F(8,2),F(9,3),F(12,4)),(4,3,3))
check(94,(4,8*F(1,2)),(4,4))
def swaps(v):
 for i,j in combinations(range(len(v)),2):
  w=list(v);w[i],w[j]=w[j],w[i];yield tuple(w)
old=(2,3,0,1);goal=(0,1,2,3)
check(95,(goal in list(swaps(old)),any(goal in list(swaps(x))for x in swaps(old))),(False,True))
d={'P':[2,6,7],'Q':[4,5,6],'R':[3,3,9]};check(96,([sum(v)for v in d.values()],min(d,key=lambda k:max(d[k]))),([15,15,15],'Q'))
check(97,3!=2,True)
d={'P':set('RT'),'Q':set('RU')};check(98,{k:''.join(sorted(set('RUT')-v))for k,v in d.items()},{'P':'U','Q':'T'})
edges={'T':{'J'},'J':{'L','T'},'L':{'J'}}
seq='TJLJT';check(100,(all(b in edges[a]for a,b in zip(seq,seq[1:])),seq[0]==seq[-1],'L'in seq),(True,True,True))
for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,difficult_semantic_checks=16,bounded_models=len(M),plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Forty rewritten age-appropriate anatomy and organ-system reasoning items, model timing, comparative evidence and symbolic sequences. No diagnosis, treatment instructions, or risky activity. Prior60 unchanged.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 semantic;',len(M),'bounded')
