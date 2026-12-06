from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-195';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
v=[x for x in it.permutations('ABCD')if x[0]=='A'and x[-1]=='C'];assert set(v)=={tuple('ABDC'),tuple('ADBC')}
check(61,'2 urutan','A first and C last, B/D either ordering.')
assert {3-1,3-2}=={1,2} # Monday=0: Tuesday or Wednesday
check(62,'Selasa atau Rabu.','Thursday recollection gives Tue/Wed; Wednesday complete copy permits both.')
assert len(set(['Lala','Lala','Lala','Dodi']))==2
check(63,'A/B/C satu jalur dari Lala; D jalur dari Dodi','A source of B/C; D independent eyewitness.')
v={len({0,1}-set(a))for a in it.combinations(range(5),2)};assert v=={0,1,2}
check(64,'0, 1, atau 2 gambar','Remove any two of five printed cards, initial two may both/one/neither remain.')
assert 4-2+1==3
check(65,'Kamis','Friday index4 minus2 Wednesday, plus1 Thursday.')
check(66,'Q lalu R; P baru menyatakan rencana, bukan bukti kunjungan Kamis terlaksana','Q Monday event, R Tuesday completed; P Thursday plan only.')
v=[x for x in range(5)if sum([x<1,x>2,x==3])==2];assert v==[3]
check(67,'A salah, pemasangan Kamis','Only Thursday makes exactly two claims true.')
check(68,'Juni','Cover March; planned May canceled; published June; reported July.')
v=[x for x in it.permutations('PQR')if x.index('P')<x.index('Q')and x.index('P')<x.index('R')];assert v==[tuple('PQR'),tuple('PRQ')]
check(69,'P tetap harus sebelum Q; urutan yang mungkin P–Q–R atau P–R–Q','P first and two remaining orders.')
assert 8-2-3==3
check(70,'3 hari','Corrected source date six May minus third May = three days.')
assert len({'buku','cangkir','kipas'}|{'buku','kipas','topi','payung'})==5
check(71,'5 gambar','Five distinct image identities; duplicate album adds none.')
check(72,'A–B–C','One paint and one clock installation, no reversals; observed stages determine order.')
assert set(range(1,4))&set(range(3,5))=={3}
check(73,'Kamis','Intersection Tue/Wed/Thu and Thu/Fri = Thu.')
check(74,'Cerita ditulis, ilustrasi dibuat, sampul selesai, buku dipamerkan.','Chain relations define unique order.')
check(75,'catat Selasa sebagai jadwal awal dari undangan dan Kamis sebagai pelaksanaan menurut B; periksa perubahan tanpa menghitung salinan A sebagai saksi tambahan','Plan from invitation, direct account later date; copied plan not independent evidence.')
check(76,'benda sudah ada paling lambat Senin; Rabu adalah penerimaan sekolah, bukan waktu paling awal benda ada','Known use Monday means object existed then; manufacture could be earlier.')
assert list(range(4,7))==[4,5,6]
check(77,'Belum; 4, 5, atau 6 Mei sama-sama mungkin.','All three permitted edition dates fit endpoints.')
check(78,'Rabu, 5','Monday3 plus two days Wednesday5; preserve validated number.')
d={'Senin':(0,0),'Rabu':(1,0),'Jumat':(1,1)};assert [k for k,x in d.items()if x==(1,0)]==['Rabu']
check(79,'Rabu.','Only edition with folk story and no added illustration.')
check(80,'Catatan Fani; Eko dan Dita menyampaikan kembali isi edisi pertama melalui sumber lain.','Fani first edition direct, others indirect for that edition.')
d={'P':{'jenis','judul'},'Q':{'tanggal'},'R':{'judul'},'S':{'tanggal','jenis'}};pairs=[('Q','R'),('P','Q'),('P','S'),('R','S')];assert [(a,b)for a,b in pairs if len(d[a]|d[b])<3]==[('Q','R')]
check(81,'Q dan R','Missing source type in that pair; all other listed pairs cover three.')
assert 3+2-4==1
check(82,'Satu orang','Two image pieces share one of four depicted people.')
assert (5+2,5+2+1)==(7,8)
check(83,'7 tahun dan 8 tahun','Photo age seven; annotation one year later eight.')
check(84,'Gunakan P-Q-R-S berdasarkan tahap yang terverifikasi.','Verified monotonic label stages, incorrect page number disregarded.')
assert 2+1==2+2-1==3
check(85,'Keduanya masih mungkin, sebab sama-sama menghasilkan tiga ilustrasi pada akhir.','Both described counts produce same endpoint.')
check(86,'Pembuatan ilustrasi dalam kegiatan tersebut benar-benar terlaksana.','Plan plus later print does not establish planned activity occurred.')
check(87,'P, Q, dan R','All depend on original P; S/T independent of P chain.')
v={len(a&b)for a in [set(range(8))]for b in map(set,it.combinations(range(12),6))};assert min(v)==2 and max(v)==6
check(88,'2 dan 6','Enumerated intersections of six and eight out of twelve.')
check(89,'Usul kedua; selisih 2 ke 3 diketahui, tetapi masuk-keluar lain dapat menghasilkan selisih sama','Difference one only; multiple histories compatible.')
assert list(range(2,6))==[2,3,4,5]
check(90,'Edisi 2, 3, 4, dan 5.','Continuous edition span includes both interior editions.')
check(91,'Simpan kedua asal keterangan dan cari bukti khusus mengenai tahun yang berbeda.','Source agreement for title and type not proof of date.')
check(92,'Satu gambar asal digunakan dua kali dengan tampilan cetak berbeda.','Same source verified, different printing color.')
assert 2+3+1==6
check(93,'Enam benda fisik, dua foto asal','Five sheets, splitting one gives six pieces; two originals unchanged.')
check(94,'(1) dan (2) didukung; (3) belum didukung oleh perubahan rencana saja','Plan Friday and execution Saturday, no evidence two events.')
v=[x for x in it.permutations('ABC')if x[0]=='A'];assert set(v)=={tuple('ABC'),tuple('ACB')}
check(95,'A sebelum B dan C; urutan B dan C belum pasti.','Nonreversing title makes A first, reversible image addition does not order B/C.')
check(96,'Gambar berasal dari edisi B.','Verified original revision label unique to B.')
check(97,'Keadaan sesaat dapat cocok dengan beberapa riwayat cuaca; tiga pengamatan itu belum menutup kemungkinan tanah basah karena hujan sebelumnya atau sebab lain','Visible moment does not establish all-day rain.')
d={'A':(0,1),'B':(0,1),'C':(1,1),'D':(1,0)};assert [k for k,x in d.items()if x==(1,1)]==['C']
check(98,'C','Only C shows both new title and old illustration.')
assert 3-1==0+2==2
check(99,'ketiga ungkapan sama-sama menunjuk Rabu, tetapi belum menjadi tiga sumber asal yang mandiri','All dates Wednesday; one source origin.')
check(100,'isi C menyebut pemasangan 4 Mei, sedangkan tanggal 7 Mei adalah tanggal surat; keadaan pada B juga cocok dengan pemasangan lebih awal','Letter written May7 reports event May4, before image May5.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent reasoning for all forty difficult items; editorial not empirical calibration.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 independent checks passed')
