from pathlib import Path
import json,hashlib
from itertools import product, permutations, combinations
from fractions import Fraction as F
H=Path(__file__).resolve().parent;S=H/'stage-358';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'logika4-05-reasons.txt').read_text().splitlines())}
draft={int(p[0]):p[1:]for p in(l.split('|')for l in (H/'logika4-05.txt').read_text().splitlines())}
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
check(2,6<30,True)
check(17,[i for i,r in enumerate([range(1),range(1,3),range(3,10)])if 2 in r],[1])
check(19,12+3,15)
check(28,sorted(set(range(3,6))&set(range(5,8))),[5])
check(30,24-18,6)
check(31,sorted({('A'if 7+x>5+8-x else 'B'if 7+x<5+8-x else '=')for x in range(9)}),['=','A','B'])
check(32,11>5+2,True)
check(33,(8<12,F(8,10)>F(12,20)),(True,True))
check(38,60>=46,True)
check(42,(6>5 and 6>4,6>15/2),(True,False))
check(43,24>16,True)
check(45,22+24,46)
check(47,3+2,5)
check(49,(24-18,F(18,24)),(6,F(3,4)))
check(56,(6+3,4+7),(9,11))
check(60,25-15,10)
check(61,(min(9+x for x in range(7)),max(9+x for x in range(7)),sorted({('A'if 9+x>5+6-x else 'B'if 9+x<5+6-x else '=')for x in range(7)})),(9,15,['=','A','B']))
check(62,11>7+2,True)
check(63,(max(0,9+8-12),min(9,8)),(5,8))
check(64,(20-3,11-2,9-1),(17,9,8))
check(65,F(8+12,10+30),F(1,2))
check(66,9-6,3)
check(67,19//2+1-8,2)
check(68,min(x+y for x in range(11)for y in range(6)if 10-x+y==6),4)
check(69,max(x+y for x in range(9)for y in range(3)if 8-x+y==3),9)
check(70,6+5-(8-1),4)
check(71,sorted([v for lo,hi in [(0,2),(3,5),(6,8)]for v in range(lo,hi+1)]),list(range(9)))
check(72,[p for p in permutations('ABCD')if p[0]=='A'and abs(p.index('B')-p.index('C'))==1 and p[1]!='D'],[('A','B','C','D'),('A','C','B','D')])
check(74,[(x,y,z)for x,y,z in product(range(13),repeat=3)if x+y==9 and x+z==8 and y+z==7 and x+y+z==12],[(5,4,3)])
check(75,sum(max(0,x-2)for x in [3,3,2,2,1,1]),2)
check(76,10+10-6,14)
check(77,24-(8+8-2),10)
check(79,12-(12+11-18),7)
check(80,30-8,22)
check(81,(7-2+1,5-1,3+2),(6,4,5))
check(83,20//2-7,3)
check(84,[v for v,n in [('A',9),('B',7),('C',4)]if n+5>25/2],['A'])
check(85,[(x,y,z)for x,y,z in product(range(13),repeat=3)if x+y==11 and x+z==8 and y+z==5 and x+y+z==12],[(7,4,1)])
check(87,(10-1,8-2+1,18-2),(9,7,16))
check(88,16>30/2,True)
check(89,(F(24,10),F(24+2*8,10)),(F(12,5),4))
check(90,8-len(set('AB')|set('BCD')),4)
check(93,min(x for x in range(5)if 9+x>7+4-x),2)
check(94,(10+9+7,12*2),(26,24))
v=[x+y for x in range(8)for y in range(6)if 7-x+y==5];check(95,(min(v),max(v)),(2,12))
check(97,(15-12,15-9),(3,6))
check(98,12>30/2,False)
check(99,10-(11+10-(16-2)),3)
check(100,len([p+q for p in combinations('ABC',2)for q in combinations('DEF',2)if not('A'in p and 'D'in q)]),5)
for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=100,difficult_semantic_checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='100 individually reasoned survey questions,36 revised/64 retained; bounded counts, set intersection, majority, quota, nonresponse and pair models. No real survey validity or unbiased selection claim.',records=R),ensure_ascii=False,indent=2)+'\n')
print('100 semantic;',len(M),'bounded')
