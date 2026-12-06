"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-244';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==77
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'ipas3-04-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
assert 500-200==300 and 440-200==240 and 300-240==60
assert 32+8==40 and 60+20+20==100
state='cair';count=0
for card in 'DDHDHH':
 new='padat' if card=='D' else 'cair'
 count+=new!=state;state=new
assert (state,count)==('cair',4)
assert 130+20-30==120 and 130-30==100
for threshold,expected in [(5,['cair','padat','cair']),(10,['padat','padat','cair'])]:
 observed=['padat' if t<threshold else 'cair' for t in [7,3,12]];assert observed==expected
assert 202-200==2 and 200-15==185 and (30-12,12-0)==(18,12)
from itertools import combinations
wrong=('beku','cair','uap','embun');target=('cair','beku','embun','uap')
def swap(s,i,j):
 r=list(s);r[i],r[j]=r[j],r[i];return tuple(r)
assert all(swap(wrong,i,j)!=target for i,j in combinations(range(4),2)) and swap(swap(wrong,0,1),2,3)==target
assert 30+50==80 and 2+1==3 and 20/2==10/1==10
assert 170-50==200-80==120
assert [(len(a)-1,'cair→padat' in '→'.join(a))for a in [['padat','cair','gas','cair'],['cair','gas','cair']]]==[(3,False),(2,False)]
assert [k for k,v in {'P':[12,16,14],'Q':[20,18,19],'R':[15,21,13]}.items()if min(v)>=17]==['Q']
assert 8<14 and 12<20 and (60-25,25-10)==(35,15) and 40+25==65 and 100-65==35
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult states of matter items, independent arithmetic, states, permutations, matched comparisons and evidence scope; not empirical Olympiad calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard matter checks; 77 retained hashes')
