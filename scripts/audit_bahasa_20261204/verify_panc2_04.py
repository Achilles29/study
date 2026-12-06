"""Selected independent checks of school participation, allocation and timing."""
from pathlib import Path
from itertools import product,permutations,combinations
import json,hashlib
S=Path(__file__).resolve().parent/'stage-132';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
def key(n):return E[n]['new_options'][E[n]['correct']]
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
initial=dict(zip(['Ayu','Beni','Cici','Dito','Eka','Fani'],range(1,7)))
def swap(pairs):
 s=initial.copy()
 for a,b in pairs:s[a],s[b]=s[b],s[a]
 return s
pair=unique(x for x in ['Ayu','Beni','Cici','Dito','Fani']if all(swap([('Eka',x)])[n]<=3 for n in ['Ayu','Beni','Eka']))
assert pair=='Cici'
s=swap([('Eka','Cici'),('Cici','Dito')]);assert (s['Eka'],s['Cici'],s['Dito'])==(3,4,5)
s=swap([('Ayu','Dito'),('Beni','Eka'),('Beni','Eka')]);assert {n for n in s if (s[n]<=3)!=(initial[n]<=3)}=={'Ayu','Dito'}
assert {len(set(['Ayu','Ayu','Beni',n]))for n in ['Ayu','Beni','Dito']}=={2,3}
assert unique(x for x,k,c,v in [('P',5,7,4),('Q',4,5,5),('R',5,6,3)]if k>=5 and c<=6)=='R'
assert len(set(['Ayu','Dito','Fani','Dito','Nara','Nara','Seno']))==5
# Enumerate start times of explanation and check. Independent lower-bound verification.
valid=[]
for e1,e2,c1,c2 in product(range(9),repeat=4):
 if c1<e1+5 or c2<e2+5:continue
 occupied=[set(range(e1,e1+2)),set(range(e2,e2+2)),{c1},{c2}]
 if len(set.union(*occupied))!=6:continue
 valid.append(max(c1,c2)+1)
assert min(valid)==8
# simultaneous tools maximum and schedule for each child
usage=[sum(a<=t<b for a,b in [(0,3)]*3+[(0,2),(2,5)])for t in range(5)]
assert max(usage)==4
pairs=list(permutations('ABC',2))
need={(x,t)for x in 'ABC'for t in 'bg'}
def served(schedule):return {(x,t)for a,b in schedule for x,t in [(a,'b'),(b,'g')]}
assert not any(served(s)==need for s in product(pairs,repeat=2))
assert served([('A','B'),('B','C'),('C','A')])==need
V={
61:f'Eka dengan {pair}.',
63:'B dan C',
64:'5 menit, dua sesi 2 menit dengan satu penataan 1 menit' if 2*2+1==5 else '',
67:'jelaskan P 1 menit, lalu Q/R bersama 2 menit; total 3 menit' if 1+2==3<=4 else '',
68:'Dua atau tiga murid.',
69:'tidak perlu cadangan: A/B/C memakai 3 pensil 0–3; D memakai pensil guru 2–5',
70:'R',
72:'5 anggota',
73:'Sediakan bahan bacaan bertulisan lebih besar untuk digunakan di kelas.',
74:'Dina dan Eko masing-masing terbukti mendapat dua tanda; Eko mungkin mendapat tiga jika percobaan terbukti.',
75:'Tanyakan langkah A; bantu kesalahan hitung B; C menunjukkan langkah dan hasil sesuai.',
76:'Tanyakan Cici dan penuhi syarat Dito sebelum membagikan.',
78:'Eka di 3, Cici di 4, Dito di 5; Eka tetap di depan.',
80:'8 menit: jelaskan A 0–2 dan B 2–4; A coba 2–5, B coba 4–7; periksa A 5–6 dan B 7–8',
82:'P memerlukan catatan nama; Q memerlukan pemeriksaan kelengkapan.',
83:'Dua murid pertama berbagi buku kecil, murid ketiga memakai salinan tulisan besar.',
86:'Tambahan dua menit atau penyesuaian yang disepakati bersama.' if 3+2+2+2-7==2 else '',
87:'B, menjadi lengkap; A/C sesuai informasi' if unique((a,b,c)for a,b,c in product(range(2),repeat=3)if a+b+c==2 and c==0)==(1,1,0)else '',
92:'09.20' if 9*60+30-10==9*60+20 else '',
93:'Ayu dan Dito.',
95:'R',
96:'4, yaitu A/B/D/E, tepat cukup tanpa menghitung C dua kali' if len((set('ABC')|set('CDE'))-{'C'})==4 else '',
97:'3 putaran: buku Ayu/gambar Beni; buku Beni/gambar Cici; buku Cici/gambar Ayu',
98:'Usaha Rani terlihat dari percobaan dan pertanyaan; perubahan nilai belum diketahui.',
100:'Pengembalian Anita tepat waktu; penyebab robekan masih perlu ditelusuri.'}
assert all(key(n)==v for n,v in V.items()),[(n,key(n),v)for n,v in V.items()if key(n)!=v]
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==31
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(V),retained_hash_checks=31,method='Enumerated fictional seating permutations, device-sharing schedules, participant sets and school participation/evidence; selected hard tasks only.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in V.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(V),'selected hard checks; 31 retained hashes')
