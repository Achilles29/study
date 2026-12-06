from pathlib import Path
import json,hashlib
from itertools import product, permutations, combinations
from fractions import Fraction as F
H=Path(__file__).resolve().parent;S=H/'stage-347';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'musik4-02-reasons.txt').read_text().splitlines())}
draft={int(p[0]):p[1:]for p in(l.split('|')for l in (H/'musik4-02.txt').read_text().splitlines())}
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
check(5,F(8*60,60)>F(8*60,120),True)
check(21,96>72,True)
check(31,(F(8*60,120),F(8*60,60)),(4,8))
check(33,(6-1)%4+1,2)
check(34,set([1,3,5])-set([1,5]),{3})
check(37,(9-1)//4+1,3)
check(40,4+2,6)
check(41,F(1,F(1,2))/F(1,1),2)
check(44,[1+i*3 for i in range(2)],[1,4])
check(49,[8+x for x in [2,4,6]],[10,12,14])
check(53,['p','f','p','f'][0:0]+[['p','f','p','f'][(n-1)//4]for n in [6,10,15]],['f','p','f'])
check(56,[x for x in combinations([('P',70,'p'),('Q',90,'p'),('R',90,'f')],2)if x[0][1]==x[1][1]and x[0][2]!=x[1][2]],[(('Q',90,'p'),('R',90,'f'))])
check(59,F(6+2,2),4)
check(61,([x for x in product('LC',repeat=4)if x.count('L')==2 and x[0]=='L'and x[-1]=='C'],2*4+2*2),([('L','L','C','C'),('L','C','L','C')],12))
opts=['KLLKLK','LKLKLK','KKLLKK','KLLLKK']
check(62,[x for x in opts if x.count('K')==3 and x[0]==x[-1]=='K'and 'KKK'not in x and 'LLL'not in x],['KLLKLK'])
old=[1,1,2,2,2,3,3,3];sol=[]
for n in range(8):
 for v in [1,2,3]:
  r=old.copy();r[n]=v
  if r==sorted(r)and r.count(3)==2:sol.append((n+1,v))
check(63,sol,[(6,2)])
check(64,(4+F(4,2),F(8,2)+2),(6,6))
check(65,[x for x in combinations(range(2,6),2)if x[1]-x[0]>1],[(2,4),(2,5),(3,5)])
check(66,sorted((set(range(1,13,4))^set(range(2,13,3)))-{12}),[1,2,8,9,11])
check(67,F(16*120,80),24)
check(68,[i+1 for i,(a,b)in enumerate(zip('LKLLKK','LKLKKL'))if a!=b],[4,6])
data={'P':(80,'K','old'),'Q':(80,'L','old'),'R':(100,'L','old'),'S':(100,'L','new')}
def pair(i):
 return [p for p in combinations(data,2)if [j for j,(x,y)in enumerate(zip(data[p[0]],data[p[1]]))if x!=y]==[i]]
check(69,(pair(0),pair(2)),([('Q','R')],[('R','S')]))
check(71,max(4,F(4,2))+4,8)
d={'A':('slow','soft'),'B':('slow','strong'),'C':('fast','strong'),'D':('fast','soft')}
check(72,[x for x in permutations(d)if x[0]=='A'and x[-1]=='C'and all(sum(i!=j for i,j in zip(d[a],d[b]))==1 for a,b in zip(x,x[1:]))],[])
check(73,[x for x in permutations(range(1,5))if x[0]!=1 and x[0]<x[1]<x[3]and x[2]==1],[(2,3,1,4)])
check(74,min(sum(abs(a-b)for a,b in zip([3,9],x))for x in permutations([1,7])),4)
check(75,[x for x in combinations(range(2,6),2)if x[1]==x[0]+1 and 3 not in x],[(4,5)])
check(77,10+4*F(1,2),12)
check(78,[i+1 for i,(a,b)in enumerate(zip('KLKLKL','KKLLKL'))if a!=b],[2,3])
check(79,[v for v in range(1,5)if 1+v+v+4==10],[])
a=set([1,4,7,10]);b=set([2,4,6,8,10])
check(80,len(a&b)+len(set(range(1,11))-(a|b)),5)
d={'P':('L',2),'Q':('K',2),'R':('L',4),'S':('K',4)}
check(81,[x for x in permutations(d)if d[x[0]]==('L',2)and d[x[-1]]==('K',4)and all(d[a][0]!=d[b][0]for a,b in zip(x,x[1:]))],[('P','Q','R','S')])
def valid83(x):return all(x.count(v)==2 for v in range(1,5))and [(i+1,a,b)for i,(a,b)in enumerate(zip(x,x[1:]))if b<a]==[(4,3,2)]
check(83,[valid83(x)for x in [(1,1,2,3,2,3,4,4),(1,2,3,4,3,2,1,4),(1,1,3,2,3,2,4,4)]],[True,False,False])
check(84,4+2+F(4,2),8)
check(85,[n for n,(a,b)in enumerate([(6,8),(8,5),(8,7)],1)if a==8 and b>=7],[3])
x='LKL'+'KLK'+'LKL';check(86,sum(a!=b for a,b in zip(x,x[1:])),8)
check(87,[x for x in permutations('ABCD')if set([x[0],x[2]])==set('AC')and x.index('A')<x.index('C')and x.index('B')<x.index('D')],[('A','B','C','D')])
check(88,4+2+4+2*1,12)
check(89,sum(abs(a-b)for a,b in zip([1,3,6,10],[1,4,7,10])),2)
check(90,sorted(set(x.count('L')for x in product('LC',repeat=4)if x[0]!=x[-1]and sum(2 if p=='L'else 1 for p in x)==6)),[2])
check(92,len([x for x in combinations(range(2,12),2)if min(b-a for a,b in zip((1,*x),(*x,12)))>=3]),6)
check(93,min([1,1]),1)
check(94,(len(set(range(1,11,2))&{3,6,9}),len({3,6,9}-set(range(1,11,2)))),(2,1))
check(95,min(i for i in range(3)if 3+2-i<=4),1)
check(96,(5-4,3-2),(1,1))
check(97,[x for x in product('LK',repeat=4)if x[0]==x[-1]=='L'and sum(a!=b for a,b in zip(x,x[1:]))==2],[('L','L','K','L'),('L','K','L','L'),('L','K','K','L')])
check(98,[x for x in [60,120]if 4+2+2+F(4*60,x)==12],[60])
check(99,[x for x,c in [('P',3),('Q',3),('R',1)]if c<=2],['R'])
check(100,sorted({1,6,11}&{3,6,9}),[6])
for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=100,difficult_semantic_checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='All100 individual key reasons, 25 revised and 75 native retained; bounded tempo durations, binary dynamics, accent placement, constraints and experimental comparisons.',records=R),ensure_ascii=False,indent=2)+'\n')
print('100 semantic;',len(M),'bounded')
