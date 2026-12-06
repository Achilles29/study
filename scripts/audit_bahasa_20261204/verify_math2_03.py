"""Independent grouping, finite counting and grid model for all SD2 multiplication items."""
from pathlib import Path
from itertools import combinations,combinations_with_replacement,permutations,product
from collections import Counter
import json,hashlib
S=Path(__file__).resolve().parent/'stage-115';p=S/'PLAN.json';P=json.loads(p.read_text());entries={e['number']:e for e in P['entries']}
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
def plus(k,n):return ' + '.join([str(n)]*k)
def cellset(r,c):return set(product(range(r),range(c)))
def edge(r,c):return {(i,j)for i,j in cellset(r,c)if i in (0,r-1)or j in (0,c-1)}
def diag(n):return {(i,j)for i,j in cellset(n,n)if i==j or i+j==n-1}
def matchings(items):
 if not items:return 1
 a,*rest=items
 return sum(matchings(rest[:i]+rest[i+1:])for i in range(len(rest)))
def max_bad(capacities,predicate):
 return max(sum(x)for x in product(*(range(i+1)for i in capacities))if not predicate(x))
def distinct_grid_pairs(r,c,pred):return sum(pred(a,b)for a,b in combinations(cellset(r,c),2))
white=cellset(4,4)-{(0,0),(0,3),(3,0),(3,3)}
tiles=[{(0,1),(0,2)},{(1,0),(1,1)},{(1,2),(1,3)},{(2,0),(2,1)},{(2,2),(2,3)},{(3,1),(3,2)}]
assert set.union(*tiles)==white and sum(map(len,tiles))==len(white) and all(sum(abs(a-b)for a,b in zip(*t))==1 for t in tiles)
# All references derived from group sizes, visual counts, enumerated arrangements and exact constraints.
A={
1:3*2,2:4*3,3:5*2,4:2*4,5:plus(3,3),6:f'{3} kelompok berisi {4}',7:5-3,8:plus(4,2),9:3*5,10:6*2,11:2*7,12:f'P dan Q sama-sama mempunyai {4*4} titik.'if 4*4==2*8 else 'tidak sama',13:3*6,14:unique(k for k,r,c in [('kartu P',2,6),('kartu Q',2,8),('kartu R',4,4),('kartu S',2,5)]if (r,c)==(2,8)),15:len([3]*5),16:len([2]*4),17:4*5,18:2*9,19:12//3,20:6*4,21:7*2,22:plus(3,4),23:f'{4} × {5}',24:2*10,25:(5+1)*2,26:plus(3,4),27:8*2,28:4*(2+1),29:'Ketiga kelompok sama banyak'if len({4,4,4})==1 else 'berbeda',30:plus(2,5),
31:(7-1)*4,32:5*(6-2),33:28//4,34:3*(5+2),35:plus(4+2,6),36:'Kedua rak sama banyak'if 3*8==4*6 else 'berbeda',37:(35-5*6)//5,38:4*8-3,39:5*(4-2),40:6*9-4,41:(7-2)*5,42:(44-8*4)//4,43:6*(6+1),44:5*(7-1),45:f'{6} kantong berisi {3} kartu',46:4*9-5,47:30-8*3,48:5*8-6,49:(3+2)*6,50:24//6,51:5*8-4*8,52:(4+1)*7,53:(9-2)*4,54:6*5+5,55:f'Kelompok pertama, lebih banyak {3*7-4*5}',56:2*9+6,57:(8-1)*5,58:7*2,59:(32-6*4)//4,60:7*3+2,
61:len([g for g in range(2,9)if 24%g==0]),
62:len(edge(4,6)),
63:len(diag(5)),
64:len(list(product(range(2),repeat=6))),
65:sum(all(s.count(k)==2 for k in range(3))for s in product(range(3),repeat=6)),
66:matchings(list(range(6))),
67:sum(a[0]!=b[0] for a,b in combinations(product(range(4),range(3)),2)),
68:sum(i+2<=5 and j+3<=6 for i,j in cellset(5,6)),
69:4*(8-1)+1,
70:len({r*c for r,c in product([3,4,5],[4,5,6])}),
71:len(list(product(range(5),range(3),range(2)))),
72:abs(len(edge(3,8))-len(edge(4,6))),
73:max_bad([4]*4,lambda x:max(x)>=2)+1,
74:distinct_grid_pairs(3,4,lambda a,b:sum(abs(i-j)for i,j in zip(a,b))==1),
75:len(cellset(4,4)-diag(4)),
76:len(list(permutations(['B','C','D']))),
77:max_bad([2]*4,lambda x:sum(v==2 for v in x)>=2)+1,
78:len({a*b for a,b in product(range(2,5),repeat=2)}),
79:sum(sum(x)==12 for x in product(range(2,13,2),repeat=3)),
80:len({(r,c)for r,c in cellset(5,5)if (r==2 or c==2)and (r,c)!=(2,2)}),
81:max_bad([4]*5,lambda x:sum(v>=2 for v in x)>=2)+1,
82:unique(k for k in range(7)if 5*k+3*(6-k)==24),
83:sum(2*a+5*b==20 for a,b in product(range(11),range(5))),
84:len(white)//2,
85:len(list(combinations_with_replacement(range(3),2))),
86:sum(abs(s.index('A')-s.index('B'))==1 for s in permutations('ABCD')),
87:sum(sum(s)==8 for k in range(1,5)for s in product([2,4],repeat=k)),
88:sum((a,b)!=('biru','biru')for a,b in product(['merah','hijau','biru'],['hitam','putih','biru'])),
89:sum(sorted(Counter(s).values())==[1,2] for s in product(range(3),repeat=3)),
90:sum(a[0]==b[0]for a,b in combinations(product(range(3),range(3)),2)),
91:len(list(combinations(range(4),2))),
92:len(set(permutations('MMBH'))),
93:len(list(combinations(range(5),2))),
94:len({(r,c)for r,c in cellset(5,6)if r==0 or c==0}),
95:len(list(permutations(range(4)))),
96:distinct_grid_pairs(4,4,lambda a,b:a[0]==b[0]or a[1]==b[1]),
97:sum(a*b==12 for a,b in permutations(range(1,5),2)),
98:unique(x for x in range(1,26)if 3*x+2==4*x-3),
99:unique(k for k in range(6)if k*3+(5-k)*2==12),
100:unique(k for k in range(6)if k*4+(5-k)*2==14)
}
assert set(A)==set(entries)==set(range(1,101))
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==69
for rec in r['records']:
 e=entries[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
check=[]
for n,e in entries.items():
 k=e['new_options'][e['correct']];assert k==str(A[n]),(n,k,A[n]);check.append({'number':n,'id':e['id'],'answer':str(A[n]),'action':e['action'],'key_correct':True})
(S/'UJI-MATEMATIKA.json').write_text(json.dumps({'status':'passed','count':100,'hard_count':40,'retained_verified':69,'revised_verified':31,'plan_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'method':'Independent arithmetic, finite enumeration of labeled partitions, matchings, grids, combinations, maximum non-guarantee for pigeonhole tasks, and tiling witness; visual group checks and retained hashes.','checks':check},ensure_ascii=False,indent=2)+'\n')
print('100 independent grouping and enumeration checks including 40 difficult and 69 retained')
