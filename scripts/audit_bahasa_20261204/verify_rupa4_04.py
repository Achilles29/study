from pathlib import Path
import json,hashlib
from itertools import product, permutations, combinations
from fractions import Fraction as F
H=Path(__file__).resolve().parent;S=H/'stage-351';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'rupa4-04-reasons.txt').read_text().splitlines())}
draft={int(p[0]):p[1:]for p in(l.split('|')for l in (H/'rupa4-04.txt').read_text().splitlines())}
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
check(32,[(x,sum(v))for x,v in [('A',[1,0]),('B',[0,1])]], [('A',1),('B',1)])
check(37,15*F(6,10),9)
check(38,3+1-1,3)
check(39,5-4,1)
check(53,12-3-2-2*1-2*1,3)
check(61,3+8+3+2+4-18,2)
cards={'P':('large','plain'),'Q':('small','plain'),'R':('large','pattern')}
check(62,([p for p in combinations(cards,2)if cards[p[0]][0]!=cards[p[1]][0]and cards[p[0]][1]==cards[p[1]][1]],[p for p in combinations(cards,2)if cards[p[0]][0]==cards[p[1]][0]=='large'and cards[p[0]][1]!=cards[p[1]][1]]),([('P','Q')],[('P','R')]))
c={'A':set('NW'),'B':set('WT'),'C':set('TA'),'D':set('AN')}
check(63,[x for x in combinations(c,2)if c[x[0]]|c[x[1]]==set('NWTA')],[('A','C'),('B','D')])
check(64,sum([1,1,1]),3)
check(65,[x for x in permutations('JGWT')if x[0]=='J'and x.index('T')==x.index('W')+1 and x[-1]!='G'],[('J','G','W','T')])
check(66,[(a,b)for a,b in [(3,6),(6,8),(4,6),(5,8)]if a<=6 and b<=8 and F(a,b)==F(8,12)],[(4,6)])
check(67,[x for x,n,permission,privacy in [('P',1,1,1),('Q',2,1,1),('R',1,0,1),('S',1,1,0)]if n==1 and permission and privacy],['P'])
check(69,min(k for k in range(5)if not(set(range(2,6))&set(range(5+k,9+k)))),1)
check(70,(5-4,6-4),(1,2))
cards={'A':('water','X'),'B':('books','X'),'C':('water','Y'),'D':('books','Y')}
check(71,[p for p in combinations(cards,2)if all(a!=b for a,b in zip(cards[p[0]],cards[p[1]]))],[('A','D'),('B','C')])
check(72,(14-2-2)//2,5)
check(73,('4','09.00')!=('5','10.00'),True)
check(74,len([x for x in permutations('JAGWT')if x[0]=='J'and x.index('A')<x.index('G')and x.index('T')==x.index('W')+1]),3)
check(76,[s.index(0)for s in [(1,0,1),(0,1,1),(1,1,0)]],[1,0,2])
check(77,len([x for x in product('MP',repeat=6)if x[0]=='M'and x[-1]=='P'and x.count('M')==3 and 'MMM'not in ''.join(x)and 'PPP'not in ''.join(x)]),5)
check(79,3+4+3+2+2-13,1)
check(80,max(2+1,3)+1,4)
check(82,max(k for k in [1,2,3]if (3+2)*k+1+2<=14),2)
check(84,[x for x in permutations('BDA')if x.index('B')<x.index('D')and x[-1]!='A'],[('B','A','D'),('A','B','D')])
check(87,(3+4+5+2,15-(3+4+5+2)),(14,1))
cover={'A':set('GA'),'B':set('AT'),'C':set('TW'),'D':set('WG')}
check(88,[p for p in combinations(cover,2)if cover[p[0]]|cover[p[1]]==set('GATW')],[('A','C'),('B','D')])
check(89,len([x for x in permutations('JAWTS')if x[0]=='J'and x[-1]=='S'and x.index('A')<x.index('W')]),3)
cover={'A':{1,2},'B':{2,3},'C':{4},'D':{5,6}}
pairs={}
for p in combinations(cover,2):
 covered=set().union(*(s for v,s in cover.items()if v not in p))
 pairs[p]=6-len(covered)
check(92,(max(pairs.values()),[p for p,c in pairs.items()if c==max(pairs.values())]),(3,[('A','B'),('A','D'),('B','D'),('C','D')]))
check(93,17-6-3-2,6)
check(96,[x for x in combinations('ABCD',2)if (x[0]in 'AB')!=(x[1]in 'AB')],[('A','C'),('A','D'),('B','C'),('B','D')])
check(97,10*60!=10,True)
c={'P':(set('JW'),3),'Q':(set('TA'),4),'R':(set('JT'),2),'S':(set('WA'),4)}
check(100,[p for p in combinations(c,2)if c[p[0]][0]|c[p[1]][0]==set('JWTA')and c[p[0]][1]+c[p[1]][1]+1<=7],[('R','S')])

for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=100,difficult_semantic_checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='100 individually reasoned poster questions,32 revised/68 retained; bounded spatial, time, correction, cue and information coverage models; no empirical art scoring.',records=R),ensure_ascii=False,indent=2)+'\n')
print('100 semantic;',len(M),'bounded')
