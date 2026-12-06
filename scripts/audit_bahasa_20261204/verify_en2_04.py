"""Independent card arrangement checks, no model of physical routes."""
from pathlib import Path
from itertools import permutations,product
import json,hashlib
S=Path(__file__).resolve().parent/'stage-124';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
board={'library':(0,0),'classroom':(0,1),'office':(0,2),'garden':(1,0),'canteen':(1,1),'playground':(1,2)}
def adj(a,b,m=board):return m[a][0]==m[b][0]and abs(m[a][1]-m[b][1])==1
def opp(a,b,m=board):return m[a][0]!=m[b][0]and m[a][1]==m[b][1]
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
m=board.copy();m['office'],m['classroom']=m['classroom'],m['office']
assert unique(k for k in m if opp(k,'canteen',m)and adj(k,'library',m))=='office'
valid62=[]
for v in permutations(range(4)):
 a,b,c,d=v
 if a==0 and b==2 and c==3:valid62.append(d)
assert valid62==[1]
valid64=[x for x in permutations(['library','classroom','office'])if abs(x.index('library')-x.index('classroom'))==abs(x.index('library')-x.index('office'))==1]
assert len(valid64)==2 and all(x[1]=='library'for x in valid64)
mir={k:(r,2-c)for k,(r,c)in board.items()}
assert mir['library'][1]>mir['office'][1] and opp('classroom','canteen',mir)
valid74=[x for x in permutations(['library','classroom','office','canteen'])if x[0]=='library'and x[-1]=='office'and x[1]=='classroom']
assert valid74==[('library','classroom','canteen','office')]
valid76=[x for x in permutations(['library','classroom','office','garden','canteen'])if x[0]=='library'and x[-1]=='canteen'and x[1]=='classroom'and x[-2]=='garden']
assert valid76==[('library','classroom','office','garden','canteen')]
valid87=[x for x in permutations(['classroom','library','office','canteen'])if x[-1]=='canteen'and x.index('library')in (1,2)and x.index('classroom')<x.index('library')and abs(x.index('library')-x.index('office'))==1]
assert valid87==[('classroom','library','office','canteen'),('classroom','office','library','canteen')]
assert not [k for k in board if adj(k,'library')and adj(k,'garden')]
def flags(x):
 l,c,o=x.index('library'),x.index('classroom'),x.index('office')
 return dict(P=l<c,Q=o>c,R=abs(l-o)==1,S=min(l,o)<c<max(l,o))
assert {unique(k for k,val in flags(x).items()if not val)for x in permutations(['library','classroom','office'])if sum(flags(x).values())==3}=={'R'}
def key(n):return E[n]['new_options'][E[n]['correct']]
A={
61:unique(k for k in m if opp(k,'canteen',m)and adj(k,'library',m)),
62:'Kanan atas, opposite office',
64:'library berada between classroom and office; kiri/kanan dua ujung belum ditentukan',
66:'Library di kanan office; classroom tetap opposite canteen.',
67:'Office dan garden',
68:'Classroom A',
69:'The classroom is next to the library. The classroom is between the library and the office.',
73:'Balon Beni; Rani berada di classroom.',
74:'The canteen is between the classroom and the office.',
76:'–'.join(valid76[0]),
78:f"Nia: {unique(k for k in board if opp(k,'office'))}; Danu: {unique(k for k in board if opp(k,'canteen'))}",
81:'Is the office on the left of the library?',
85:'L memperoleh stiker biru dan buku; X bisa library atau classroom.',
87:'; atau '.join('–'.join(x)for x in valid87),
89:unique(k for k in board if adj(k,'classroom')and k!='office'),
92:'Tidak ada; classroom tetangga library, canteen tetangga garden.',
93:unique(set(['classroom','garden'])&set(['garden','library'])),
95:'The library is opposite the garden.',
96:'R',
99:' atau '.join(k for k in ['library','classroom','office','garden']if ((k=='library')+(k!='classroom'))==1)
}
assert all(key(n)==v for n,v in A.items()),[(n,key(n),v)for n,v in A.items()if key(n)!=v]
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==37
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-POSISI.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(A),retained_hash_checks=37,method='Paper card relative positions, permutations, two rows, truth conditions and set intersections; selected hard tasks only.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in A.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(A),'selected hard card logic checks;37 retained hashes')
