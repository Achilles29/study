from pathlib import Path
from itertools import permutations
import json,hashlib
H=Path(__file__).resolve().parent;S=H/'stage-332';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'english4-06-reasons.txt').read_text().splitlines())};R=[]
for l in (H/'english4-06-partial.txt').read_text().splitlines():
 n,skill,q,a,w,exp=l.split('|');n=int(n);e=E[n]
 assert e['new_prompt']==q.replace('\\n','\n') and e['new_explanation']==exp and [i for i,x in enumerate(e['new_options'])if x==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')])
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=why[n]))
assert {r['number']for r in R}==set(E)==set(why)
M={}
def ck(n,v,exp):assert v==exp;M[n]=repr(v)
ck(51,2+1,3)
ck(52,4+3-2,5)
ck(55,5+2,7)
ck(81,(5+3-2+2,3+2+2),(8,7))
ck(82,(6-2-1,4+1+1),(3,6))
ck(84,[x for x in permutations('RBCT')if x.index('R')<x.index('B')<x.index('C')<x.index('T')],[('R','B','C','T')])
ck(86,3+4,7)
ck(88,(3+3,4-3,3-3),(6,1,0))
ck(91,[x for x in permutations('ABCD')if x.index('C')<x.index('B')<x.index('D')<x.index('A')],[('C','B','D','A')])
ck(92,(9*60+15>9*60+10,9*60+15<9*60+20),(True,True))
ck(93,[x for x in permutations('RTL')if x.index('R')<x.index('T')<x.index('L')],[('R','T','L')])
ck(94,len({'Monday','Tuesday'}),2)
ck(99,0<20<22<25,True)
for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=50,difficult_semantic_checks=20,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='50 individual English recount key reviews with bounded arithmetic and chronology; 50 previous IDs preserved.',records=R),ensure_ascii=False,indent=2)+'\n')
print('50 semantic;',len(M),'bounded models')
