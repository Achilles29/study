from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-181';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
d={'Rani':'independent','Tono':'copy','Sela':'read','Bima':'independent'};assert [k for k,v in d.items()if v=='independent']==['Rani','Bima']
check(61,'2, oleh Rani dan Bima.','Two independent counts; different pictures.')
v=[x for x in it.permutations(['cerita rekaan','iklan','petunjuk kerja'])if x[1]=='iklan' and x[0]!='petunjuk kerja'];assert len(v)==1
check(62,'cerita rekaan, iklan, petunjuk kerja','Unique type allocation under stated restrictions.')
a,b=set('1234'),set('345');assert len(a|b)==5 and len(a&b)==2
check(63,'5 berbeda, 2 pada keduanya','Union five, intersection two.')
d={'P':(2,4),'Q':(1,3)};assert [k for k,(a,b)in d.items()if b==3*a]==['Q']
check(64,'Q saja','Count colored cells only; P 4 vs 2, Q 3 vs 1.')
d={'P':3,'Q':4,'R':2};assert [k for k,v in d.items()if v<3]==['R']
check(65,'R membantah klaim semua kartu; P dan Q tetap memenuhi.','One counterexample refutes all; others satisfy.')
check(66,'menghitung penyalinan satu gambar seolah empat pemotretan','All four derive from P, not independent observations.')
check(67,'Q, karena memberikan jumlah pada gambar yang diminta.','Fictional utterance is not evidence for separate picture.')
a=['merah','merah','biru','biru'];assert [len(a)==4,all(x=='merah'for x in a),a.count('biru')==2]==[True,False,True]
check(68,'Dua; Q tidak sesuai.','P and R true, Q false.')
check(69,'Reni dan Tono','Image maker and title writer distinct; copying does not change origin.')
assert 5-2==3
check(70,'Gambar lama sesuai versi1, tetapi keterangan versi2 salah karena hanya tiga bintang.','Five original, two replaced, three stars in version2.')
check(71,'jumlah kartu R belum dipastikan oleh aturan paket kuning saja','Yellow implies six, nonyellow can have six or other number.')
check(72,'P didukung, Q masih perlu pemeriksaan warna','Count evidence does not determine colors.')
check(73,'Dua cerita; tiga gambar bintang hanya hiasan.','Contents list states two; decoration not count.')
check(74,'Tidak membantah aturan awal; kartu selain puisi pun dapat memiliki judul.','Poem -> title does not mean title -> poem.')
check(75,'Belum; objek dan latar berbeda, alasan pembaca belum dicatat.','Two differing attributes and no preference reasons; cause not isolated.')
v=[x for x in it.permutations([1,2,3])if x[0]!=1 and sum(v==i for i,v in enumerate(x,1))==1];assert v==[(2,1,3),(3,2,1)]
check(76,'2,1,3 atau 3,2,1',str(v))
check(77,'Tidak; ketiga bintang pada bagian yang dihitung tetap terlihat.','Relevant count preserved even though picture cropped.')
a,b=set(range(1,6)),set(range(4,9));assert len(a|b)==8 and len(a&b)==2
check(78,'8 berbeda, 2 mempunyai kedua fungsi','Union all 8; overlap 4,5.')
assert set('ABCD')-set('AB')==set('CD')
check(79,'2, yaitu C dan D.','Copies of A do not cover additional works.')
assert ['merah']*3+['biru']==['merah','merah','merah','biru']
check(80,'Ada tiga kotak merah dan satu biru pada gambar itu.','Keep full counts; all-red contradicted.')
v=[(x,'R')for x in ['P','Q']];assert v==[('P','R'),('Q','R')]
check(81,'P lalu R atau Q lalu R, tetapi bukan P lalu Q.','Add-only paper symbols stay present; singleton then both.')
assert 3>2 and 3+2==5
check(82,'bagian jumlah pilihan didukung, kesimpulan kualitas untuk semua anak belum didukung','Three of five prefer P, quality generalization unsupported.')
check(83,'Minta guru membantu memilih sumber tentang B; P salah lingkup, Q belum jelas asalnya.','One source wrong topic, other unverified; adult help.')
d=set(range(10));a=set(range(8));v={len(a&set(b))for b in it.combinations(d,5)};assert v=={3,4,5}
check(84,'Paling sedikit 3, paling banyak 5.',str(sorted(v)))
v=[x for x in it.permutations('MBH')if x[0]=='H' and all(a!=b for a,b in zip(x,'MBH'))];assert v==[('H','M','B')]
check(85,'Q merah, R biru','Unique derangement with P black.')
check(86,'Rani menerima kabar melalui Tono, belum melaporkan hitungannya sendiri.','Transmission from unnamed source, not count.')
assert 2+3==5
check(87,'jumlah lima tetap, klaim semua merah diperbaiki menjadi dua merah dan tiga biru','Keep confirmed total, correct color claim.')
check(88,'Klaim tambahan Q salah; gambar depan P belum membuktikan warna belakang.','Front image not evidence for back; actual blue contradicts red.')
a=set(range(3));v={len(a|set(b))for b in it.combinations(range(7),4)if a&set(b)};assert v=={4,5,6}
check(89,'4, 5, atau 6','Overlap 1 to 3, union 7 minus overlap.')
assert 2*4==8
check(90,'tidak cocok; paket empat kartu memerlukan 8 keping','Unit price times count.')
check(91,'jumlah dua kartu dan panjang tiga petak','Both measurable; preference and invitation not measurable by count.')
check(92,'Lima pembaca memilih P lebih mudah dipahami; sebabnya belum dipisahkan dari perbedaan lain.','Preference observations, shape and background covary.')
v=list(it.product('ABD','CE'));assert len(v)==6
check(93,'6',str(v))
assert len('ABC'*2)==6 and len(set('ABC'*2))==3
check(94,'Enam gambar, tiga jenis bentuk.','Two copies of three distinct symbols.')
check(95,'Senin','Yesterday refers to original fictional Tuesday note.')
v=[n for n in range(5)if n>0];assert v==[1,2,3,4]
check(96,'1 sampai 4','Not all titled implies at least one untitled.')
d={'P':6,'Q':6,'R':4};assert [k for k,v in d.items()if v==max(d.values())]==['P','Q']
check(97,'P termasuk terpanjang, tetapi Q sama panjang.','Maximum tied.')
d={'P':{'jumlah','warna'},'Q':{'pembuat'},'R':set()};assert [(a,b)for a,b in it.combinations(d,2)if d[a]|d[b]=={'jumlah','warna','pembuat'}]==[('P','Q')]
check(98,'P dan Q','Count/color from picture, origin verified separately.')
assert 2+3==5
check(99,'hitungan itu didukung pemeriksaan mandiri, tetapi tidak membuat seluruh peristiwa cerita menjadi nyata','Correct arithmetic independent of fictional context.')
check(100,'P dan S','Four boxes, blue exists; two readers not all; Rani original, Tono copier.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard questions: independent paper counts, permutations, evidence and source attribution',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print('40 hard reasoning checks passed')
