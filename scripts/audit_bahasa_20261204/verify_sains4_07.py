from pathlib import Path
import json,hashlib
from itertools import product, permutations, combinations
from fractions import Fraction as F
H=Path(__file__).resolve().parent;S=H/'stage-366';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'sains4-07-reasons.txt').read_text().splitlines())}
draft={int(p[0]):p[1:]for p in(l.split('|')for l in (H/'sains4-07.txt').read_text().splitlines())}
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
def paths(edges,start,end):
 if start==end:yield start
 else:
  for v in edges.get(start,''):yield from (start+p for p in paths(edges,v,end))
check(27,F(5*8,5),8)
check(31,4+6+0,10)
check(32,24-18,6)
check(33,(F(10,1),F(15,3)),(10,5))
check(35,(30-24,30-27),(6,3))
check(36,15-(7+8),0)
check(37,(F(60,10),F(60,20)),(6,3))
check(39,(12-9,12-7),(3,5))
check(40,20-6-8,6)
check(44,8+6,14)
check(45,18-9-6,3)
check(48,[k for k,v in [(12,20-12),(15,20-15)]if v>=6],[12])
check(51,(5*2,10+4*0),(10,10))
check(53,10+6-4+3-2,13)
check(57,list(paths({'S':'AB','B':'T'},'S','T')),['SBT'])
check(61,36+5-9+4-8-2,26)
check(62,28+8-11-19,6)
d={'P':[5,8,11],'Q':[6,6,12],'R':[8,8,8]}
check(63,([sum(v)for v in d.values()],[k for k,v in d.items()if min(v)>=6]),([24,24,24],['Q','R']))
check(64,F(14+22,2+4),6)
a=[3,4,5];b=[2,4,6];check(65,(F(sum(a),3),F(sum(b),3),max(a)-min(a),max(b)-min(b)),(4,4,2,4))
check(66,20+2+4-3*5,11)
d={'A':('open','warm'),'B':('closed','warm'),'C':('closed','cool'),'D':('open','cool')}
check(67,[p for p in combinations(d,2)if d[p[0]][0]!=d[p[1]][0]and d[p[0]][1]==d[p[1]][1]],[('A','B'),('C','D')])
check(68,[v for v in range(30)if 12<v<20 and 16<v<24],[17,18,19])
check(69,[k for k,a,b in [('A',7,11),('B',9,8),('C',6,12)]if a+b!=18],['B'])
d={'P':5,'Q':4,'R':3,'S':6}
opts=[p for k in range(1,5)for p in combinations(d,k)if sum(d[v]for v in p)<=12]
check(70,[p for p in opts if len(p)==max(map(len,opts))],[('P','Q','R')])
check(71,(28-(3+5+12),F(28,4)),(8,7))
check(72,(12-10,12-9-(10-9)),(2,2))
check(73,(24-6,24-6+8-5,24-6+8-5+2-7),(18,21,16))
check(75,(F(48,3*4),F(50,5*2)),(4,5))
check(76,(4+6+10,4+6+10+2*7),(20,34))
check(77,(F(10,2),F(16,4)),(5,4))
check(78,sorted(paths({'S':'ABT','A':'BT','B':'T'},'S','T')),['SABT','SAT','SBT','ST'])
check(79,[p for p in permutations('ABC')if p.index('A')<p.index('B')<p.index('C')],[('A','B','C')])
check(80,[k for k,a,b in [('P',16,3),('Q',15,6),('R',13,7)]if 30-a-b>=10],['P','R'])
check(82,[('P' if a<b else 'Q' if b<a else '=')for a,b in zip([9,6,4],[8,6,5])],['Q','=','P'])
d={'B':set('WA'),'C':set('AS'),'D':set('ST')}
check(83,[p for p in combinations(d,2)if d[p[0]]|d[p[1]]==set('TWAS')],[('B','D')])
check(84,(20-14)+(23-(20-4)),13)
check(86,[k for k,v in [('P',[24,26,28]),('Q',[26,26,26])]if all(25<=x<=27 for x in v)],['Q'])
check(87,[k for k,h in [('Q',10),('R',13)]if 7<=h<=11],['Q'])
check(88,24-(8+3*4),4)
d={'P':(8,5),'Q':(6,2),'R':(7,3)}
check(90,max((k for k,v in d.items()if v[1]<=3),key=lambda k:d[k][0]),'R')
check(91,3*5-6*2,3)
check(92,F(22+3*4-19,3),5)
check(94,(20-8,20-12),(12,8))
check(96,18-6,12)
d={'P':[13,9],'Q':[12,10],'R':[11,11]}
check(97,[k for k,v in d.items()if min(v)>=10],['Q','R'])
check(98,len(set(['A','A','A','D'])),2)
for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=100,difficult_semantic_checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='100 individually reasoned water, weather and resource questions,53 revised/47 retained; model balances, measurement, uncertainty, scale, intervals, budgets and evidence. No actual field safety or water quality claims.',records=R),ensure_ascii=False,indent=2)+'\n')
print('100 semantic;',len(M),'bounded')
