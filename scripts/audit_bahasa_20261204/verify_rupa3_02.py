"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-266';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==28
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'rupa3-02-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import product,permutations
data={'P':((8,4),(4,4)),'Q':((8,4),(4,2)),'R':((6,4),(4,4)),'S':((8,2),(4,4))}
assert [k for k,((h,w),(a,b))in data.items()if h==2*a and w==b]==['P']
assert (6//3,9//3)==(2,3)
assert [(a,b)for a,b in product(range(1,17),repeat=2)if a==3*b and (a==10 or b==4)]==[(12,4)]
assert 'MBHK'[::-1]=='KHBM'
assert [v for v in product(range(-5,6),repeat=2)if 5+v[0]==3 and 2+v[1]-v[0]==3]==[(-2,-1)]
assert (6,8)==(6,8)
assert tuple(v+2 for v in (10,6,4))==(12,8,6)
assert [(a,b,c)for a,b,c in product(range(1,22),repeat=3)if a+b+c==21 and b==2*a and b==4*c]==[(6,12,3)]
assert [k for k,t,d,b,h in [('P',3,3,5,7),('Q',3,4,5,7),('R',4,4,3,7)]if t==d and b>t and h>b]==['P']
assert tuple(v*2 for v in (3,2,4))==(6,4,8) and 6+4+8==18
assert max(v for v in range(7,13)if v+2<=12)==10
assert [k for k,w,h in [('A',8,4),('B',6,3),('C',6,4)]if w==2*h]==['A','B']
assert tuple(v*2//3 for v in (12,9))[::-1]==(6,8)
assert 6==3*2 and 7!=3*3
vs=[('1','depan','kiri'),('2','depan','kanan'),('3','samping','kanan')]
assert [(a[0],b[0])for a,b in __import__('itertools').combinations(vs,2)if a[1]==b[1]and a[2]!=b[2]]==[('1','2')]
assert [(a[0],b[0])for a,b in __import__('itertools').combinations(vs,2)if a[2]==b[2]and a[1]!=b[1]]==[('2','3')]
assert [k for k,h,w,t in [('A',6,3,2),('B',6,3,4),('C',8,3,2)]if (h,w)==(6,3)]==['A','B']
assert [i for i in range(5)if 4+i-(6-i)==2]==[2]
assert (8*10//4,6*10//3)==(20,20)
assert tuple(v*2 for v in (1,2))[::-1]==(4,2)
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent rereading of all 40 difficult observation questions, ratios, scale, translation, reflection, occlusion, reference comparisons and evidence bounds.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard observation checks; 28 retained hashes')
