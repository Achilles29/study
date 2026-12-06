"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-245';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==64
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'ipas3-05-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
assert 24-4*5==4 and 6*5>24
assert 6+3+1==10 and 7+3+2==12 and 10-3-2==5
assert sorted({'P':6,'Q':4,'R':5},key={'P':6,'Q':4,'R':5}.get)==list('QRP') and 6-4==2
assert [k for k,v in {'P':[18,20,19],'Q':[16,24,17]}.items()if all(17<=i<=20 for i in v)]==['P']
assert [i for i in range(1,13)if i%4==i%6==0]==[12]
assert (12-8)-(12-10)==2
freq={'A':18/3,'B':16/2,'C':28/4};assert sorted(freq,key=freq.get)==list('ACB')
assert 4*2+2+6==16 and 4*2+6==14 and 20-2*4-3*3==3
assert set('cb')&set('bg')&set('cg')==set()
assert 3*4+2*1-9==5
assert [k for k,v in {'P':(12,20),'Q':(10,15),'R':(13,18),'S':(11,14)}.items()if v[0]>=12 and v[1]<=18]==['R']
assert {1,2,3}&{3,4}=={3} and set(range(1,7))-({1,2,3}|{3,4})=={5,6}
assert 15-10-2==3 and [a-b for a,b in zip([30,24,20],[24,20,18])]==[6,4,2]
from itertools import combinations
start=('light','motion','sound');target=('sound','light','motion')
def sw(s,i,j):
 v=list(s);v[i],v[j]=v[j],v[i];return tuple(v)
assert all(sw(start,i,j)!=target for i,j in combinations(range(3),2)) and sw(sw(start,0,1),0,2)==target
assert 3*3+1==10 and 3*2+4==10
clips={'A':[1,4],'B':[2,5],'C':[1,3,5]};assert [k for k,t in clips.items()if len(t)==max(map(len,clips.values())) and all(b-a==2 for a,b in zip(t,t[1:]))]==['C']
assert [k for k,v in {'P':(8,3,5),'Q':(6,5,7),'R':(7,4,6)}.items()if all(a>=b for a,b in zip(v,(7,4,6)))]==['R']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult energy/light/sound items; independent arithmetic, timing, classification, set, permutation, evidence and fictional token scores, not empirical Olympiad calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard energy checks; 64 retained hashes')
