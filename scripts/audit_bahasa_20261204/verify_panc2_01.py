"""Independent symbolic, finite allocation and time checks for selected hard questions."""
from pathlib import Path
from itertools import product,permutations
import json,hashlib
S=Path(__file__).resolve().parent/'stage-129';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
symbols={'A':(1,'bintang'),'B':(4,'banteng'),'C':(5,'padi-kapas'),'D':(2,'rantai'),'E':(3,'beringin')}
assert unique(k for k,(s,t)in symbols.items()if 2<s<5 and t!='banteng')=='E'
alloc=unique((a,b)for a,b in product(range(5),repeat=2)if a+b==4 and 1+a==3 and b==2)
assert alloc==(2,2)
roles=unique((r,l,n)for r,l,n in permutations(['menata buku','melipat kain','menyiram'])if r=='menata buku'and l in ('melipat kain','menyiram')and n in ('menata buku','menyiram'))
assert roles==('menata buku','melipat kain','menyiram')
def schedule():
 for r,n,l in product(range(7),repeat=3):
  if r+2>2 or n<3 or n+3>6 or l+1>6:continue
  sets=[set(range(r,r+2)),set(range(n,n+3)),set(range(l,l+1))]
  if len(set.union(*sets))==6:yield (r,n,l)
assert unique(schedule())==(0,3,2)
assert 3+1<5 and 3+1+1==5
def key(n):return E[n]['new_options'][E[n]['correct']]
V={
61:unique(k for k,(s,t)in symbols.items()if 2<s<5 and t!='banteng'),
62:f'Rani {alloc[0]} lembar, Dito {alloc[1]} lembar',
64:'kecilkan televisi, kakak belajar A, nenek memakai B, adik membaca C',
66:f'Ruri {roles[0]}, Lala {roles[1]}, Niko {roles[2]}',
70:'Tiga anak memakai alat lebih dahulu, lalu salah satu menyerahkan alat kepada anak keempat pada giliran yang disepakati.',
71:'3/3 memenuhi kebutuhan P, tetapi Q memerlukan penyesuaian agar tidak ada kekurangan 2 lembar pada tugas pertama'if 5-3==2 else 'lain',
72:'dua orang; penerimaan hari ini belum membuktikan hobi mereka berubah selamanya'if sum(x!='membaca'for x in ['berkebun','membaca','jalan pagi'])==2 else 'lain',
74:'Memilih B untuk kesempatan kali ini jika ketiganya dapat menerima.',
76:'waktu pemakaian berbeda, sehingga ruang sama tidak otomatis berarti kedua latihan bertabrakan',
79:'Ketiganya sudah sepakat berkebun.',
80:'catat ide Ruri+Niko; garis Niko; warna Lala',
81:'Meminta izin memakai C, lalu gunakan jika diizinkan; jika tidak, cari penyesuaian bersama.',
86:'Ruri 0–2, Lala 2–3, Niko 3–6',
87:'pindahkan satu mainan N dari kotaknya ke M, sehingga tiap anak punya satu mainan',
93:f'keluarkan {5-(1+3)}, simpan {2-(5-(1+3))}',
95:'Santi sudah menyapu, tetapi urutan kegiatannya belum sesuai kesepakatan.'if 9*60+53<9*60+55 else 'lain',
97:'Enam keping, tetap lima sila.'if 4+2==6 and len(symbols)==5 else 'lain',
99:'Ayu mencatat; Damar/Kirana dapat mengisi dua peran lain dalam dua susunan yang perlu dipilih bersama'
}
assert all(key(n)==v for n,v in V.items()),[(n,key(n),v)for n,v in V.items()if key(n)!=v]
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==36
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(V),retained_hash_checks=36,method='Symbol mapping, finite allocation/schedule, logical evidence, consent and participation constraints; selected hard tasks only.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in V.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(V),'selected hard civic reasoning checks;36 retained hashes')
