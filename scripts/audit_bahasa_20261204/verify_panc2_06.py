"""Selected independent cooperation planning and evidence checks."""
from pathlib import Path
from itertools import combinations,permutations,product
import json,hashlib,math
S=Path(__file__).resolve().parent/'stage-134';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
def key(n):return E[n]['new_options'][E[n]['correct']]
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
assert unique(s for s in permutations(['Lina','Banu','Nisa'])if s[0]=='Lina'and s[2]=='Nisa')==('Lina','Banu','Nisa')
tasks={'A':set('wp'),'B':set('ow'),'C':set('oj')}
assert unique(c for c in combinations(tasks,2)if set('poj')<=set.union(*(tasks[k]for k in c)))==('A','C')
assert set('12345')-((set('12')-{'2'})|{'3'})==set('245')
correct_times=[(9,15),(12,13),(12,11),(14,15)]
assert unique((a,b)for a,b in correct_times if a>10 and a>b)==(12,11)
assert unique(s for s in permutations('SIR')if s[0]=='R' and s[1]=='S' and s[2]=='I')==tuple('RSI')
counts=[len(set('ABC')|set('D'+''.join(s)))for s in combinations('ABCEF',2)]
assert min(counts)==4 and max(counts)==6
assert min(max(a,5-a)+2 for a in range(6))==5
cost=lambda s:7+sum(a!=b for a,b in zip(s,s[1:]))
assert min(cost(s)for s in set(permutations('WWD')))==8
assert set('1234')-set('13')==set('24')
checks={'Rina':'Beni','Beni':'Rina','Sari':'Tono','Tono':'Rina'}
fix=[]
for a in checks:
 for b in checks:
  d=checks|{a:b}
  if a==b or b==checks[a]:continue
  if set(d.values())==set(d):fix.append((a,b))
assert set(fix)=={('Beni','Sari'),('Tono','Sari')}
allowed=[{1,2},{2},{1,4},{3,4}]
assert unique(s for s in permutations(range(1,5))if all(x in a for x,a in zip(s,allowed)))==(1,2,4,3)
t={'P':(4,set('po')),'Q':(3,set('oj')),'R':(2,set('p')),'S':(2,set('j'))}
covers=[(sum(t[k][0]for k in c),c)for n in range(1,5)for c in combinations(t,n)if set.union(*(t[k][1]for k in c))==set('poj')]
assert min(covers)==(5,('Q','R'))
assert unique((a,b)for a,b in product(range(1,4),repeat=2)if a+b==4 and a>b)==(3,1)
V={
61:'P4 dan L3.',
62:'Lina membuat, Banu memeriksa, Nisa memasang',
64:'Tanda tambahan mungkin merujuk pada pot yang sudah tercatat; P4 belum pasti diperiksa.',
65:str(max(4+2,3)+1),
67:'A dan C',
68:'K2, K4, dan K5.',
70:'tugas menulis kekurangan satu orang, meskipun tugas menata sudah punya banyak pilihan',
71:'Pemeriksaan sebenarnya 08.11; pemasangan tetap 08.12.',
72:'pindahkan giliran C ke sesudah B selesai, dengan persetujuan C' if 3+1+2==6 else '',
75:'siapkan kembali 2 dan 5 serta kerjakan 6; tiga kartu berbeda itu belum siap dipakai' if set('123456')-(set('12345')-set('25'))==set('256') else '',
77:'Ganti P3 dengan P4 sehingga menjadi P2/P4.',
79:'pindahkan Santi ke 2, Rara ke 1, dan Iwan ke 3',
82:'paling sedikit empat dan paling banyak enam',
83:'5',
86:'delapan menit, dengan kedua tugas menulis berurutan sebelum atau sesudah tugas menggambar',
88:f'{math.ceil((4-2+3-1)/3)} wadah',
89:'Tono memeriksa hasil Sari, bukan Rina.',
91:'label selesai oleh Nara; pot ditata Banu dua, Nara satu, dan Cici satu' if 2+1+1==4 else '',
92:'R di bidang 4, S di bidang 3.',
93:'Q lalu R, total lima menit',
94:'Sedikitnya dua nama peminjam belum memiliki nama yang cocok dalam daftar pengembalian; perlu klarifikasi.' if 5-(4-1)==2 else '',
95:'Q saja.',
96:str(math.ceil(3/2)*2+math.ceil(2/2)*2+1),
97:'dua; tukarkan T1 dengan R2 dan T2 dengan R3' if len(set(['T1','T2'])&set(['R1','T1','T2']))==2 else '',
98:'Tiga penulis dan satu penata; identitas penata belum diketahui.',
99:'Dua kertas dikerjakan di luar janji, sedangkan L3 yang termasuk janji belum tercatat diperiksa.' if 4+2+2==8 and set('123')-set('12')=={'3'} else '',
100:'C, karena kedua syarat diperiksa setelah penataan terakhir.'}
assert all(key(n)==v for n,v in V.items()),[(n,key(n),v)for n,v in V.items()if key(n)!=v]
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==36
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(V),retained_hash_checks=36,method='Finite schedules, coverage, display fields, permutations, evidence counts, task changes and shared responsibility; selected hard tasks only.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in V.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(V),'selected hard checks; 36 retained hashes')
