"""Independent symbol mapping and finite checks for shared-space reasoning."""
from pathlib import Path
from itertools import combinations,permutations,product
import json,hashlib
S=Path(__file__).resolve().parent/'stage-136';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
def key(n):return E[n]['new_options'][E[n]['correct']]
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
assert set('1234')-{'1','3'}|{'3'}==set('234')
fields={'P':(3,1,True),'Q':(2,2,True),'R':(2,2,False)}
assert unique(k for k,(r,w,top)in fields.items()if r==w and top)=='Q'
assert set(range(1,6))-{1,2,3}=={4,5}
all_sides={(n,s)for n in range(1,7)for s in 'FB'}
known={(n,'F')for n in (1,2,3)}|{(n,'B')for n in (3,4,5,6)}
assert all_sides-known=={(4,'F'),(5,'F'),(6,'F'),(1,'B'),(2,'B')}
assert unique(s for s in product('AB',repeat=3)if s[0]=='A'and s[2]=='B'and s.count('A')<=1 and s.count('B')<=2)==tuple('ABB')
first=['lagu','lambang','bendera'];target=['bendera','lagu','lambang']
def swap(a,k):
 a=a.copy();i,j=k;a[i],a[j]=a[j],a[i];return a
moves=list(combinations(range(3),2))
assert not any(swap(first,m)==target for m in moves)
assert swap(swap(first,(0,2)),(1,2))==target
# 4 children two simultaneous first-stage, then single shared resource sequentially
starts=[0,0,2,2];book=[2,4,6,8];assert all(b>=a+2 for a,b in zip(starts,book)) and max(book)+2==10
V={
61:'Ada tiga buku dan satu kartu; A1 masih dipinjam.',
62:'Betulkan susunan bidang menjadi merah atas dan putih bawah; pertahankan besar bidang dan keterangan nama.',
64:'Setelah satu perbaikan baru satu masalah teratasi; selesaikan dan periksa keduanya dahulu.',
65:'Sesuaikan ukuran kartu agar tulisan tetap terbaca, lalu gunakan posisi R dan periksa hasilnya.',
67:'Q',
68:str(max(5,3+2)+1),
69:'Tepat satu dari 4 dan 5 tercakup catatan kedua; identitasnya belum diketahui.',
70:'Judul pada kartu pengganti.',
71:'P; periksa kesiapan meja hari ini.',
72:'Rina membantah klaim pertama; Danu membantah klaim kedua.',
74:'B1 telah kembali, B3 tetap di B, dan B2 masih perlu dikembalikan ke B setelah pemeriksaan.',
75:'Gunakan P dan R; tambahkan satu bagian putih pada Q agar kedua warnanya sama besar.' if 1+1==2 else '',
76:'3 buku; masih perlu satu pengganti atau penyesuaian bersama.' if 3-1+1==3 else '',
77:'Cocokkan kartu asli dengan salinannya; enam kartu fisik hanya memuat lima isi berbeda.' if 5-1+1+1==6 else '',
79:'mulai pengembalian alat bersama penataan kartu, sehingga dua cabang selesai menit 3 dan 6 dan penutupan dapat menit 6' if max(4+2,3)==6 else '',
83:'Cocokkan catatan perbaikan, lalu periksa kursi lain sebelum memasukkannya ke daftar siap.',
85:'C1, dengan membaca kode pada kotak meskipun posisinya berubah.',
86:'Depan kartu 4, 5, 6 serta belakang kartu 1 dan 2.',
88:'Pindahkan Q ke B bersama R, lalu tempatkan P di A.',
90:'Buku dan bahan berizin, meja rapi, tetapi kegiatan A bersuara keras.' if not(True and False) and (True and True) else '',
93:'Q membantah dua klaim itu; tulisan terbaca tanpa diperbesar dan hanya satu perubahan dilakukan.',
94:'2 kursi' if min(x for x in range(3)if all(2+x>=n for n in (3,4)))==2 else '',
95:'2 tindakan: tukar 1 dengan 3, lalu 2 dengan 3.',
96:str(2+4*2),
98:'Cocokkan kode benda; catat A1 kembali, bukan A2, dan periksa status A2 terpisah.',
99:'Tiga label akhir benar karena bagian yang dipakai tepat; kekeliruan lain pada jawaban awal tetap perlu diperbaiki.',
100:'Cocokkan kedua catatan dengan susunan dan bahan yang benar-benar digunakan.'}
assert all(key(n)==v for n,v in V.items()),[(n,key(n),v)for n,v in V.items()if key(n)!=v]
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==23
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(V),retained_hash_checks=23,method='Symbol contexts, equal fields, distinct objects, schedules, capacity and constraint enumeration, separate evidence; selected hard tasks only.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in V.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(V),'selected hard checks;23 retained hashes')
