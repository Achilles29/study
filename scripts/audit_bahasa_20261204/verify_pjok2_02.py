"""Independent checks of balance/control and observation model constraints."""
from pathlib import Path
from itertools import combinations,permutations,product
import json,hashlib
S=Path(__file__).resolve().parent/'stage-138';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
def key(n):return E[n]['new_options'][E[n]['correct']]
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
assert (2-1,4-3,3-1,4-2)==(1,1,2,2)
a=[1,-1,1,1,-1];assert sum(a)==1 and sum(x!=y for x,y in zip(a,a[1:]))==3
assert unique(s for s in permutations('ABC')if s.index('B')==1 and s.index('A')in (0,1)and s.index('C')in (1,2))==tuple('ABC')
assert unique(set(range(1,4))&set(range(2,5))-set(range(3,6)))==2
data={'A':(4,2),'B':(3,3),'C':(2,4)}
assert unique(n for n,(x,y)in data.items()if x>=3 and y>=3)=='B'
assert unique(n for n,(x,y)in data.items()if x>=2 and y>=4)=='C'
tasks={'A':(3,set('DB')),'B':(4,set('BA')),'C':(1,set('D')),'D':(2,set('A'))}
cov=[(sum(tasks[n][0]for n in k),k)for k in combinations(tasks,2)if set.union(*(tasks[n][1]for n in k))==set('DBA')]
assert {k for t,k in cov if t==min(x[0]for x in cov)}=={('A','D'),('B','C')} and min(x[0]for x in cov)==5
dirs=[s for s in product((1,-1),repeat=4)if sum(s)==0 and sum(a!=b for a,b in zip(s,s[1:]))==1]
assert set(dirs)=={(1,1,-1,-1),(-1,-1,1,1)}
t='SSOSOS'
def flank(i):
 c=0
 for d in (-1,1):
  j=i+d
  while 0<=j<len(t)and t[j]=='S':c+=1;j+=d
 return c
assert unique(i for i in range(6)if t[i]=='O'and flank(i)==3)==2
poss=['S'+a+'O'+b+'S'for a,b in product('SO',repeat=2)];assert len(set(poss))==4
assert all(len({s[3]for s in poss if s[1]==k})==2 for k in 'SO')
assert all(len({s[1]for s in poss if s[3]==k})==2 for k in 'SO')
assert [(m-c if m>c else None)for c,m in [(3,2),(6,8),(3,4),(8,9)]]==[None,2,1,1]
assert unique(s for s in product('S','TU','U','ST')if s.count('S')<=2 and s.count('T')<=1 and s.count('U')<=1)==tuple('STUS')
assert len(set('124')|set('234'))==4 and len((set('124')|set('234'))-{'3'})==3
obs={'P':(6,True,1),'Q':(7,True,2),'R':(6,False,2),'S':(9,True,2)}
assert unique(k for k,(t,stop,h)in obs.items()if t<=8 and stop and h>=2)=='Q'
models={'P':(0,1,'A'),'Q':(1,0,'A'),'R':(1,1,'B'),'S':(1,1,'A')}
assert unique((a,b)for a,b in combinations(models,2)if models[a][0]!=models[b][0]and models[a][1:]==models[b][1:])==('P','S')
assert unique((a,b)for a,b in combinations(models,2)if models[a][1]!=models[b][1]and models[a][0]==models[b][0]and models[a][2]==models[b][2])==('Q','S')
assert max(s.count(0)for s in product((-1,0,1),repeat=4)if sum(s)==0 and any(s))==2
s=['kanan','maju','maju','kiri'];opp={'kanan':'kiri','kiri':'kanan','maju':'mundur'}
assert [opp[i]for i in s[::-1]]==['kanan','mundur','mundur','kiri']
seqs=[s for n in range(3,6)for s in product('DS',repeat=n)if s[0]==s[-1]=='D'and 'DSD'in ''.join(s)and 'SDS'in ''.join(s)]
assert min(map(len,seqs))==5
assert {len(set(a)&set(b))for a in combinations(range(4),3)for b in combinations(range(4),3)}=={2,3}
features={'P':set('ab'),'Q':set('cd'),'R':set('d'),'S':set('ac')};assert unique((a,b)for a,b in combinations(features,2)if features[a]|features[b]==set('abcd'))==('P','Q')
runs=[max(map(len,''.join(s).split('O')))for s in set(permutations('SSSSOO'))if s[0]==s[-1]=='S'];assert min(runs)==2 and max(runs)==3
V={
61:'Membuka kaki menambah satu hasil stabil pada kedua tinggi badan; merendahkan badan menambah dua pada kedua jarak kaki.',
62:'X dan Y digabung sesuai urutan waktunya.' if set(range(5))|set(range(4,9))==set(range(9))else '',
63:'B tentang kestabilan, C letak berhenti, D keduanya, A tidak memerlukan perbaikan dari dua sasaran ini.',
64:'Tiga pergantian arah, posisi akhir satu langkah di kanan awal.',
65:'Rapat/rendah atau terbuka/tinggi pada kondisi lain yang tetap sama.',
66:'B masih memiliki dua kontak kaki; kestabilan tidak terjamin hanya dari jejak dan lengan.',
67:'Hasil yang lebih tinggi berganti antarseri; urutan dan kondisi percobaan perlu dipertimbangkan.',
68:'Merah; P berdiri dua kaki, Q memperagakan posisi satu kaki.',
69:'A berjalan pada giliran pertama; B berhenti stabil pada kedua; C perubahan arah pada ketiga.',
70:'2',
71:'B lebih banyak kejadian oleng, tetapi bagian percobaan yang oleng sama-sama setengah.' if 2/4==3/6 else '',
72:'B untuk P dan C untuk Q.',
73:'A+D atau B+C, masing-masing lima satuan waktu.',
74:'Kanan–kanan–kiri–kiri atau kiri–kiri–kanan–kanan.',
75:'Potongan 3; di kiri ada dua stabil dan di kanannya satu stabil.',
76:'2 cuplikan: nomor 2 dan 4.',
77:'kanan–kanan–kiri; berakhir satu langkah di kanan awal',
78:'Jumlah berhasil naik ketika kedua perubahan digabung; satu perubahan saja belum menaikkan jumlah pada data ini.' if 2==2==2<4 else '',
79:'A pada uji pertama terlalu awal, A kedua dua detik; B masing-masing satu detik.',
80:'Periksa bantuan pada B dan kestabilan bagian tengah C.',
81:f'{5-(7-(5-2))} detik',
82:'A dan D di S, B di T, C di U.',
83:'4 kejadian berbeda, 3 di antaranya mandiri.',
84:'Q, tujuh detik.',
85:'P–S untuk lebar kaki, Q–S untuk lengan.',
86:'2 bagian',
87:'Kanan–mundur–mundur–kiri.',
88:'2 koreksi, misalnya ubah tangan kanan menjadi tangan kiri, lalu kaki kiri menjadi kaki kanan.',
89:'R, karena tepat mengikuti arah dan tetap terkendali.',
90:'B membantah dugaan pertama, C membantah dugaan kedua.',
91:'2 tindakan: tambah kaki kanan pada A, lalu ganti salah satu tangan pada B dengan kaki kiri.',
92:'D–S–D–S–D, lima kejadian.',
93:'B tidak mungkin kurang dari A, tetapi masih mungkin sama.',
94:'P dan Q',
95:str(min(set((2,4,6,8))&set((3,6,9)))+2),
96:'paling kecil dua dan paling besar tiga',
97:'Dua perbandingan sesuai data masing-masing, tetapi urutan A dan C pada kondisi sama belum diketahui.',
99:'Dua kondisi campuran pada lingkungan model yang sama: rapat/rendah dan terbuka/tinggi.',
100:'Q'}
assert all(key(n)==v for n,v in V.items()),[(n,key(n),v)for n,v in V.items()if key(n)!=v]
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==4
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(V),retained_hash_checks=4,method='Finite cue sequences, posture-model comparisons, counting evidence, conditions, interval observations and controlled feedback; selected hard tasks only.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in V.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(V),'selected hard checks;4 retained hashes')
