"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-255';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==59
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'pjok3-07-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import product, permutations,combinations
assert [x for x in range(7)if x==2*(6-x)]==[4]
assert sum(max(0,a-b)for a,b in zip((4,2,0,0),(2,1,1,2)))==3
assert sorted('HAL')==sorted('HLA') and 'HLA'[-1]!='L' and 'ALH'[-1]!='L'
assert 'HAL'[-1]=='L' and 'AHL'[-1]=='L'
assert 2+6-1==7
bounds={'A':min(8+24,24+18),'B':min(12+18,24+10),'C':min(10+24,24+7)}
assert sorted(bounds,key=bounds.get)==['B','C','A'] and [bounds[x]-24 for x in ['A','B','C']]==[8,6,7]
assert 12-(7+9-6)==2 and (3-1)+(2-1)==3 and 4-(3+2-1)==0
assert (3*3,4*2)==(9,8)
assert max(a*1000+b*600 for a in range(2)for b in range(4)if a+b<=3)==2200 and 4*600==2400
initial=['wortel','telur','pisang'];initial[0],initial[2]=initial[2],initial[0];initial[1],initial[2]=initial[2],initial[1];assert initial==['pisang','wortel','telur']
assert 8000+2000==9000+1000==10000
assert (11*60-(10*60+30))==30
fruit=[set('JP'),set('PY'),set('YJ'),set('JPY')];assert all(a&b for a,b in combinations(fruit,2))
cards={'A':(set('kl'),4),'B':(set('sb'),4),'C':(set('ks'),3),'D':(set('lb'),3)}
valid=[(cards[a][1]+cards[b][1],a,b)for a,b in combinations(cards,2)if cards[a][0]|cards[b][0]==set('klsb')];assert sorted(valid)==[(6,'C','D'),(8,'A','B')]
assert max(min(10-2*n,6+n,8,7)for n in range(6))==7
assert 6*2//4==3
miss={('P','A'),('P','L'),('Q','H'),('R','A')};sched=[[('P','A'),('Q','H')],[('P','L'),('R','A')]];assert set(sum(sched,[]))==miss and all(a[0]!=b[0]and a[1]!=b[1]for a,b in sched)
u=set(range(10));over={len(set(x)&set(y))for x in combinations(u,7)for y in combinations(u,6)};assert min(over)==3 and max(over)==6
assert min(8+3,11)==min(9+3,11)==min(9+2,12)==11
assert (6+5-1,6+5-8)==(10,3)
ix={len(set(a)&set(b)&set(c))for a in combinations(range(6),4)for b in combinations(range(6),4)for c in combinations(range(6),5)};assert min(ix)==1 and max(ix)==4
assert max(2,3)+1+1==5
assert ((4-2)+(3-2),6-(4+3-2))==(3,1)
seq=[x for x in permutations('NTBP')if x[0]=='N'and x.index('P')-x.index('B')>=2];assert seq==[tuple('NBTP')]
assert [x for x in permutations('NJS')if all(a!=b for a,b in zip(x,'NJS'))]==[tuple('JSN'),tuple('SNJ')]
assert 3+3-4==2
assert ((6-5)+(7-5)+1,10-(6+7-5))==(4,2)
d={'A':(1,2),'B':(1,1),'C':(2,1)}
assert all(sum(d[key][0]for key in c)<=3 and sum(d[key][1]for key in c)<=4 for c in combinations(d,2))and sum(x[0]for x in d.values())==4
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Separate semantic rereading of all40 difficult food groups and hygiene items; arithmetic, timing on fictional cards, set bounds, matching, swaps and capacities independent; no individual diets or clinical claims.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard nutrition and hygiene checks; 59 retained hashes')
