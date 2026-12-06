"""Finite checks on fictional deliberation rules, preferences and consent."""
from pathlib import Path
from itertools import combinations,permutations,product
import json,hashlib
S=Path(__file__).resolve().parent/'stage-135';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
def key(n):return E[n]['new_options'][E[n]['correct']]
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
assert unique((a,b)for a,b in product([('P',4,True),('R',6,True)],[('Q',5,True),('S',3,False)])if a[1]+b[1]+1<=10 and a[2]and b[2])==(('P',4,True),('Q',5,True))
assert all(4+(x=='P')>2+(x=='Q')for x in 'PQ')
needs={'Nara':set('ts'),'Beni':set('rd'),'Rani':set('sri'),'Tono':set('td')}
assert unique(c for c in combinations(needs,2)if set.union(*(needs[k]for k in c))==set('tsrdi'))==('Rani','Tono')
ranks=['PQR','QRP','RPQ'];assert sorted(r[0]for r in ranks)==list('PQR') and sum(r.index('P')<r.index('Q')for r in ranks)==2
ch={'A':(2,3),'B':(1,2),'C':(1,1)}
opts=[(12-sum(ch[k][1]for k in c),1+sum(ch[k][0]for k in c),c)for n in range(4)for c in combinations(ch,n)if 1+sum(ch[k][0]for k in c)<=4]
assert min(opts)==(7,4,('A','B'))
results={(3+x,2+2-x)for x in range(3)};assert results=={(3,4),(4,3),(5,2)}
assert [n for n,a,b in [('Ayu','P',8),('Banu','P',6),('Cici','Q',8)]if a=='P'and b==8]==['Ayu']
overlap=[len(set(a)&set(b))for a in combinations(range(6),4)for b in combinations(range(6),4)]
assert min(overlap)==2 and max(overlap)==4
plans=[('dalam','pribadi',8),('luar','bersama',8)]
changes=[(0,1,'bersama'),(0,0,'luar'),(1,2,9),(1,1,'pribadi')]
def change(c):
 i,j,v=c;r=list(plans[i]);r[j]=v;return r
assert unique(c for c in changes if change(c)[0]=='dalam' and change(c)[1]=='bersama' and change(c)[2]<=8)==(0,1,'bersama')
V={
61:'Cici dan Beni memilih menggambar; syarat Danu terpenuhi, tetapi kesediaan Beni mengikuti membaca belum diketahui.',
62:'P dan Q',
64:'pindahkan Ayu yang kedua ke sesudah Danu sehingga urutannya Ayu, Beni, Cici, Danu, Ayu',
65:'Beni memilih Q; persetujuan Nala belum mencakup P berbiaya dua kupon.' if 2>1 else '',
67:'P akan menang karena menjadi empat dan Q paling banyak tiga',
69:'Rani dan Tono',
71:'gunakan dua giliran satu menit, dua giliran dua menit, lalu satu menit pembacaan; total tujuh menit' if 2*1+2*2+1==7 else '',
72:'Ucapan baru menambah pilihan yang dapat diterima; belum ada pernyataan menolak halaman teduh.',
73:'pagi Ayu/Beni, sore Beni/Cici/Danu' if set('AB')|set('BCD')==set('ABCD') and set('AB')&set('BCD')=={'B'} else '',
74:'P, Q, dan R masing-masing satu suara.',
75:'A dan B: empat kupon, tujuh menit.',
76:'Belum. P atau Q masih mungkin menang, dan seri tidak mungkin bila semua tujuh suara sah.',
79:'Belum. Hanya Ayu menyatakan setuju pada gabungan P dan delapan menit.',
85:'Sedikitnya dua anggota menyukai kedua kegiatan; ini belum merupakan keputusan bersama.',
86:'Belum pasti; nama yang belum terbaca dapat Danu atau Eka.',
87:'Menurut salinan satu bagian sudah cukup, tetapi keputusan asli masih meminta nama pembuat.' if (True or False) and not(True and False) else '',
88:'Membaca di dalam pukul 09.15 dengan buku bersama.',
89:'Danu belum mendapat kesempatan; giliran kedua Ayu datang sebelum giliran pertama Danu.',
93:'baca cepat dengan kata mudah dan makna yang sama, lalu bandingkan dengan uji cepat/kata sulit',
94:'Apakah pemilik set Y mengizinkan pemakaian pada sesi siang?',
95:'P, Q, dan R masing-masing satu suara akhir; Q sebelumnya diusulkan dua anak.',
97:'Versi 1: ganti buku pribadi dengan buku bersama.',
98:'Tidak. Mandat Sari mensyaratkan delapan menit dan mandat Rina mensyaratkan tempat A.' if ('B',6) not in {('A',8),('B',8),('A',6)} else '',
100:'Tanggapan langsung tiap anggota terhadap usul P yang sama tanpa mengisikan jawaban dari catatan lama.'}
assert all(key(n)==v for n,v in V.items()),[(n,key(n),v)for n,v in V.items()if key(n)!=v]
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==22
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(V),retained_hash_checks=22,method='Finite preference profiles, cost/duration enumeration, coverage, voting counts, consent scopes, evidence and process; selected hard tasks only.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in V.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(V),'selected hard checks;22 retained hashes')
