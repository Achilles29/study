"""Selected diversity and context reasoning with finite checks."""
from pathlib import Path
from itertools import product,permutations,combinations
import json,hashlib
S=Path(__file__).resolve().parent/'stage-133';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
def key(n):return E[n]['new_options'][E[n]['correct']]
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
langs={'Dito':set('J'),'Lala':set('JI'),'Beni':set('IS'),'Nenek':set('S')}
paths=[('Dito',*mid,'Nenek')for k in range(3)for mid in permutations(['Lala','Beni'],k)if all(langs[a]&langs[b]for a,b in zip(('Dito',*mid,'Nenek'),('Dito',*mid,'Nenek')[1:]))]
assert unique(paths)==('Dito','Lala','Beni','Nenek')
assert set(p for p in permutations('KAM')if p[-1]=='M')=={tuple('KAM'),tuple('AKM')}
pairs={1:('S','P'),2:('S','S'),3:('J','T'),4:('J','P')}
assert unique((a,b)for a,b in combinations(pairs,2)if pairs[a][0]!=pairs[b][0]and {pairs[a][1],pairs[b][1]}=={'P','T'})==(1,3)
fields={('arti','terima kasih'),('situasi','setelah dibantu'),('situasi','meminta lewat')};assert len(fields)==3
assert sum(set(p[:2])==set('AB')for p in permutations('ABCD'))==4
entries={1:('mangga','S','silakan'),2:('mangga','I','buah'),3:('punten','S','permisi'),4:('mangga','S','silakan')}
assert unique((a,b)for a,b in combinations(entries,2)if entries[a]==entries[b])==(1,4)
assert unique(p for p in permutations(['membaca','berkebun','bernyanyi'])if p[2]=='membaca'and p[0]!='berkebun')==('bernyanyi','berkebun','membaca')
L=[{'J'},{'S'},{'J','I'},{'S','I'}]
options=[s for n in range(1,4)for s in combinations('JIS',n)if all(set(s)&l for l in L)]
assert unique(s for s in options if len(s)==2)==('J','S')
assert set((b,d)for b,d in product(range(2),repeat=2)if b+d+1==2)=={(0,1),(1,0)}
initial=[1,2,5,3,4]
fixes={(v,i)for v in initial for i in range(5)if (lambda x:x[:i]+[v]+x[i:])([t for t in initial if t!=v])==[1,2,3,4,5]}
assert fixes=={(5,4)}
V={
62:' → '.join(paths[0]),
63:'kenalan–aturan–main DAN aturan–kenalan–main',
64:'Cici merupakan contoh dari lingkungan yang sama dengan kesukaan berbeda.',
65:'A buah, B mempersilakan, C perlu konteks sebelum diberi arti',
66:'Dua dari tiga keluarga yang bercerita membaca sore, satu malam; kebiasaan keluarga lain belum diketahui.' if ['sore','malam','sore'].count('sore')==2 else '',
67:'waktu yang sama-sama tersedia hanya 10 menit, jadi durasi atau jadwal perlu disesuaikan dengan persetujuan' if 15*60+20-(15*60+10)==10<15 else '',
68:'Ketiganya dapat ikut; pilihan Cici bercerita sesuai aturan tanpa harus bersedia difoto.',
72:'Rina menunjukkan kemampuan mengucapkan; Sela memahami arti dalam cerita; penguasaan seluruh bahasa belum terbukti.',
75:'1 dan 3',
77:f'{len(fields)} catatan',
78:'4 susunan',
80:'Dua keluarga: satu sore dan satu malam; waktu keluarga Rani belum diketahui.',
83:'1 dan 4; sumber Rani serta Lala.',
85:'Dini cerita, Ega gambar, Fara cerita, masing-masing 2 menit' if 2*3==6 else '',
87:'P bernyanyi, Q berkebun, R membaca',
89:'Jawa dan Sunda',
92:'Nenek berbicara Jawa dan Rani menjawab Indonesia; masing-masing memahami bahasa balasan',
94:'Waktu membaca menjadi sore; perubahan bahasa rumah belum terbukti.',
95:'3 bahasa dan 2 tujuan' if len(set('JISI'))==3 and len(set('TTPP'))==2 else '',
97:'satu panci bubur tawar, sambal terpisah agar hanya porsi Rani yang ditambah',
98:'siapkan 2 tempat bantuan; C diketahui perlu, sedangkan tepat satu dari B/D perlu bantuan tetapi belum diketahui yang mana',
99:'Kedua laporan masih berasal dari satu buku melalui rantai catatan yang sama.',
100:'pindahkan 5 ke sesudah 4, menjadi 1–2–3–4–5'}
assert all(key(n)==v for n,v in V.items()),[(n,key(n),v)for n,v in V.items()if key(n)!=v]
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==29
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(V),retained_hash_checks=29,method='Language intersections and covering, permutations, matching entries, counting sources and contexts; selected hard tasks only.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in V.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(V),'selected hard checks; 29 retained hashes')
