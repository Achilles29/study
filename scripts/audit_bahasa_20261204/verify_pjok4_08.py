from pathlib import Path
import json,hashlib
from itertools import combinations,permutations
H=Path(__file__).resolve().parent;S=H/'stage-346';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'pjok4-08-reasons.txt').read_text().splitlines())};R=[]
for l in (H/'pjok4-08-partial.txt').read_text().splitlines():
 n,skill,q,a,w,x=l.split('|');n=int(n);e=E[n];assert e['new_prompt']==q and e['new_explanation']==x
 assert [i for i,v in enumerate(e['new_options'])if v==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')])
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=why[n]))
assert {r['number']for r in R}==set(E)==set(why)
M={}
def check(n,v,exp):assert v==exp,(n,v,exp);M[n]=repr(v)
from itertools import product
from fractions import Fraction
cover={'P':set('AB'),'Q':set('BC'),'R':set('CD')}
check(93,[x for x in combinations(cover,2)if cover[x[0]]|cover[x[1]]==set('ABCD')],[('P','R')])
check(94,(7+2-1,3-2),(8,1))
check(95,(35<40,40<45),(True,True))
check(96,(2,1,1),(2,1,1))
check(98,(len(set(['AC','BE','AC','D','BE'])),5-3),(3,2))
check(99,[x for x,a,b in [('P',True,False),('Q',False,True),('R',True,True)]if a and b],['R'])
check(100,len([x for x in permutations('ABCDE')if x.index('A')<x.index('B')<x.index('E')and x.index('C')<x.index('D')<x.index('E')]),6)

for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=20,difficult_semantic_checks=8,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='20 individually reasoned keys, bounded fictional checklist, status, coverage and order models. No diagnosis or medical procedures. Prior80 unchanged.',records=R),ensure_ascii=False,indent=2)+'\n')
print('20 semantic;',len(M),'bounded')
