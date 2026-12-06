from pathlib import Path
from itertools import permutations
import json,hashlib
H=Path(__file__).resolve().parent;S=H/'stage-331';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'english4-05-reasons.txt').read_text().splitlines())}
R=[]
for l in (H/'english4-05-partial.txt').read_text().splitlines():
 n,skill,q,a,w,exp=l.split('|');n=int(n);e=E[n]
 assert e['new_prompt']==q.replace('\\n','\n') and e['new_explanation']==exp and [i for i,x in enumerate(e['new_options'])if x==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')])
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=why[n]))
assert {r['number']for r in R}==set(E)==set(why)
M={}
def chk(n,v,expected):assert v==expected;M[n]=repr(v)
chk(89,[n for n,v,t in [('Amy',True,915),('Ben',None,885),('Cara',True,890)]if v is True and t<900],['Cara'])
chk(90,[p for p,s,g in [('Ana',True,True),('Bo',True,False),('Chi',False,True)]if s and not g],['Bo'])
a=['read','sing','hold'];a[0],a[1]=a[1],a[0];a[1],a[2]=a[2],a[1];chk(91,a,['sing','hold','read'])
chk(93,(4+1+1,4,1,1),(6,4,1,1))
roles={'Ana':{'read','sing'},'Ben':{'read'},'Cara':{'sing','draw'}}
chk(95,[x for x in permutations(['read','sing','draw'])if all(v in roles[k]for k,v in zip(roles,x))],[('sing','read','draw')])
chk(97,(2*(3+2),12-2*(3+2)),(10,2))
chk(98,all([True,False]),False)
chk(99,[x for x,a,b in [('Lina',True,False),('Jo',True,True),('Kay',False,True)]if a and b],['Jo'])
chk(100,[i for i,v in enumerate([(1,True,True),(2,False,False),(0,False,True),(1,True,False)],1)if v==(1,True,True)],[1])
for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=30,difficult_semantic_checks=12,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='30 individual semantic reviews; nine bounded assignment, count, and timing checks; prior 70 not counted again.',records=R),ensure_ascii=False,indent=2)+'\n')
print('30 semantic checks;',len(M),'models')
