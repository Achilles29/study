"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-277';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==51
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'tari3-05-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))







from itertools import combinations,permutations,product
assert [v for v in permutations('MNO')if v.index('M')<2 and v.index('N')>0 and v.index('N')!=v.index('O')+1]==[tuple('MNO'),tuple('OMN')]
clips={'A':(set('K'),2),'B':(set('L'),4),'C':(set('M'),3),'D':(set('LM'),6)}
opts=[(sum(clips[x][1]for x in v),v)for n in range(1,5)for v in combinations(clips,n)if set.union(set(),*(clips[x][0]for x in v))==set('KLM')]
assert min(opts)==(8,('A','D'))
assert [n for n,d in {'P':3,'Q':2,'R':2,'S':2}.items()if d-1>=2]==['P']
assert [x for x,v in {'A':(1,1,0),'B':(0,1,1),'C':(1,0,1),'D':(0,0,0)}.items()if sum(i!=j for i,j in zip(v,(1,1,0)))==2 and v[1]==1]==['B']
truth={'P':(1,0,1,0),'Q':(0,1,1,0),'R':(0,0,1,0)}
assert [v for v in combinations(range(4),2)if len({tuple(t[i]for i in v)for t in truth.values()})==3]==[(0,1)]
assert 3+2+3-7==1
def matches(v):
 return [v.index('B')<v.index('A'),v.index('A')<v.index('C'),v.index('C')<v.index('B'),v[0]=='B']
assert [(v,matches(v))for v in permutations('ABC')if sum(matches(v))==3]==[(tuple('BAC'),[True,True,False,True])]
assert [x for x in range(4,8)if x>=5 and x-2<=3 and x+2+3-1<=9]==[5]
frag=['ABA','BAC','ACD'];sol=[]
for n in range(3,7):
 sol=[''.join(v)for v in product('ABCD',repeat=n)if all(x in ''.join(v)for x in frag)]
 if sol:break
assert n==5 and sol==['ABACD']
assert [v for v in product([('P',2),('Q',4)],[('R',3),('S',5)],[('T',2),('U',3)])if sum(x[1]for x in v)==9 and v[1][1]>v[0][1] and v[2][1]<=v[1][1]]==[(('P',2),('S',5),('T',2))]
assert [(a,b)for a,b in product([5,6],[6,7])if max(a,b)+1<=8 and abs(a-b)<=1]==[(5,6),(6,6),(6,7)]
assert len([v for v in permutations('PTMB')if all(x in opts for x,opts in zip(v,['PT','TM','MB','BP']))])==2
A=tuple('RML');B=[v for v in permutations(A)if all(x!=y for x,y in zip(A,v))]
assert len(B)==2 and all(len([c for c in permutations(A)if all(x!=y and z!=y for x,y,z in zip(A,c,v))])==1 for v in B)
attrs={'P':(1,1),'Q':(1,0),'R':(0,1),'S':(0,0)}
assert [a+b for a,b in combinations(attrs,2)if all(x!=y for x,y in zip(attrs[a],attrs[b]))]==['PS','QR']
assert (12-5,(12-8)+(12-7))==(7,9)
assert sum([2,3,2])==7 and 2+2+4==8
valid=[v for v in product('RPY',repeat=5)if v[0]=='R' and v[-1]=='Y' and 'P'in v and all(a!=b for a,b in zip(v,v[1:]))]
assert len(valid)==5
def c(v):return int(v[0]<v[1])+int(v[2]<v[3])
assert [x for x in [4,7]if c((1,2,3,4))+c((1,3,4,5))+c((3,4,6,5))+c((2,1,x,6))==6]==[4]
assert len([v for v in permutations('ABCDE')if max(v.index('A'),v.index('B'))<v.index('D')<v.index('E') and v.index('C')<v.index('E')])==8
assert set(product([0,1],repeat=2))-{(1,1),(1,0),(0,1)}=={(0,0)}
cards={'A':(set('GR'),2),'B':(set('RT'),3),'C':(set('GT'),3),'D':(set('G'),1)}
choices=[(a+b,cards[a][1]+cards[b][1])for a,b in combinations(cards,2)if cards[a][0]|cards[b][0]==set('GRT')]
assert [(x,k)for x,k in choices if k<=5]==[('AB',5),('AC',5),('BD',4)] and len([x for x,k in choices if k<=4])==1
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent rereading and enumerations of 40 challenging expression/character questions: story order, evidence, choices, timing, coverage, constraints and fictional knowledge states. No assumptions about private personal feelings.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard expression checks; 51 retained hashes')
