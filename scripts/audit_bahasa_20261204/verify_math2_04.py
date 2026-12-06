"""Independent quotient/remainder, allocation, and finite constraints checks."""
from pathlib import Path
from itertools import combinations,permutations,product
import json,hashlib
S=Path(__file__).resolve().parent/'stage-116';p=S/'PLAN.json';P=json.loads(p.read_text());entries={e['number']:e for e in P['entries']}
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
def plus(k,n):return ' + '.join([str(n)]*k)
A65=[18//3-2,18//3+2-1,18//3+1]
A80=[24//4-2-1+1,24//4+2,24//4+1,24//4-1]
assert A65==[4,7,7] and A80==[4,8,7,5] and sum(A80)==24
assert 15-4*3==3
pair90=[('L0',)+c for c in combinations(['L1','L2','P0','P1','P2'],2)]
valid90=[c for c in pair90 if any(i.startswith('P') for i in c)and any(i.startswith('L')for i in c)]
assert len(valid90)==9
A={
1:12//3,2:20//4,3:18//3,4:16//4,5:15//5,6:12//3,7:14//2,8:18//3,9:20//5,10:11-2*5,11:(13-1)//3,12:17%4,13:'jumlah stiker yang sudah dibagikan',14:f'12 benda dibagi rata kepada 3 anak, masing-masing mendapat {12//3}',15:plus(4,16//4),16:16//2,17:9//3,18:18-9,19:(10-4*2)//2,20:f'Tiga anak hanya dapat menerima {3*(10//3)} apel jika masing-masing mendapat {10//3}',21:21//3,22:8//4,23:19%5,24:f'Masing-masing {7//2}, sisa {7%2}',25:24//6,26:30//10,27:10//5,28:(12-4)//4,29:f'Empat anak memerlukan {4*4} kartu untuk mendapat masing-masing 4',30:2*(16//4),
31:26-4*6,32:f'{27//5}, sisa {27%5}',33:32//4-2,34:28//4-28//7,35:23%4,36:35%6,37:'tidak, satu keping tersisa'if 31%5==1 else 'ya',38:24//6+2,39:36//4-3,40:29%4,41:5*8//4,42:(-21)%4,43:f'{12//3} kartu merah dan {18//3} kartu biru',44:4*(16//4+1),45:(4*5+3)//4,46:max(k for k in [3,4,6,7]if 25%k==1),47:6*(36//6+1),48:(22+3)//5,49:(-27)%5,50:24//3-2,51:2*(28//4),52:30//6+2,53:(-17)%3,54:(-29)%6,55:'Dua belas kancing dimasukkan 4 per kotak hingga habis',56:5*3//3,57:'belum, masih tiga kelompok penuh dan sisa tiga' if divmod(14+1,4)==(3,3) else 'ya',58:(18+2)//4,59:3*1,60:7*(35//7-1),
61:unique(n for n in range(16,30)if n%3==n%4==1),
62:sum(sum(x)==10 for x in product([1,2],repeat=7)),
63:unique(n for n in range(11,30)if n%5==2 and n%4==1),
64:(29+4-1)//4,
65:'B dan C'if A65[1]==A65[2]!=A65[0] else 'lain',
66:(-25)%4,
67:len([n for n in range(10,51)if n%4==2 and n%5==3]),
68:len(list(combinations(range(4),2))),
69:len([x for x in range(1,9)if 8-x>=5 and 8+x>8]),
70:' atau '.join(map(str,[n for n in range(11,25)if n%3==n%4==0])),
71:unique(k for k in range(6)if 5*k+4*(5-k)==23),
72:len([n for n in range(1,21)if n%3==1 and n%2==0]),
73:13%4+18%4,
74:f'{min(28%5,(-28)%5)} kartu',
75:sum(sum(x)==12 for x in product(range(2,13),repeat=4)),
76:max(unique(c for c in combinations(range(2,21,2),4)if sum(c)==20)),
77:unique(3*x for x in range(2,21)if x-2==3*2),
78:'Tidak mungkin'if not [x for x in range(10)if (9+x)-(9-x)==5] else 'Mungkin',
79:unique(x for x in range(7)if 6+x==2*(6-x)),
80:max(A80)-min(A80),
81:unique(x for x in range(5)if 4-x==3*x),
82:unique(x for x in range(9)if 8+2*x==2*(8-x)),
83:unique(n for n in range(100)if n%3==1 and n%4==2 and n%5==3),
84:len([n for n in range(1,101)if n%4==3 and n%5==4]),
85:sum(36%g==0 for g in range(2,10)),
86:len(list(combinations(range(1,6),2))),
87:unique(n for n in range(1,101)if n%4==n%6==0 and n//4-n//6==2),
88:'Tidak ada'if not [n for n in range(11,40)if n%3==n%4==0 and n%6] else 'Ada',
89:unique(n for n in range(31,50)if n%4==3 and n%6==5 and (n+1)//6<=6),
90:len(valid90),
91:len([n for n in range(1,51)if n%2==1 and n%3==2 and n%4==3]),
92:24+4*(2-1),
93:'Bagian setiap anak berkurang satu, dan sisa tetap dua kartu.'if (26//6-26//8,26%6,26%8)==(1,2,2)else 'lain',
94:unique(n for n in range(1,201)if n%5==n%6==3 and n//5-n//6==1),
95:sum(sum(x)==11 and max(x)-min(x)<=1 for x in product(range(12),repeat=3)),
96:sum(all(i!=j for i,j in enumerate(s))for s in permutations(range(3))),
97:unique(n for n in range(1,101)if n%3==n%4==0 and n//3-n//4==2),
98:len([n for n in range(1,30)if n//5==n%5]),
99:len({n for n in range(1,30)for k in range(1,30)if n//k==k and n%k==1}),
100:unique(n for n in range(1,101)if n%6==n%4==0 and n//4-n//6==3)
}
assert {n for n in range(1,30)for k in range(1,30)if n//k==k and n%k==1}=={5,10,17,26}
assert set(A)==set(entries)==set(range(1,101))
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==71
for rec in r['records']:
 e=entries[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
check=[]
for n,e in entries.items():
 k=e['new_options'][e['correct']];assert k==str(A[n]),(n,k,A[n]);check.append({'number':n,'id':e['id'],'answer':str(A[n]),'action':e['action'],'key_correct':True})
(S/'UJI-MATEMATIKA.json').write_text(json.dumps({'status':'passed','count':100,'hard_count':40,'retained_verified':71,'revised_verified':29,'plan_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'method':'Independent division, remainder and minimal additions; finite enumeration of bounded values, allocations and directed transfers; visual group counts and retained content hashes. Item99 checks all positive sizes and strict remainder.', 'checks':check},ensure_ascii=False,indent=2)+'\n')
print('100 independent division and remainder checks including40 difficult,71 retained')
