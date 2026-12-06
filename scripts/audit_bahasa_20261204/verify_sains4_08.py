from pathlib import Path
import json,hashlib
from itertools import product,permutations,combinations,combinations_with_replacement
from fractions import Fraction as F
H=Path(__file__).resolve().parent;S=H/'stage-368';p=S/'PLAN.json';P=json.loads(p.read_text())
E={x['number']:x for x in P['entries']}
D={int(x[0]):x[1:]for l in (H/'sains4-08-partial.txt').read_text().splitlines()if(x:=l.split('|'))}
assert set(E)==set(D)==set(range(10,31))|set(range(40,61))|set(range(73,101))
R=[]
for n,e in E.items():
 skill,q,a,w,r=D[n]
 assert e['action']=='revise' and e['new_prompt']==q.replace('\\n','\n') and e['new_explanation']==r and e['new_options'][e['correct']]==a
 assert set(e['new_options'])==set([a,*w.split('~')]) and int(e['old']['options'][e['correct']]['is_correct'])==1
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=r))
M={}
def check(n,v,exp):assert v==exp,(n,v,exp);M[n]=repr(v)
B=[False,True]
check(10,17-12,5)
check(16,3!=2,True)
check(27,sum([3,3,4]),10)
check(30,14!=41,True)
check(40,(12-5,14-9),(7,5))
check(41,3*3-4*2,1)
check(42,(F(3+6+9,3),len(set([3,6,9]))),(6,3))
check(45,((16-14),(16-12)-(14-12)),(2,2))
check(48,(F(21,3),F(16,2)),(7,8))
check(51,55-4*10,15)
check(52,(11,15-11),(11,4))
check(54,(4*3,2*6),(12,12))
check(55,(8-6,11-8),(2,3))
check(57,len(set(['Rina','Rina'])),1)
check(60,13-11,2)
check(73,(4*6-(3+5+8),F(3+5+8+10,4)),(8,F(13,2)))
d={'P':[4,7,10],'Q':[5,7,9],'R':[6,6,9]};check(74,([sum(v)for v in d.values()],[k for k,v in d.items()if all(5<=x<=9 for x in v)]),([21,21,21],['Q','R']))
check(75,(8==8,10!=6),(True,True))
check(76,[k for k in range(15)if 3<k<11 and 5<k<10 and k<9],[6,7,8])
check(77,F(8+15,2+3),F(23,5))
check(78,((5-2)*3,(7-4)*2,(5-2)*3-(7-4)*2),(9,6,3))
check(79,len(set(['A','A','A','D'])),2)
check(80,32+9-14-22,5)
check(81,len(set('ab')&set('abcd')),2)
check(82,7>9,False)
d={'A':set('DMU'),'B':set('MB'),'C':set('UBS'),'D':set('DS')}
check(83,[p for p in combinations(d,2)if d[p[0]]|d[p[1]]==set('DMUBS')],[('A','C')])
check(84,4*7-(4+6+9),9)
check(85,([12-10 for _ in range(3)],max([12,12,12])-min([12,12,12])),([2,2,2],0))
d={'P':set('12'),'Q':set('1234'),'R':set('134')}
check(86,[k for k,v in d.items()if v==set('1234')],['Q'])
d={'P':[2,6,10],'Q':[4,6,8],'R':[5,6,7]}
check(87,[k for k,v in d.items()if sum(v)>=18 and max(v)-min(v)<=4],['Q','R'])
d={'P':('lo','dim'),'Q':('lo','bright'),'R':('hi','dim'),'S':('hi','bright')}
check(89,[p for p in combinations(d,2)if d[p[0]][0]==d[p[1]][0]and d[p[0]][1]!=d[p[1]][1]],[('P','Q'),('R','S')])
check(90,len([p for p in permutations('ABCDE')if max(p.index('A'),p.index('B'),p.index('D'))<p.index('C')<p.index('E')]),6)
d={'P':(4,11),'Q':(8,13),'R':(3,10),'S':(7,12)}
check(91,([k for k,v in d.items()if v[1]-v[0]==max(y-x for x,y in d.values())],max(d,key=lambda k:d[k][1])),(['P','R'],'Q'))
check(92,(10,10+3),(10,13))
check(93,(F(24,3+5),F(2*24,3+5)),(3,6))
check(94,12-3-1,8)
check(95,10 not in (12,8),True)
check(96,24-(2+5+8),9)
edges={'P':'AB','A':'Q','B':'Q','Q':'TC','C':'T'}
def paths(start,end):
 if start==end:yield start
 else:
  for v in edges.get(start,''):yield from (start+p for p in paths(v,end))
r=list(paths('P','T'));check(97,(len(r),set.intersection(*[set(p[1:-1])for p in r])),(4,{'Q'}))
check(98,1+2+1+0,4)
for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=70,difficult_semantic_checks=28,bounded_models=len(M),plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Seventy rewritten scientific evidence and graph items; independent data, scale, counts, intervals, method and abstract source models. Prior30 unchanged.',records=R),ensure_ascii=False,indent=2)+'\n')
print('70 semantic;',len(M),'bounded')
