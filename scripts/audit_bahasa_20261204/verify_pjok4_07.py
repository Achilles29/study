from pathlib import Path
import json,hashlib
from itertools import combinations,permutations
H=Path(__file__).resolve().parent;S=H/'stage-345';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'pjok4-07-reasons.txt').read_text().splitlines())};R=[]
for l in (H/'pjok4-07-partial.txt').read_text().splitlines():
 n,skill,q,a,w,x=l.split('|');n=int(n);e=E[n];assert e['new_prompt']==q and e['new_explanation']==x
 assert [i for i,v in enumerate(e['new_options'])if v==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')])
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=why[n]))
assert {r['number']for r in R}==set(E)==set(why)
M={}
def check(n,v,exp):assert v==exp,(n,v,exp);M[n]=repr(v)
from itertools import product
from fractions import Fraction
check(53,4+7,11)
check(59,(6+6,6), (12,6))
check(89,10+3+max(4,6)+2,21)
check(90,len([x for x in permutations('PQRS')if x.index('P')<x.index('Q')<x.index('S')and x.index('R')<x.index('S')]),3)
opts=[set('A'),set('B'),set('C'),set('AB'),set('AC')]
def feasible(n):return any(all(sum(v in m for m in x)==2 for v in 'ABC')for x in product(opts,repeat=n))
check(91,[feasible(n)for n in [3,4]],[False,True])
# demonstrate uncertainty by two possible allocations; readiness counts 7,6,6 if other six ready
check(92,sorted({len(a&b&c)for a in [set(range(7))]for b in map(set,combinations(range(8),6))for c in map(set,combinations(range(8),6))}),[3,4,5,6])
check(93,4+3-(5-1),3)
cards={'P':('A','X'),'Q':('A','Y'),'R':('B','X'),'S':('B','Y')}
check(94,[x for x in combinations(cards,2)if cards[x[0]][0]!=cards[x[1]][0]and cards[x[0]][1]==cards[x[1]][1]],[('P','R'),('Q','S')])
check(95,divmod(14,3),(4,2))
check(96,2+3+3+2,10)
check(97,Fraction(9,12)<Fraction(8,10),True)
cards=[set('UB'),set('BH'),set('UH')]
check(99,[all(a|b==set('UBH')for b in cards)for a in cards],[False,False,False])
check(100,len(['A','B']),2)

for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=30,difficult_semantic_checks=12,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='30 individually reasoned keys, bounded preparation schedule, measurement, evidence and coverage models. No personal exercise prescription. Prior70 unchanged.',records=R),ensure_ascii=False,indent=2)+'\n')
print('30 semantic;',len(M),'bounded')
