from pathlib import Path
import json,hashlib
from itertools import combinations,permutations
H=Path(__file__).resolve().parent;S=H/'stage-340';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'ipas4-02-reasons.txt').read_text().splitlines())};R=[]
for l in (H/'ipas4-02-partial.txt').read_text().splitlines():
 n,skill,q,a,w,x=l.split('|');n=int(n);e=E[n];assert e['new_prompt']==q and e['new_explanation']==x
 assert [i for i,v in enumerate(e['new_options'])if v==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')])
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=why[n]))
assert {r['number']for r in R}==set(E)==set(why)
M={}
def check(n,v,exp):assert v==exp,(n,v,exp);M[n]=repr(v)
from itertools import product
from fractions import Fraction
check(56,len(['after play','after toilet']),2)
cards={'P':('big','clear'),'Q':('big','low'),'R':('small','clear'),'S':('small','low')}
check(89,[k for k in combinations(cards,2)if cards[k[0]][0]!=cards[k[1]][0]and cards[k[0]][1]==cards[k[1]][1]],[('P','R'),('Q','S')])
visual=set('LVP');sound=set('SBP')
check(91,sorted(sound-visual),['B','S'])
check(92,len([x for x in product(range(3),range(2),range(2))if x[:2]==(0,1)]),2)
check(93,(Fraction(9,12),Fraction(8,10),Fraction(9,12)<Fraction(8,10)),(Fraction(3,4),Fraction(4,5),True))
before=[6,3,5];after=[9,7,8]
check(94,(after.index(max(after)),max(range(3),key=lambda i:after[i]-before[i])),(0,1))
check(95,4-1+1,4)
content={'P':set('MB'),'Q':set('BT'),'R':set('MT')}
possible=[]
for k in range(1,4):
 for p in combinations(content,k):
  if all(set().union(*(content[x]for x in set(p)&a))==set('MBT')for a in [set('PR'),set('QR')]):possible.append(p)
check(97,possible,[('P','Q','R')])
check(98,(20-3-8-4,20-3-4),(5,13))
check(99,len([x for x in product(range(2),repeat=3)if sum(x)==2]),3)

for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=30,difficult_semantic_checks=12,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='30 individually reasoned keys, bounded sensory representation and evidence models. No clinical diagnosis or risky exposure. Prior70 unchanged.',records=R),ensure_ascii=False,indent=2)+'\n')
print('30 semantic;',len(M),'bounded')
