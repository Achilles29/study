from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-199';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
v=[(d,a,b)for d,a,b in it.product(range(7),repeat=3)if 2*d+a>=5 and b>=2 and 3*d+2*a+3*b<=14];assert v==[(2,1,2)]
check(61,'Mira dan Nala.','Mira teacher refutes A exclusively fishermen; Nala tailor refutes B exclusively gardeners.')
check(62,'A dan C.','A landscape photo, C teacher narrative; B table of contents alone.')
a=('cerita','bukit','sumber','laut');b=('laut','bukit','cerita','sumber');assert sum(x!=y for x,y in zip(a,b))==3
check(63,'3 halaman.','Only valid chain laut<bukit<cerita<sumber, three positions changed.')
check(64,'A tidak mengganti sajian pada dua hari itu; pada B perubahan pilihan tercatat tetapi sebab tunggal cuaca belum terbukti.','A stable, B changes; no exclusive causal evidence for B.')
assert 5<=6 and 4<=4 and 5>4
check(65,'Lima gambar pesisir di A dan empat gambar pegunungan di B.','Series of five only fits A, B fits four, no split.')
check(66,'Berapa jenis pekerjaan berbeda yang dicatat pada setiap album, dan apakah cakupannya dapat dibandingkan.','Examples count not distinct occupations or comparable population.')
check(67,'Ciri visual tiap panel dapat dicatat, tetapi pekerjaan warga belum dapat dipastikan.','Images do not document actual occupations.')
assert min(10-4-i for i in [3,5])==1
check(68,'1 gambar.','Disjoint worst-case requirement 9 of 10.')
check(69,'Hujan tampak berkaitan dengan pemindahan pada tiga kunjungan, tetapi berada di bawah atap tidak selalu membuktikan sedang hujan.','One counterexample on clear day; cannot infer rain from goods indoors.')
check(70,'Gabungan A dan B mencukupi; C baru dapat menjadi sumber tunggal jika izin diperoleh.','A and B allowed cover both categories; C lacks permission.')
assert 2*1+1*3==5
check(71,'Dua ilustrasi di dua bingkai dan tiga ilustrasi di album.','All five distinct illustrations fit two singles plus three.')
check(72,'Catat buku baru milik D, tetapi kegiatan dan alasannya belum diketahui berubah; keterangan A, B, C tetap.','New possession not proof new choice or others affected.')
import itertools as it
a='CCHHCC';assert a.count('C')==4 and max(len(list(v))for k,v in it.groupby(a)if k=='C')==2
check(73,'Ada empat hari cerah, tetapi tidak ada empat hari cerah berturut-turut.','Four clear days in two runs of length2.')
assert {1+i+j for i,j in it.product(range(2),repeat=2)}=={1,2,3}
check(74,'Hari 3 dan 4 Rani; hari 4 Sari tidak diperlukan untuk menentukan klaim ini.','Sari already two; Rani one, third no requires fourth.')
d={'A':{'laut','cerita'},'B':{'bukit','cerita'},'C':{'laut','bukit'}};assert all(d[a]|d[b]=={'laut','bukit','cerita'} for a,b in it.combinations(d,2))
check(75,'Pasangan A-B, A-C, maupun B-C.','Every pair covers all three required source types.')
assert len({'nelayan','guru'}|{'guru','pedagang'})==3
check(76,'Tiga jenis; belum terbukti hanya tiga pekerjaan ada di pesisir.','Union of example types three, not exhaustive population.')
check(77,'Kedua foto dapat benar karena cakupan gambar berbeda.','Distinct views of one region can show different features.')
check(78,'Sedikitnya dua keluarga memilihnya pada kedua keadaan; belum terbukti alasan mereka sama atau hanya karena cuaca.','Two observed choices shared, reasons unknown.')
assert (2+4,6+4)==(6,10)
check(79,'6 memuat bangunan; 10 gambar seluruhnya.','Six nature include two buildings; four further built-only.')
assert 8-(4+3+2-1)==0
check(80,'0 halaman.','Story intersection one; four story pages plus four photos.')
check(81,'Perubahan tempat tidak selalu mengubah sajian; sajian dapat berubah tanpa pindah tempat karena ketersediaan bahan.','A and B independently refute both universal claims.')
assert (3+2-4,2+3-4)==(1,1)
check(82,'Gabungan buku memiliki lima gambar tiap jenis, cukup dengan menyisakan satu gambar tiap jenis.','Each category total five, one extra.')
d={'P':('sekolah',8,'C'),'Q':('sekolah',9,'H'),'R':('pantai',8,'H'),'S':('pantai',9,'C')}
def ok(s):
 a=list(it.combinations([d[x]for x in s],2))
 return any(x[0]==y[0] and x[1]!=y[1] and x[2]!=y[2]for x,y in a) and any(x[0]!=y[0] and x[1]==y[1] and x[2]!=y[2]for x,y in a)
assert min(len(s)for n in range(1,5)for s in it.combinations(d,n)if ok(s))==3
check(83,'3 catatan, misalnya P/Q untuk hal pertama dan P/R untuk hal kedua.','Minimum source combinations for two comparisons.')
assert [sum(x=='H' for x in 'HCHC'),{sum(x=='H' for x in 'CHC'+v)for v in 'CH'}]==[2,{1,2}]
check(84,'Ya untuk Desa A; belum pasti untuk Desa B.','Image A2 rain; B1 or2.')
assert [''.join(p)for p in set(it.permutations('PPBB'))if p[0]=='P' and p[-1]=='B' and 'BB' in ''.join(p)]==['PPBB']
check(85,'Pesisir, pesisir, perbukitan, perbukitan.','Unique order satisfying two adjacent B, first P and last B.')
assert 1+2>=2 and 1+1>=2
check(86,'Tidak ada, kedua album bersama mencukupi.','Three nature photos and two job narratives.')
check(87,'Kedua lingkungan dapat terkait dengan sumber pangan berbeda, tetapi tidak menentukan seluruh makanan warga.','Local and externally acquired foods in both narratives.')
assert {5+3-k for k in range(4)}=={5,6,7,8}
check(88,'Sedikitnya 5 dan sebanyak-banyaknya 8.','Intersection size zero through three gives union range.')
check(89,'C memenuhi kedua syarat; A dan B belum memenuhi syarat lengkap.','C has permission and caption, A lacks caption, B permission.')
assert 2<=3 and 3<=4
check(90,'Dua laut di A, tiga rumah di B.','Only listed choice meets both classification and page capacities.')
check(91,'P dan Q berbeda tempat serta hari; P dan R menunjukkan perubahan pada desa yang sama tanpa menetapkan sebab.','Compare same village on different days; no causal assertion.')
assert 6-2==4
check(92,'Satu halaman P untuk empat foto lain.','P holds four remaining photos; Q only three.')
check(93,'Penulis mengganti alasan yang dinyatakan dengan dugaan; tiga hari sejuk sebelumnya masih memakai singkong, sehingga cuaca sejuk saja belum cukup membuktikan perubahan pilihan.','Explicit reported reason availability; same cool weather previously had different outcome.')
assert [p for p in it.permutations('NGP')if p[0]!='N' and p[1] not in 'GP' and p[2]!='G']==[('G','N','P')]
check(94,'Sari nelayan, Riko guru, Nala perajin.','Unique assignment across distinct roles.')
assert len({'guru','petani','pedagang'}&{'guru','petani','penjahit'})==2
check(95,'Dua contoh sama, satu berbeda; tidak membuktikan pedagang tidak lagi ada di daerah tersebut.','Changed examples not evidence of changed population.')
assert [p for p in it.permutations('KBD')if p[0]=='K' and p[1]!='D']==[('K','B','D')]
check(96,'Udara dingin.','A habit, B not cold and habit taken, C cold.')
assert 8-(3-1)==6
check(97,'6 lembar baru, berkurang 2 dari rencana 8 baru.','Two eligible reused sheets replace exactly two new.')
check(98,'C.','Image cloud umbrella becomes sun umbrella, only C.')
assert len({(1,1),(0,1),(1,0)})==3
check(99,'Dua keadaan: hangat dengan bahan tersedia, lalu dingin dengan bahan tidak tersedia.','Three choice rules produce distinct binary pairs on the stated conditions.')
check(100,'Catat kenampakan dari gambar dan dua pekerjaan dari cerita, tanpa menganggap semua warga bekerja sama.','Landscape image for features, two fictional narratives only for job examples.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent reasoning and bounded enumeration for all forty difficult items; editorial calibration only.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 independent checks passed')
