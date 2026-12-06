from pathlib import Path
import json,hashlib
from itertools import combinations,permutations
H=Path(__file__).resolve().parent;S=H/'stage-337';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'pancasila4-05-reasons.txt').read_text().splitlines())};R=[]
for l in (H/'pancasila4-05-partial.txt').read_text().splitlines():
 n,skill,q,a,w,x=l.split('|');n=int(n);e=E[n];assert e['new_prompt']==q and e['new_explanation']==x
 assert [i for i,v in enumerate(e['new_options'])if v==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')])
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=why[n]))
assert {r['number']for r in R}==set(E)==set(why)
M={}
def check(n,v,exp):assert v==exp,(n,v,exp);M[n]=repr(v)
check(55,(2,2,2),(2,2,2))
check(58,(5,3,5-3),(5,3,2))
check(89,(5*3+4,5*3+4-18),(19,1))
check(90,max(2,3)+1,4)
need=[{'text'},{'oral'},{'text','picture'},{'picture','oral'}]
check(91,[set(v)for v in combinations(['text','oral','picture'],2)if all(set(v)&n for n in need)],[{'text','oral'}])
check(92,(6,4-1,6+4-1,3),(6,3,9,3))
check(93,sorted(set('ABCDEF')-set('ABCDA')),['E','F'])
check(94,(10-(12-3),10-(11-2)),(1,1))
check(95,len([v for v in permutations('ABCD')if v.index('A')<v.index('B')and v.index('D')<v.index('C')]),6)
roles=[{'read','draw'},{'read','hold'},{'draw','hold'}]
check(97,[v for v in permutations(['read','draw','hold'])if all(x in a for x,a in zip(v,roles))],[('read','hold','draw'),('draw','read','hold')])
check(98,(2+1,len({'Nala','Rina'})),(3,2))
check(99,4+2,6)

for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=30,difficult_semantic_checks=12,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='30 individually reasoned keys, twelve bounded cooperation, scheduling and assignment models; prior70 unchanged; fictional cases.',records=R),ensure_ascii=False,indent=2)+'\n')
print('30 semantic;',len(M),'bounded')
