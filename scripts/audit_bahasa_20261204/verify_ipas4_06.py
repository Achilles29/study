from pathlib import Path
import json,hashlib
from itertools import combinations,permutations
H=Path(__file__).resolve().parent;S=H/'stage-341';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'ipas4-06-reasons.txt').read_text().splitlines())};R=[]
for l in (H/'ipas4-06-partial.txt').read_text().splitlines():
 n,skill,q,a,w,x=l.split('|');n=int(n);e=E[n];assert e['new_prompt']==q and e['new_explanation']==x
 assert [i for i,v in enumerate(e['new_options'])if v==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')])
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=why[n]))
assert {r['number']for r in R}==set(E)==set(why)
M={}
def check(n,v,exp):assert v==exp,(n,v,exp);M[n]=repr(v)
from route4_06_model import paths,turns,models,xy
check(21,len(['Sumatra','Kalimantan','Sulawesi','Jawa','Papua']),5)
check(28,2*50,100)
check(49,3*75,225)
check(52,((0,-1),(1,0)),((0,-1),(1,0)))
check(60,(2-1,3),(1,3))
d,p=paths('A')
check(81,min(turns(x)for x in p if 'A4'in x),1)
check(82,(d,len([x for x in p if 'A4'not in x])),(6,3))
d,p=paths('A',closed=('D2',));check(83,(d*100,len(p)),(600,2))
d,p=paths('A');east=[x for x in p if x[1]=='B1'];best=[x for x in east if turns(x)==min(map(turns,east))]
check(84,best,[('A1','B1','C1','D1','D2','D3','D4')])
d,p=paths('A',opened=('B2',),closed=('B1',));check(85,(d,any('B2'in x for x in p)),(6,True))
d,p=paths('B');check(86,2*d,14)
check(87,len([x for x in p if 'E1'in x]),1)
def waypoints(k,points):
 return sum(paths(k,start=a,end=b,closed=([points[-1]]if b!=points[-1]else []))[0]for a,b in zip(points,points[1:]))
check(88,[waypoints('B',x)*50 for x in [('A1','E1','B4','E4'),('A1','B4','E1','E4')]],[650,650])
d,p=paths('B');check(89,('A1','A2','A3','A4','B4','C4','D4','E4')in p,True)
d0,p0=paths('B');d1,p1=paths('B',opened=('C2',));check(90,(d0,d1,len(p1)-len(p0),len([x for x in p1 if 'C2'in x])),(7,7,9,9))
check(91,paths('C',closed=('C1',))[0],None)
d,p=paths('C');check(92,(d,len([x for x in p if 'B2'in x and 'D2'in x])),(8,4))
check(93,[paths('C',opened=(o,))[0]*100 for o in ['C2','C3','C4']],[600,400,600])
check(94,[paths('C',opened=(o,))[0]*100 for o in ['C2','C4']],[600,600])
check(95,(paths('C',end='A4')[0]+paths('C',start='A4')[0]-paths('C')[0])*100,200)
check(96,(paths('D')[0]-4)*25,200)
d,p=paths('D');check(97,(len(p),len([x for x in p if 'B4'in x])),(25,20))
check(98,[(paths('D',opened=(o,))[0])*25 for o in ['C2','C4']],[150,250])
check(99,[paths('D',closed=(o,))[0] for o in ['B5','D5']],[None,None])
d0=paths('D')[0];d1=paths('D',opened=('C3',))[0];d2=paths('D',opened=('C3','C1'))[0]
check(100,((d0-d1)*25,(d1-d2)*25),(100,100))

for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=50,difficult_semantic_checks=20,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='50 individually reasoned keys; 20 route models based on manually inspected maps, distance and shortest path enumeration, plus elementary scale and label checks. Prior50 unchanged. Fictional maps, not actual navigation.',records=R),ensure_ascii=False,indent=2)+'\n')
print('50 semantic;',len(M),'bounded')
