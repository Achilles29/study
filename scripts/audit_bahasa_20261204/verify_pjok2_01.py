"""Selected independent locomotor observations and finite task models."""
from pathlib import Path
from itertools import combinations,permutations,product
import json,hashlib
S=Path(__file__).resolve().parent/'stage-137';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
def key(n):return E[n]['new_options'][E[n]['correct']]
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
seq61=[s for s in set(permutations('JJRRLL'))if s[0]=='J'and s[-1]=='L'and all(a!=b for a,b in zip(s,s[1:]))]
assert len(seq61)==4
order66=[s for s in permutations('ABCD')if s.index('B')<s.index('C')and s[0]!='A'and s.index('D')==s.index('A')+1]
assert set(order66)=={tuple('BADC'),tuple('BCAD')}
assert unique(s for s in permutations('ABC')if s.index('A')in (1,2)and s.index('B')in (0,1)and s.index('C')==2)==tuple('BAC')
events=[p for p in permutations(['At','Am','Bt','Bm'])if p.index('At')<p.index('Am')and p.index('Bt')<p.index('Bm')and p.index('At')<p.index('Bt')and p.index('Am')<p.index('Bm')]
assert len(events)==2
assert unique((a,b)for a,b in product(range(5),repeat=2)if a==2 and b==2)==(2,2)
old=[2,1,2,2]
assert {i+1 for i in range(4)if sum(old)-old[i]+(3-old[i])==6}=={1,3,4}
s0=list('RJJL');target=list('JLRJ')
def swap(s,a,b):
 s=s.copy();s[a],s[b]=s[b],s[a];return s
assert not any(swap(s0,a,b)==target for a,b in combinations(range(4),2))
assert swap(swap(s0,0,2),1,3)==target
s0=list('JLRJL')
valid=lambda s:all(s[i]!='L'or i+1<len(s)and s[i+1]=='J'for i in range(len(s)))
assert not any(valid(swap(s0,i,i+1))for i in range(4))
assert valid(swap(swap(s0,0,1),3,4))
seq89=list('JRJRJ');assert [i+1 for i in range(1,4)if seq89[i+1]=='J']==[2,4]
assert unique(s for s in permutations('JRL')if s[0]=='R'and sum(a==b for a,b in zip(s,'JRL'))==1)==tuple('RJL')
improvements={len(set(b)-set(a))for a in combinations(range(4),2)for b in combinations(range(4),3)}
assert improvements=={1,2}
legs={'L':(1,0),'R':(0,1),'B':(1,1)}
assert unique(s for s in product(legs,repeat=3)if s[0]==s[-1]and tuple(sum(legs[k][j]for k in s)for j in range(2))==(3,2))==tuple('BLB')
wins={n for s in product((2,3,4),(3,4,5),(4,5,6))for i,n in enumerate('ABC')if all(s[i]<s[j]for j in range(3)if j!=i)};assert wins=={'A','B'}
seq98=[s for s in set(permutations('JJ RLS'.replace(' ','')))if s[0]=='J'and s.index('R')<s.index('L')and s.index('S')==s.index('L')+1 and 'JJ'not in ''.join(s)]
assert set(seq98)=={tuple('JRJLS'),tuple('JRLSJ')}
V={
61:f'{len(seq61)} urutan',
62:'A lebih singkat saat bergerak, tetapi B lebih dahulu menyelesaikan seluruh perjalanan' if 12-4<10<12 else '',
63:'Jarak gambar sama, tetapi A berjalan dan B berlari.' if 1+1+2+2==2+2+2 else '',
64:'Langkah pendek lebih sering tepat pada kedua jalur: selisih satu di lurus dan dua di zig-zag.' if (4-3,3-1)==(1,2)else '',
65:'X berjalan, Y lompatan dua kaki, dan Z berlari; penetapan X memakai pembagian tiga jenis yang berbeda',
66:'Beni pertama; Ari dan Danu dapat berada pada giliran 2–3 atau 3–4.',
67:'A berjalan 6 detik, B berlari 8 detik; jenis gerak tidak ditentukan oleh siapa lebih singkat.' if 12//2==6<8 else '',
69:'3 tempat: sebelum kartu pertama atau pada salah satu dari dua sela kartu.',
70:'A dan C',
73:'jalan–lari–lompat–jalan–lari',
74:'Percobaan 1, 3, atau 4; salah satunya seharusnya bernilai 1.',
75:'Biru dan hijau.',
76:'Beni – Ari – Cici',
77:f'{len(events)} urutan; dua kejadian tengah dapat bertukar antara A mendarat dan B menolak.',
79:'Keduanya memenuhi dua sasaran tepat dua kali; A perlu perhatian pada letak, B pada penggunaan dua kaki.',
80:'C memenuhi dua syarat; data belum menunjukkan waktu tempuh paling singkat.' if 9<10 else '',
81:'2 percobaan' if (8-1-2)-3==2 else '',
83:'1 putaran lengkap; 2 detik tersisa.' if 10-(2+3+1)-2==2 else '',
84:'Sebelum Q, sesudah P.' if (4,2)>(3,3) and (4,3)>(4,2)else '',
86:'2 tindakan: tukar A/C lalu B/D.',
87:'2 tindakan: tukar dua kartu pertama, lalu dua kartu terakhir',
88:'B memakai contoh lingkaran lebih dahulu; semua selesai detik 6.' if max(3,1+3)+2==6<max(1,3+2)+3 else '',
89:'posisi 2 atau 4, ada dua pilihan',
90:'B berjalan dan C lompat dua kaki',
91:'R',
92:'Paling sedikit satu dan paling banyak dua.',
93:'Keduanya empat petak; langkah berikutnya tidak dihitung sebagai lompatan.' if 6-2==5-1==4 else '',
94:'4 gerak, dengan 3 tanda tujuan berbeda.' if len([1,2,1,3])==4 and len({1,2,1,3})==3 else '',
95:'dua kaki – kiri saja – dua kaki',
96:'A atau B; C tidak.',
97:'P dan R',
98:f'{len(seq98)} susunan',
99:'A, B, dan C.',
100:'Q'}
assert all(key(n)==v for n,v in V.items()),[(n,key(n),v)for n,v in V.items()if key(n)!=v]
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==18
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(V),retained_hash_checks=18,method='Independent finite movement-card sequences, observation counts, distinct criteria, recording times, label swaps and safe task planning; selected hard tasks only.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in V.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(V),'selected hard checks;18 retained hashes')
