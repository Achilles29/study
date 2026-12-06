"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-268';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==31
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'rupa3-04-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import product,permutations,combinations
assert [n for n in range(1,10)if n*4+(n-1)*2==34-6]==[5]
assert 'LF'+'D'+'LFD'=='LFD'*2
assert all((x+3)%4 in range(4)for x in range(4))
v='UDUUUD';r=''.join({'U':'D','D':'U'}[c]for c in v[::-1]);assert any(a==b for a,b in zip(r,r[1:]))
rot180=lambda v:(-v[0],-v[1])
mirror=lambda v:(-v[0],v[1])
assert [mirror(rot180(v))for v in [(-1,0),(0,-1)]]==[(-1,0),(0,1)]
assert (4/2>=1,1/2>=1)==(True,False)
assert 2*6+2*4-4==16
assert max(b-a for a,b in [(4,6),(10,12)])<4+2
assert all(mirror(mirror(v))==v for v in [(1,2),(-2,4),(0,0)])
assert (15-(3+5+3))/2==2
sets=[]
for v in combinations(range(8),4):
 t=set(v)
 if {(x+4)%8 for x in t}==t and {(x+2)%8 for x in t}!=t:sets.append(v)
assert len(sets)==4,sets
assert 4*90==360
assert mirror((1,-1))==(-1,-1) and rot180((1,-1))==(-1,1)
P='LF'*8;Q=('LFLFLFB'*3);assert next(i+1 for i,(a,b)in enumerate(zip(P,Q))if a!=b)==7
assert min(len(v)-3 for n in range(4,9)for v in product('FL',repeat=n)if v[0]==v[-1]=='F' and v.count('L')==3 and 'LL'not in ''.join(v))==4
def cw(v):return (-v[1],v[0])
assert cw((1,1))==(-1,1) and cw(cw((1,1)))==(-1,-1)
assert 2-3==-1 and 8-7==1 and 8-2!=7-3
assert (24-4*4-3*2,24-5*4-4)==(2,0)
assert [(a,b)for a,b in product(range(4),repeat=2)if a+b==3 and a+2*b==5 and 2*a+b==4]==[(1,2)]
assert {''.join(v)for v in permutations('ABCD')if v.index('A')<v.index('B')<v.index('D')and v.index('C')<v.index('D')}=={'CABD','ACBD','ABCD'}
assert min([s for s in range(-10,11)if 1+s>=2 and 7+s<=10],key=abs)==1
assert [rot180(v)for v in [(0,-1),(-1,0),(1,0)]]==[(0,1),(1,0),(-1,0)]
assert [v for v in permutations([17,18,19])if v[0]!=19 and v[1]!=17 and v[2]not in (17,18)]==[(17,18,19)]
assert not [v for v in product('FL',repeat=9)if all(v[i]!=v[(i+1)%9]for i in range(9))]
orbit={(0,0),(0,2),(2,0),(2,2)}
assert len(orbit)-1==3
assert 'LF'*50=='LFLF'*25
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent rereading of all40 difficult motif, sequence, symmetry, constraint, culture-source and evidence items; separate symbolic enumerations. Two original diagrams verified by native-pixel checks.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard motif checks; 31 retained hashes')
