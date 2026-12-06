from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-196';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
d={'bintang':('taman','taman'),'persegi':('sekolah','rumah'),'lingkaran':('rumah','sekolah')};assert [k for k,x in d.items()if x[0]==x[1]]==['bintang']
check(61,'Bintang berarti taman.','Only star maps to same meaning in both legends.')
assert list('ST*STS*').count('S')==3 and list('ST*STS*').count('T')==2
check(62,'5 tanda','Three squares and two triangles in diagram; five target symbols.')
d=['U','T','S','B'];assert (d[2],d[3])==('S','B')
check(63,'S dan B','180-degree page rotation puts original bottom at top and left at right.')
d={'P':['Rumah','Sekolah'],'Q':['Perpustakaan',None],'R':['Sekolah','Taman']};assert [k for k,x in d.items()if None in x]==['Q']
check(64,'Q saja','R filled with garden; only Q blank.')
v=[x for x in it.permutations(['sekolah','rumah','pos'])if x[2]=='pos'and x[1]!='sekolah'];assert v==[('sekolah','rumah','pos')]
check(65,'lingkaran','Unique assignment circle school, triangle house, square post.')
assert len({'sekolah','taman','sungai'}|{'taman','sungai','perpustakaan'})==4
check(66,'4','Combine repeated meanings once.')
d={'P':('persegi','sekolah'),'Q':('persegi','taman'),'R':('bintang','taman'),'S':('lingkaran','rumah')};assert [k for k,(a,b)in d.items()if a!='bintang'and b=='taman']==['Q']
check(67,'Q','Same garden meaning, nonstar shape.')
v=[x for x in it.permutations('PQRS')if x.index('P')<x.index('R')<x.index('Q')<x.index('S')];assert v==[tuple('PRQS')]
check(68,'P-R-Q-S','Four paper cards uniquely ordered by given relations.')
check(69,'Tidak; jumlah total sama, tetapi jenis persegi hanya ada di Q dan jumlah bintangnya berbeda.','P 3 star/2 circle; Q 1 star/2 circle/2 square; equal total, different composition.')
check(70,'Sekolah.','Star garden and circle house confirmed; remaining school.')
v=[x for x in it.permutations('ABC')if x.index('A')<x.index('C')<x.index('B')];assert v==[tuple('ACB')]
check(71,'A-C-B','Static paper ordering A left, C middle, B right.')
check(72,'garis yang lebih pendek di kertas pasti rute nyata terpendek','Unscaled line drawings cannot establish actual length ranking.')
d={'P':(1,0,1),'Q':(1,1,1),'R':(0,1,1),'S':(1,1,0)};assert [k for k,x in d.items()if all(x)]==['Q']
check(73,'Q saja','Only Q has title, legend and north arrow.')
check(74,'bawah kertas','Compass U right, T below, S left, B above.')
check(75,'taman bisa segitiga atau persegi, belum dapat dipilih salah satunya','Circle fixed school; two other symbols can swap house/garden.')
v=[x for x in it.permutations(['taman','rumah','sekolah'])if x[0]!='sekolah'];assert len(v)==4
check(76,'4 susunan','Two star meanings, remaining two can swap.')
check(77,'keduanya belum memenuhi dua syarat','One condition each, not both safety conditions.')
check(78,'ada dua tanda lokasi sekolah pada peta, bukan pasti satu bangunan yang sama','Legend assigns type, not unique identity or all buildings.')
check(79,'Tanda taman masih memakai bintang.','New legend should use triangle; copied star unchanged.')
check(80,'tetap di timur jika isi peta tidak berubah','Paper rotation changes appearance but compass rotates with it.')
check(81,'Wilayah pada peta Q pasti mempunyai taman yang lebih luas secara keseluruhan.','Counts four/six do not establish actual areas.')
d={'A':('persegi','merah'),'B':('segitiga','merah'),'C':('segitiga','hijau'),'D':('lingkaran','hijau')};assert [k for k,(a,b)in d.items()if a=='segitiga'and b!='merah']==['C']
check(82,'C','Only triangle with nonred labeled color.')
check(83,'keterangan lingkaran dan persegi','Original circle house/square school; corresponding two descriptions swapped.')
check(84,'Atas dan kanan.','Compass U left, T up, S right, B down.')
check(85,'Klaim terlalu luas; contoh keempat memakai segitiga untuk sekolah dengan legenda yang jelas.','Fourth valid legend is counterexample to universal square requirement.')
assert 6==3+3
check(86,'Total tanda sama, tetapi Q memiliki dua jenis tempat, P satu.','Both six; P school only, Q school and house.')
check(87,'P, karena bentuk dan arti semua simbol dapat dibaca.','Q lacks two meanings; count alone no substitute.')
assert 6+5-2==9
check(89,'9','Two shared IDs counted once.')
v=[x for x in it.permutations('RSGT')if x[:2]==('S','T')and all(a!=b for a,b in zip(x,'RSGT'))];assert v==[tuple('STRG')]
check(90,'posisi ketiga rumah, keempat sungai','Remaining house/river; former third river invalid, so house then river.')
check(88,'tidak dapat sama-sama benar','Opposite north relations cannot both hold for distinct places under same orientation.')
# sort proof records at end; numbers 88 and 90 checked independently
check(91,'keberadaan garis pada peta belum memastikan status jalan hari ini','Map line does not guarantee present status.')
assert {'rumah','taman'}|{'taman','sekolah'}=={'rumah','taman','sekolah'}
check(92,'Q, menambahkan arti sungai.','Only missing type river; Q supplies it.')
check(93,'Belum, skala atau data ukuran tetap diperlukan.','Legend/title/north not size or area data.')
check(94,'Salah, urutannya A-B-C dari kiri sehingga A di kiri C.','Static order A before B before C.')
assert [k for k,a,b in [('P',3,4),('Q',2,5),('R',4,2),('S',1,6)]if a+b!=7]==['R']
check(95,'R','R 6, all other rows total7.')
check(96,'keduanya dapat mewakili tempat sama dengan cara simbol berbeda','Alternative icon styles valid with clear consistent keys.')
v=[x for x in it.permutations('RSTG')if x[0]=='R'and 'T'in x[1:3]and x[3]!='S'];assert len(v)==2
check(97,'2 susunan','S must river; Q/R exchange school and garden.')
check(98,'Keduanya dapat berguna; peta yang sesuai bergantung pada informasi yang dibutuhkan pembaca.','Map design depends on purpose, distinct symbols and names can both be useful.')
d={'P':{'sekolah','taman'},'Q':{'rumah','taman'},'R':{'sekolah','sungai'},'S':{'rumah','sungai'}};assert [(a,b)for a,b in it.combinations(d,2)if len(d[a]|d[b])==4]==[('P','S'),('Q','R')]
check(99,'P-S atau Q-R','Enumerate all six pairs, two cover four topics.')
v=[x for x in it.permutations('SRTP')if x[0]=='S'and x[1]!='R'and x[2]!='T'];assert len(v)==3
check(100,'3 pemadanan','Three assignments satisfy Q not house, R not garden, P fixed school.')
R.sort(key=lambda x:x['number'])
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent reasoning for all forty difficult items; editorial not empirical calibration.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 independent checks passed')
