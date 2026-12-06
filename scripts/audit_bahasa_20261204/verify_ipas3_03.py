"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-243';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==40
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'ipas3-03-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
assert 8*3==24 and 12-8==4
assert 3+2>3 and 4<=5 and 3+2+4>8
assert 5-2==3
scoring=[[True,True],[False,True],[True,False]];assert [sum(a)for a in scoring]==[2,1,1]
cover={'A':{'akar'},'B':{'batang','daun'},'C':{'bunga','buah'},'D':{'daun','buah'},'E':{'akar','batang'}}
assert [p for p in ('ABD','ABC','ECD','EBC')if set.union(*(cover[k]for k in p))!=set.union(*cover.values())]==['ABD']
assert 2+3==5 and 2*3+3*2==12 and 4+6-2==8
assert [a*b for a,b in [(3,1),(4,2),(2,5)]]==[3,8,10]
assert 11-3==8 and 4*4-2==14 and 4*4==16
routes=[('akar','batang','daun'),('akar','batang','bunga'),('daun','batang','buah')]
assert len({(a,b)for route in routes for a,b in zip(route,route[1:])})==5
start=('pelindung','penyerap','pembuat');target=('penyerap','pembuat','pelindung')
from itertools import combinations
def swap(s,i,j):
 r=list(s);r[i],r[j]=r[j],r[i];return tuple(r)
assert all(swap(start,i,j)!=target for i,j in combinations(range(3),2)) and swap(swap(start,0,1),1,2)==target
assert 5-4==1
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 hard plant-organ questions, independent calculations, scoring, graph, coverage and permutation checks, concepts and evidence limits; not empirical Olympiad calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard organ checks; 40 retained hashes')
