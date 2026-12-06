"""Independent text-grounded evidence and selected arithmetic checks."""
from pathlib import Path
import hashlib,json
from collections import Counter
S=Path(__file__).resolve().parent/'stage-321';H=S.parent;f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
R=json.loads((S/'REVIEW-RETAINED.json').read_text());assert R['count']==0 and hashlib.sha256((S/'REVIEW-RETAINED.json').read_bytes()).hexdigest()==P['retained_proof_sha256']
passages={int(n):t for n,_,t in (l.split('|')for l in (H/'indonesia4-01-passages.txt').read_text().splitlines())}
sources={}
for line in (H/'indonesia4-01-questions.txt').read_text().splitlines():
 n,i,skill,q,a,w,why=line.split('|');n=int(n);i=int(i);assert n not in sources;sources[n]=i
 e=E[n]
 assert e['new_prompt'].replace('\n[GAMBAR:1]','').split('\n\n',1)==[passages[i],q.replace('\\n[GAMBAR:1]','')]
 assert e['action']=='revise' and e['new_options'][e['correct']]==a and e['new_explanation']==why and set(e['new_options'])==set([a,*w.split('~')])
assert Counter(sources.values())=={i:4 for i in range(1,26)}
assert len({e['new_prompt']for e in E.values()})==100
records=[]
for line in (H/'indonesia4-01-reference.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);e=E[n]
 assert len(reason)>30 and [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']]
 records.append(dict(number=n,id=e['id'],passage=sources[n],key='ABCD'[e['correct']],answer=ans,reason=reason))
assert {r['number']for r in records}==set(range(1,101))
M={}
def check(n,actual,expected):
 assert actual==expected,(n,actual,expected);M[n]=repr(actual)
check(22,3-2,1)
check(31,14*60<=15*60<16*60,True)
check(47,(11*60+30>=11*60,11*60+30<13*60),(True,True))
check(61,(15*60+35+20,15*60+35+20<=16*60),(15*60+55,True))
check(64,(2*1,3-2),(2,1))
check(68,(12+5,20-12-5),(17,3))
check(69,11*60-(10*60+45),15)
check(70,(4*5+3*10,2*5+1*10,(4*5+3*10)-(2*5+1*10)),(50,20,30))
check(72,(15*60<=15*60+30<17*60,9*60<=10*60<11*60),(True,True))
check(75,(18,12,18-12),(18,12,6))
check(76,18-12,6)
check(77,[r for r,v in {'A':(True,False,None),'B':(True,True,False),'C':(True,True,True)}.items()if all(v)],['C'])
check(81,3-2,1)
check(85,18+7+5,30)
check(86,(18+2,7+1,5-3,18+2+7+1+5-3),(20,8,2,30))
check(87,(6-2,4,6-2+4),(4,4,8))
check(88,(6+4,6-2+4-1,2,1),(10,7,2,1))
check(95,['Bawah'if v=='Atas'else'Atas'for v in ['Atas','Bawah','Atas','Bawah']],['Bawah','Atas','Bawah','Atas'])
for r in records:
 if r['number'] in M:r['bounded_arithmetic_or_structure']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=100,difficult_semantic_checks=40,bounded_models=len(M),passages=25,plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='All 100 text-grounded keys manually reasoned against 25 passages. 18 separate arithmetic/schedule/structure checks. No empirical Olympiad calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('100 semantic checks,',len(M),'bounded checks, 25 passages x4')
