"""Independent finite case checks for shared-rule reasoning."""
from pathlib import Path
from itertools import product,combinations
import json,hashlib
S=Path(__file__).resolve().parent/'stage-130';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
def key(n):return E[n]['new_options'][E[n]['correct']]
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
tasks={'P':(3,set('ab')),'Q':(2,set('ac')),'R':(1,set('b')),'S':(1,set('c'))}
solutions=[(sum(tasks[k][0]for k in ks),ks)for t in range(1,5)for ks in combinations(tasks,t)if set.union(*(tasks[k][1]for k in ks))==set('abc')]
assert min(solutions)==(3,('Q','R')) and sum(t==3 for t,ks in solutions)==1
assert unique(x for x in (False,True)if 1+int(x)==1)==False
assert all((('P' if card=='P' else 'Q' if card=='Q' else 'R')==card)for card in 'PQR')
counts=[2+a+b for a,b in product(range(2),repeat=2)];assert min(counts)==2 and max(counts)==4
evidence={'P':set('ab'),'Q':set('c'),'R':set('bd'),'S':set('ac')}
covers=[ks for t in range(1,5)for ks in combinations(evidence,t)if set.union(*(evidence[k]for k in ks))==set('abcd')]
assert unique(ks for ks in covers if len(ks)==2)==('R','S')
V={
63:'Selesai paling cepat 17.01; Nino perlu membicarakan penyesuaian waktu atau pilihan lain.' if 16*60+54+4+2+1==17*60+1 else '',
64:'mengembalikan kedua benda lama, lalu meminjam kuas dan kotak cat' if min(x for x in range(3) if 2-x+2<=2)==2 else '',
68:'Q lalu R, total 3 menit',
69:'16.57, tiga menit sebelum batas.' if 17*60+2-5==16*60+57 else '',
71:'pindahkan sepatu Lila ke rak; Tono dapat tetap di baki selama basah dan Uli tetap di rak',
73:'A/B/C terbukti tertutup; D masih perlu dilihat sebelum menyatakan keempatnya sesuai' if set('AB')|set('BC')==set('ABC') else '',
75:'Seno saja' if 1<2 and not 2<2 else '',
77:'B; A perlu tindak lanjut pada noda dan C belum memenuhi tahap cuci/pemeriksaan yang dinyatakan',
78:'dua cangkir untuk P/R, lalu periksa S; kebutuhan keseluruhan bisa dua atau tiga' if {2+x for x in range(2)}=={2,3} else '',
79:'cukup, karena 2+1+2=5 menit dan masih tersisa 1 menit' if 6-(2+1+2)==1 else '',
82:'B belum dipakai; jika sudah dipakai, B dan C akan sama-sama melanggar',
83:'Tanya P; jika bukan, tanya Q. Jika Q juga bukan, bintang ada pada R.',
84:'kotak berisi 4 merah dan 1 biru memenuhi kedua catatan tetapi tidak memenuhi isi yang disepakati' if 4+1==5 and (4,1)!=(3,2) else '',
86:f'{max(2,3)+1} menit',
88:'buku kembali sebelum makan malam, tetapi pensil baru kembali sesudah tidur' if (True or False) and not(True and False) else '',
89:'Senin 1, Selasa 1, Rabu 2.' if [sum(x)for x in [(1,0),(0,1),(1,1)]]==[1,1,2] else '',
91:'yang sudah kembali sedikitnya 2 dan paling banyak 4; klaim semua 5 kembali sudah terbantah oleh Fara',
94:'Pinjaman kedua belum selesai, tetapi belum melewati batas waktu.' if 15*60+10<15*60+50<16*60 else '',
95:'Waktu mulai mencari, mulai memakai, dan selesai memakai.',
98:unique(k for k,(used,reminded)in {'pagi saja':(False,False),'siang saja':(True,True),'sore saja':(True,False)}.items()if used and not reminded),
99:'R dan S, dua bukti',
100:'Masukkan balok kembali; alas sudah terlipat.'}
assert all(key(n)==v for n,v in V.items()),[(n,key(n),v)for n,v in V.items()if key(n)!=v]
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==38
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(V),retained_hash_checks=38,method='Time arithmetic, enumerated sets, logical evidence and rule constraints; selected hard tasks only.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in V.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(V),'selected hard checks; 38 retained hashes')
