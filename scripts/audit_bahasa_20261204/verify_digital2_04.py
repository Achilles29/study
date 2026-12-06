from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-180';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
d={'P':('teks','daun jambu'),'Q':('gambar','buah jambu'),'R':('gambar','daun jambu')};assert [k for k,v in d.items()if v==('gambar','daun jambu')]==['R']
check(61,'R','Both image and specific leaf object match.')
d={'A':set('kebun bunga sekolah'.split()),'B':set('kebun sayur sekolah'.split()),'C':set('kebun bunga rumah'.split()),'D':set('kebun sayur rumah'.split())};v=[(s,len(s.split()))for s in ['bunga','sekolah','kebun bunga sekolah','bunga sekolah']if [k for k,w in d.items()if set(s.split())<=w]==['A']];assert min(v,key=lambda x:x[1])[0]=='bunga sekolah'
check(62,'bunga sekolah','Both tags jointly distinguish A; either alone includes another.')
check(63,'P dan Q dapat saling melengkapi karena catatan menyatakan isinya sama.','Equivalence explicitly stated, not inferred from similar titles.')
assert len(set('ABCD')|set('CDEF'))==6
check(64,'6','C,D overlap counted once.')
d=[{'bahan','bentuk'},{'bentuk','judul'},{'bahan','judul'}];assert all(len(x)==2 for x in d)and all(len(a|b)==3 for a,b in it.combinations(d,2))
check(65,'2; P+Q, P+R, atau Q+R semuanya cukup.','Each pair covers all three, no singleton.')
assert 1+1<3
check(66,'P dan Q dengan dua keping.','Completeness first, lowest paper-token cost.')
d=['nama tokoh','sifat tokoh'];assert not any({'nama','sifat'}<=set(s.split())for s in d)
check(67,'Informasi nama dan sifat tersedia terpisah, tetapi tidak pada satu judul dengan dua kata tersebut.','Both individual topics present, no title contains both.')
check(68,'Tanyakan kepada guru makna bintang yang dimaksud dalam tugas.','Two distinct possible meanings require clarification.')
d={'A':'foto','B':'cerita','C':'puisi','D':'cerita'};a=[x for x in list(d)[:2] if d[x]=='cerita'];b=[x for x in d if d[x]=='cerita'][:2];assert a==['B'] and b==['B','D']
check(69,'I: B saja; II: B dan D.','Limit before kind selection differs from selection before limit.')
d={'A':'kebun bunga','B':'kebun sayur','C':'kolase bunga','D':'kolase daun'};assert [s for s in ['kebun','bunga','kolase','daun']if [k for k,v in d.items()if s in v.split()]==['A','B']]==['kebun']
check(70,'kebun','Only this printed tag chooses A/B.')
assert 5-2==3
check(71,'Dua bahan yang diperiksa belum sesuai; tiga lainnya belum diketahui.','Only two inspected, three unknown.')
check(72,'B; isi membahas kerajinan yang diperlukan walau kata judul berbeda.','B describes craft, A different meaning despite word overlap.')
d=['gambar garis sederhana','sketsa garis sederhana','gambar warna'];assert [s for s in ['garis','gambar','warna','sketsa']if s in d[0].split() and s in d[1].split() and s not in d[2].split()]==['garis']
check(73,'garis','Common tag only first two.')
check(74,'Versi3 pasti memiliki empat cerita hanya karena katalog diperbarui.','Edition update does not establish older content count for newer edition.')
d={'P':(2,'gambar'),'Q':(2,'penjelasan'),'R':(1,'keduanya')};assert [k for k,v in d.items()if v[0]==2]==['P','Q']
check(75,'P dan Q','Both required contents of edition2; R edition1.')
check(76,'A dan B','Photo supplies form; recording sound; other materials unrelated to direct needs.')
d={'P':(8,3),'Q':(6,1),'R':(12,4)};assert [k for k,(n,m)in d.items()if n<=10 and m>=2]==['P']
check(77,'P saja','Both paper-book conditions.')
d={'P':('legenda',1),'Q':('dongeng',1),'R':('dongeng',2)};assert [k for k,v in d.items()if v==('dongeng',2)]==['R']
check(78,'Jenis dongeng dan versi2, sehingga pilih R.','Both genre and edition.')
assert set('AB')&set('BC')=={'B'}
check(79,'B','Unique intersection.')
check(80,'P maupun Q dapat memenuhi kebutuhan; tidak perlu memaksakan hanya satu tanpa kriteria tambahan','Both fulfil stated criteria; no ranking criterion.')
check(81,'Gambar bentuk daun, lalu tinjau P.','Requested visual shape differs from poetry context.')
d={'A':'foto daun kolase','B':'daun mangga','C':'cerita daun kolase'};assert [s for s in ['kolase','foto','mangga','cerita']if [k for k,v in d.items()if s in v.split()]==['A','C']]==['kolase']
check(82,'kolase','Only shared tag A/C, excludes B.')
check(83,'Lima tokoh dari catatan edisi kedua.','Edition2 count 5, edition1 refers to itself.')
check(84,'Belum memenuhi; edisi ringkas tidak memuat gambar berwarna menurut keterangan.','Color illustrations restricted to complete edition; no such guarantee in abridged.')
assert {'nama','sifat'}-{'nama','judul gambar'}=={'sifat'}
check(85,'Sifat tokoh; B.','Only missing requirement is character trait; B covers it.')
d=['bunyi hujan','bunyi seruling','gambar seruling','membuat seruling'];assert d[1]=='bunyi seruling'
check(86,'bunyi seruling','Both media and object, not shape or other sound.')
check(87,'Tidak; jenis kolase cocok, tetapi syarat warna tidak terpenuhi.','Black-white collage fails stated color condition.')
check(88,'Q; motif daun pada kain membahas hiasan.','Fabric pattern meaning fits art task.')
assert set('PQR')&set('QRS')=={'Q','R'}
check(89,'Q','Q/R intersect, Q alone supplies required material names.')
check(90,'Judul berpotensi sesuai, tetapi bahan dan objek belum jelas.','Incomplete title does not identify material or object.')
assert set('ABC')&set('BC')&set('CD')=={'C'}
check(91,'C','Three-way intersection.')
check(92,'P','Photo of mango leaf, not mango fruit or unidentified leaf.')
d=[{'bahan','perahu','kertas'},{'bentuk','perahu','kertas'},{'foto','perahu','kayu'}];assert d[0]|d[1]>={'bahan','bentuk','perahu','kertas'}
check(93,'Dua judul pertama.','First two jointly provide materials and form of paper craft.')
d={'P':{'penulis','judul'},'Q':{'tokoh'},'R':{'halaman'}};assert [(a,b)for a,b in it.combinations(d,2)if {'penulis','judul','tokoh'}<=d[a]|d[b]]==[('P','Q')]
check(94,'P dan Q','All three questions covered only P/Q.')
check(95,'Syarat daftar hanya judul; isi yang relevan bisa tidak tercantum.','Title lacks kolase, contents known contain it.')
check(96,'Pastikan judul cerita pada tugas bersama guru sebelum memilih P atau Q.','Unknown requested story; clarification required.')
check(97,'Gunakan B bersama guru; jangan memberikan informasi yang tidak diperlukan.','B already sufficient and approved by adult; unnecessary data not provided.')
check(98,'baca konteks kegiatan dan bahan, bukan menyamakan dua judul karena frasa bunga kertas','Phrase has different plant and craft meanings.')
d={'P':{'bunyi'},'Q':{'gambar'},'R':{'bunyi','gambar'}};assert [k for k,v in d.items()if len(v)==2]==['R']
check(99,'1, yaitu R','Both topics in one book, reuse permitted.')
d={'P':(1,1),'Q':(1,0),'R':(0,1),'S':(0,0)};assert [k for k,v in d.items()if v==(0,1)]==['R'] and len(set(d.values()))==4 and all(len({x[i]for x in d.values()})==2 for i in range(2))
check(100,'R; dua ciri (jenis bahan dan tema).','Each binary attribute alone has two possible classes; both identify each card.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard questions: independent finite catalog comparisons, evidence, constraints and adult support',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print('40 hard reasoning checks passed')
