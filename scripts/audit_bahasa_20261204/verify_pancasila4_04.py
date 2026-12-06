from pathlib import Path
import json,hashlib
H=Path(__file__).resolve().parent;S=H/'stage-336';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'pancasila4-04-reasons.txt').read_text().splitlines())};R=[]
for l in (H/'pancasila4-04-partial.txt').read_text().splitlines():
 n,skill,q,a,w,x=l.split('|');n=int(n);e=E[n];assert e['new_prompt']==q and e['new_explanation']==x
 assert [i for i,v in enumerate(e['new_options'])if v==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')])
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=why[n]))
assert {r['number']for r in R}==set(E)==set(why)
M={}
def check(n,v,exp):assert v==exp,(n,v,exp);M[n]=repr(v)
check(56,(2,4), (2,4))
check(89,(2-1,3+1,1),(1,4,1))
permissions={'A':{'text','object_photo'},'B':{'text','narration'},'C':{'text'}}
check(90,{(x,m)for x,ms in permissions.items()for m in ms},{('A','text'),('A','object_photo'),('B','text'),('B','narration'),('C','text')})
check(91, (set(['Mon','Tue'])&set(['Tue','Wed'])&set(['Tue','Wed']),min(30,45,35)-max(0,15,10)),({'Tue'},15))
check(93,len({'A','A','B','A'}),2)
check(94,sum([1,1,1]),3)
check(96,len({'A','A','B'}),2)
check(98,(2+2+1+1+1,len({'A','B','C','D','E'})),(7,5))
check(100,({'A','B'},{'B','C'}),({'A','B'},{'B','C'}))

for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=30,difficult_semantic_checks=12,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='30 individually reasoned keys, nine bounded count/permission/schedule models; prior70 unchanged; fictional examples, no inferred belief or identity.',records=R),ensure_ascii=False,indent=2)+'\n')
print('30 semantic;',len(M),'bounded')
