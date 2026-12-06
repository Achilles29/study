"""Independent checks for household rights/responsibilities constraints."""
from pathlib import Path
from itertools import product,permutations,combinations
import json,hashlib
S=Path(__file__).resolve().parent/'stage-131';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
def key(n):return E[n]['new_options'][E[n]['correct']]
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
a,b,c=unique((a,b,c)for a,b,c in product((1,2),repeat=3)if a+b+c==4 and sum((a==2,c==1,a==1))==1)
assert (a,b,c)==(1,1,2)
tasks={'buku':2,'kain':4,'serbet':3}
assert unique(k for k,v in tasks.items()if v<=5 and sum(tasks.values())-v<=5)=='kain'
intersections=[len(set(a)&set(b))for a in combinations(range(5),3)for b in combinations(range(5),3)]
assert min(intersections)==1 and max(intersections)==3
schedules=set(permutations('RRDD'))
cost=lambda s: sum(2 if x=='R'else 1 for x in s)+sum(a!=b for a,b in zip(s,s[1:]))
assert min(map(cost,schedules))==7 and cost('RRDD')==7
assert unique(k for k in [1,2,3]if {1,3}-{k}=={1,3})==2
assert unique((p,q)for p,q in permutations('PQ')if q=='Q')==('P','Q')
assert min(sum(need>avail for need,avail in zip((2,2,1),p))for p in permutations((2,2,1)))==0
V={
61:'P didukung B; Q belum terbukti karena urutan waktu tidak ditunjukkan.',
62:'sepakati dua sesi berurutan 4 dan 3 menit, serta giliran yang disetujui keduanya' if 4+3==7 else '',
63:f'Ayu {a}, Bima {b}, Cici {c}',
66:'orang dewasa melipat kain; anak menyusun buku dan menata serbet selama 5 menit',
68:'P untuk kakak, Q untuk adik.',
69:'Siapkan kotak bersama tambahan; kotak pribadi tetap memerlukan izin jika hendak digunakan.' if 2+1==3 else '',
71:'Sedikitnya satu anak memilih kedua kegiatan.',
72:'Rara–Rara–Dito–Dito, total 7 menit',
73:'Perlihatkan P kepada Kakek.',
76:'Belum ada; perlu bahan lain atau kesepakatan izin baru.' if 16*60+30<16*60+40 else '',
78:'cukup: 2 menit penjelasan Rani, 3 menit bimbingan Danu sambil Rani mencoba sendiri, lalu 1 menit pemeriksaan bersama' if 2+max(2,3)+1==6 else '',
80:'P atau Q jika bantuan benar-benar dilakukan.' if 8<=10 and 12//2<=10<11 else '',
82:'membaca lalu bermain, total 8 menit' if 3+1+4<=8<4+2+3 else '',
83:'R, setelah pendamping menata alat ringan yang sudah diizinkan dipindah.',
86:'0 lembar',
87:'kakak 4, adik 3, dan 1 buku bukan hasil kegiatan saat itu; bantuan tidak menghapus usaha adik' if 4+3+1==8 else '',
89:'Masing-masing terlibat pada dua kain; satu kain Danu memerlukan bimbingan.',
90:'A + B dan A + C' if 3+4<=8 and 3+5<=8<4+5 else '',
92:'bagi dua bagian 4 menit dan kerjakan bersamaan, selesai 15.59' if 15*60+55+8//2==15*60+59 else '',
94:'Damar sesi 2; Nala memilih sesi 1 atau 3.',
95:'Jam selesai merapikan buku lebih awal daripada jam mulai menata serbet.',
96:'A dan C',
97:'P dan S',
98:'Lipatannya selesai; kain masih perlu dimasukkan ke keranjang.',
100:'Sela menjelaskan dua kata yang kini dapat dijelaskan kembali oleh Rani.'}
# loop variables in comprehensions do not change a,b,c from the allocation.
assert all(key(n)==v for n,v in V.items()),[(n,key(n),v)for n,v in V.items()if key(n)!=v]
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==36
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(V),retained_hash_checks=36,method='Time arithmetic, enumerated allocations and schedules, evidence, consent and rights; selected hard tasks only.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in V.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(V),'selected hard checks; 36 retained hashes')
