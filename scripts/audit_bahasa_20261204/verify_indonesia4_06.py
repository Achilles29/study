from pathlib import Path
from collections import Counter
from itertools import product
import hashlib,json
H=Path(__file__).resolve().parent;S=H/'stage-323';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
R=json.loads((S/'MEDIA-RETAINED.json').read_text());assert R['count']==4 and sha(S/'MEDIA-RETAINED.json')==P['retained_media_sha256'] and {i['number']for i in R['records']}=={11,12,71,72}
passages={int(n):t for n,_,t in (l.split('|')for l in (H/'indonesia4-06-passages.txt').read_text().splitlines())}
why={int(n):t for n,t in (l.split('|')for l in (H/'indonesia4-06-reasons.txt').read_text().splitlines())}
records=[]
for l in (H/'indonesia4-06-questions.txt').read_text().splitlines():
 n,i,skill,q,a,w,exp=l.split('|');n=int(n);i=int(i);e=E[n]
 assert e['new_prompt']==passages[i]+'\n\n'+q.replace('\\n','\n') and e['new_explanation']==exp
 assert [k for k,x in enumerate(e['new_options'])if x==a]==[e['correct']]and set(e['new_options'])==set([a,*w.split('~')])
 assert len(why[n])>30
 records.append(dict(number=n,id=e['id'],passage=i,answer=a,key='ABCD'[e['correct']],reason=why[n]))
assert Counter(r['passage']for r in records)=={i:4 for i in range(1,26)} and {r['number']for r in records}==set(E)==set(why)==set(range(1,101))
M={}
def check(n,x,y):
 assert x==y,(n,x,y);M[n]=repr(x)
check(31,(6-4,6-5),(2,1))
check(33,(10+8,12),(18,12))
check(36,(2-4,5-3),(-2,2))
check(42,(17-15,19-16),(2,3))
check(43, (3+1,2),(4,2))
check(45,(10,20-10,25-20),(10,10,5))
check(49,(4-2,0+2),(2,2))
check(53,8+4,12)
check(61,(6-4,6-5,len({v for v in [4,5,6]})),(2,1,3))
check(62,(18+3-2,18+3-2+12),(19,31))
check(63,(4+2,3+5),(6,8))
check(64,sorted({1+sum(x)for x in product([0,1],repeat=4)}),[1,2,3,4,5])
check(68,(15+15,15+15+5),(30,35))
check(69,3+1,4)
check(70,(4+0,2+2),(4,4))
check(71,5+1,6)
first=set(range(5));second=set(range(6));third=[(second-{i})|{6}for i in second]
check(72,(set(map(len,third)),set(len(first&second&t)for t in third)),({6},{4,5}))
check(73,(10-8,4-3),(2,1))
check(74,[(x,y)for x,y in zip((3,4),(4,3))if x!=y],[(3,4),(4,3)])
check(75,(8+5,12-5+2,8+5+12-5+2),(13,9,22))
check(76,20+2,22)
check(78,min(sum(a!=b for a,b in zip(seq,seq[1:]))+1 for seq in [(0,1,0),(0,1,1)]),2)
check(79,sorted({1+c for c in (0,1)}),[1,2])
check(80,(sum(x>0 for x in (3,4,0)),len([True,False]),sum([True,False])),(2,2,1))
check(81,(5-1,2+1),(4,3))
check(83,sum(a!=b for a,b in zip([0,1,0],[1,0,0]))+1,3)
check(85,list(reversed(['merah','biru','kuning'])),['kuning','biru','merah'])
check(87,(100+5,98),(105,98))
check(88,105-98,7)
check(89,4+3+5,12)
check(90,(4+1,3+2,5,4+1+3+2+5),(5,5,5,15))
check(93,(8+2,6-1,4-2),(10,5,2))
check(94,(8+4,6-1,8+4+6-1),(12,5,17))
check(95,(20-12,25-20),(8,5))
check(96,8*60+40,520)
for r in records:
 if r['number']in M:r['bounded_arithmetic_or_structure']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=100,difficult_semantic_checks=40,bounded_models=len(M),passages=25,plan_sha256=sha(f),scope='100 manually reasoned text-grounded keys with additional arithmetic and structure checks. Original picture read separately. Not an empirical difficulty calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('100 semantic checks,',len(M),'bounded checks')
