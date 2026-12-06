"""Manual independent semantic key reference for difficult Pancasila applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-262';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==50
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'musik3-06-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
from itertools import product,permutations,combinations
assert len([c for c in combinations(range(2,8),3) if min(b-a for a,b in zip(c,c[1:]))>1])==4
rot=lambda v:min(v[i:]+v[:i] for i in range(len(v)))
assert len({rot(v)for v in set(permutations('TTKK'))})==2
assert len({min(v,v[::-1])for v in permutations('TKM')})==3
assert sum(v==v[::-1]for v in product('TK',repeat=3))==4
assert len([v for v in product(range(1,4),repeat=2)if sum(v)==4])==3
assert len([v for v in set(permutations('TTTKK'))if 'KK' not in ''.join(v)])==6
assert [(a,b)for a,b in product(range(1,7),repeat=2)if 3*a+4*b==18]==[(2,3)]
assert tuple(2*a+2*b for a,b in zip((4,2,1),(3,3,0)))==(14,10,2)
assert {''.join(v)for v in set(permutations('LSSD'))if v.index('D')in (1,2)and abs(v.index('D')-v.index('L'))>1}=={'SDSL','LSDS'}
assert len([v for v in set(permutations('TTTTKKD'))if v[0]==v[-1]=='T' and not any(a!='T'and b!='T'for a,b in zip(v,v[1:]))])==3
assert sum(sum(v)==5 for v in product([1,2],repeat=3))==3
assert [(a,b)for a,b in product(range(6),repeat=2)if a+b==5 and 2*a+3*b==12]==[(3,2)]
assert all(v.count('D')%2==0 for v in product('TD',repeat=6)if v==v[::-1])
assert min(len(set(a)&set(b))for a in combinations(range(7),5)for b in combinations(range(7),4))==2
assert len([v for v in permutations('ABCD')if v[-1]=='D'and v.index('A')<v.index('B')])==3
assert sum(2*a+3*b==14 for a,b in product(range(1,8),repeat=2))==2
assert ''.join({'T':'K','D':'D','K':'T'}[c]for c in 'TKDT'[::-1])=='KDTK'
assert [i+1 for i,(a,b)in enumerate(zip('TKDTTKTD','TKDTTKDD'))if a!=b]==[7]
assert 4*3+2==4*2+5+1
assert [k for k,v in {'P':{1,2,3,4,6,8},'Q':{1,3,4,6},'R':{1,3,5,7}}.items()if {4,6}<=v and not v&{7,8}]==['Q']
assert sum(2 if c=='L'else 1 for c in 'LDLLDL')==10
assert len([v for v in set(permutations('TTKD'))if v[1]=='D' and v[-1]!='T'])==1
assert (6-1,3*2+3)==(5,9)
assert 4+3==7 and 4+3+1==8
assert [(a,4-a)for a in range(5)if 2*a+4-a==6]==[(2,2)]
assert [k for k,v in {'P':(1,3),'Q':(1,2),'R':(1,4)}.items()if (v[1]-v[0])%4==2]==['P']
assert [v for v in combinations((1,3,5),2)if v[1]-v[0]>=3]==[(1,5)]
assert ({2,4,6,8}-{8}|{7})=={2,4,6,7}
assert 'TKDTKD'[:3]+'KTD'=='TKDKTD'
diff=lambda a,b:sum(x!=y for x,y in zip(a,b))
assert (diff((8,2,'T'),(8,1,'T')),diff((8,2,'T'),(8,2,'K')),diff((8,1,'T'),(8,2,'K')))==(1,1,2)
old=frozenset({1,4,6,7});target=frozenset({1,3,6,8})
def moves(v):
 return {v-{a}|{b}for a in v for b in set(range(1,9))-v}|{frozenset({1:3,2:4,3:1,4:2}.get(a,a)for a in v)}
assert target not in moves(old) and any(target in moves(v) for v in moves(old))
assert {''.join(v)for v in product('AB',repeat=3)if v[0]=='A'and sum(3 if c=='A'else 1 for c in v)==7}=={'AAB','ABA'}
assert [v for v in combinations(range(2,6),2)if v[1]-v[0]==3]==[(2,5)]
assert not [v for v in set(permutations('ASSB'))if v[0]!=v[-1] and v[0]!='S' and v[-1]!='S'and 'SS'not in ''.join(v)]
assert len([v for v in permutations('ABC')if v.index('A')<v.index('C') and v[0]!='B'])==2
assert not [v for v in set(permutations('TTKD'))if v[1]=='D'and 'TT'not in 'TDKT'+''.join(v)]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent rereading of all 40 difficult pattern creation tasks and enumerations, duration, onset, rotations, symmetry, transitions and evidence; not empirical performance testing.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 hard pattern creation checks; 50 retained hashes')
