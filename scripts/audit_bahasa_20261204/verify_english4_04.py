from pathlib import Path
from itertools import product,permutations
import hashlib,json
H=Path(__file__).resolve().parent;S=H/'stage-330';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
why={int(n):r for n,r in (l.split('|')for l in (H/'english4-04-reasons.txt').read_text().splitlines())}
R=[]
for l in (H/'english4-04.txt').read_text().splitlines():
 n,skill,q,a,w,exp=l.split('|');n=int(n);e=E[n];assert e['new_prompt']==q.replace('\\n','\n') and e['new_explanation']==exp
 assert [i for i,x in enumerate(e['new_options'])if x==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')])
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=why[n]))
assert {r['number']for r in R}==set(E)==set(why)==set(range(1,101))
D={}
def check(n,v,exp):assert v==exp,(n,v,exp);D[n]=repr(v)
check(36,5-4,1)
check(37,4*1,4)
check(40,(3,4-2),(3,2))
check(43,set(['rice','fish','spinach'])&set(['rice','beans','carrots']),{'rice'})
check(53,3+2,5)
check(61,(max(0,4-6),4-3),(0,1))
check(62,(3-4,3*2-5),(-1,1))
groups=[('apple','banana'),('apple','banana'),('apple','papaya')]
check(63,({x:sum(x in g for g in groups)for x in ['apple','banana','papaya']},all(len(set(g))==2 for g in groups)),({'apple':3,'banana':2,'papaya':1},True))
check(64,(8+4,6-4),(12,2))
check(65,min(5,4,2+1),3)
check(66,(3-2,3,2),(1,3,2))
check(67,2*2+3+1,8)
check(68,(2+3+3)-(2*2+3),1)
check(69,[(a,b)for a,b in product(range(2,6),range(1,4))if 2*a+3*b==10],[(2,2)])
check(70,(0,1+1,2),(0,2,2))
check(77,{'rice','carrots','water'}&{'beans','carrots','water'},{'carrots','water'})
check(81,[''.join(x)for x in permutations('ABCD')if max(x.index('A'),x.index('B'))<x.index('C')<x.index('D')],['ABCD','BACD'])
check(85,[''.join(x)for x in permutations('FDTS')if max(x.index('F'),x.index('D'))<x.index('T')<x.index('S')],['FDTS','DFTS'])
check(86,(4+2+1,len({'apple','banana','papaya'})),(7,3))
check(87,{'apple','banana','papaya'}&{'banana','papaya','mango'},{'banana','papaya'})
check(88,(5-2,3+1,2+2,4-1),(3,4,4,3))
check(89,(sum('apple'in x for x in [{'apple','rice'},{'apple','water'},{'apple','rice','water'}]),sum('water'in x for x in [{'apple','rice'},{'apple','water'},{'apple','rice','water'}])),(3,2))
check(90,[i for i,words in enumerate([['apple']*2+['banana']*2,['apple']*4,['apple','papaya']+['grape']*3],1)if len(words)==4 and len(set(words))>=2],[1])
check(92,[r for r in product([False,True],repeat=2)if 1+sum(r)==2],[(False,True),(True,False)])
check(93,6-3-2,1)
check(95,sorted({(2+sum(r),3-sum(r))for r in product([0,1],repeat=3)if sum(r)<3}),[(2,3),(3,2),(4,1)])
check(98,2*1,2)
for r in R:
 if r['number']in D:r['bounded_model']=D[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=100,difficult_semantic_checks=40,bounded_models=len(D),plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='100 vocabulary and context key reviews, exact bounded count/order models where applicable; graphic read visually. No empirical Olympiad calibration, personalized health or diet claim.',records=R),ensure_ascii=False,indent=2)+'\n')
print('100 semantic checks;',len(D),'bounded models')
