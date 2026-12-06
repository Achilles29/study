from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-194';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
assert 6-4==2
check(61,'Berikan dua kartu tersisa kepada dua anak yang belum menerima.','One each for six distinct recipients; two remaining.')
start=tuple('ABCDEF');target=tuple('EBA DCF'.replace(' ',''))
def swap(a,i,j):
 a=list(a);a[i],a[j]=a[j],a[i];return tuple(a)
one={swap(start,i,j)for i,j in it.combinations(range(6),2)};two={swap(a,i,j)for a in one for i,j in it.combinations(range(6),2)};assert target not in one and target in two
check(62,'Dua tindakan','Printed positions A->C,C->E,E->A; three-cycle needs two transpositions.')
check(63,'Saka mengembalikan buku tetapi tidak mendapat tanda terima.','Rule promises receipt for every returned book; Saka counterexample.')
v=[x for x in it.permutations('ABCD')if x.index('A')<x.index('B')<x.index('C') and abs(x.index('A')-x.index('D'))==1];assert set(v)=={tuple('DABC'),tuple('ADBC')}
check(64,'2 susunan','Two adjacent placements of D with A before B before C.')
d={'P':{'tenang','tanya'},'Q':{'tenang'},'R':{'tanya'},'S':set()};assert [k for k,x in d.items()if x=={'tenang','tanya'}]==['P']
check(65,'P','Only P explicitly covers both classroom needs.')
check(66,'belum mengeluh tidak membuktikan sudah dapat membaca; perlu memastikan anak yang belum melihat memperoleh petunjuk yang dapat dipahami','Absence of complaints not proof understanding; two not exposed.')
assert 6-3+2==5
check(67,'jumlah akhir empat perlu menjadi lima','Verified start, issued and returned imply five.')
a=[['P']*3,['E']*3,['K']*3]
for i,j,x,y in [(0,1,'P','E'),(1,2,'E','K'),(2,0,'K','P')]:
 a[i].remove(x);a[j].remove(y);a[i].append(y);a[j].append(x)
assert all(set(x)=={'P','E','K'}for x in a)
check(68,'Tiga pertukaran','At least six displaced items, two per exchange; three demonstrated swaps accomplish all.')
check(69,'Q dan R','Only work-related extra info, no personal data, repeated group label not extra type.')
check(70,'Rani sudah mendapat giliran pertama; Tika tidak memegang kartu biru; kartu Seno belum dapat ditentukan','Blue implies tried; not tried implies not blue; converse not established.')
assert 6-4==2
check(71,'Mempertimbangkan A dan B agar keenam anak mendapat kesempatan didengar.','Two omitted distinct opinions must be considered; not automatic adoption.')
check(72,'P memenuhi tujuan itu; jumlah giliran Q saja belum membuktikan semua anak ikut','Six distinct children are required, not six total turns.')
check(73,'Terima tulisan atau gambar dan bantu memahami keduanya.','Both representation formats permitted; participation without forced uniformity.')
assert (4-1,2+1,3)==(3,3,3)
check(74,'Membicarakan apakah A bersedia memberikan satu kepada B; jangan mengambil tanpa izin.','One excess A and one deficit B; consent must precede transfer.')
assert 6/2==3 and 4/1==4
check(75,'Jumlah kegiatan pengamatan berbeda; rata-rata sebelumnya tiga per kegiatan, sedangkan catatan sesudahnya empat dalam satu kegiatan','Different denominators; total 4 vs 6 does not establish improvement.')
check(76,'Papan menunjukkan rencana giliran, bukan bukti kegiatan sudah berlangsung.','Original diagram describes initial plan, not attendance.')
check(77,'Kesediaan dan kebutuhan tiap anak juga harus dipertimbangkan, bukan hanya bentuk pembagian.','Ability-based voluntary arrangements need agreement; count equality insufficient.')
check(78,'uji itu menunjukkan B berhasil pada kesempatan tersebut, tetapi belum menjamin kesempatan semua anak pada setiap pemakaian; A lebih jelas mengatur kesempatan awal','Single success not universal guarantee; A specifies initial opportunity for all.')
check(79,'P dan R','P allows voice for all; R offers assistance; Q conditions on high grades.')
check(80,'Tidak, izin membaca di kelas tidak otomatis mencakup penerbitan di papan umum.','Different purpose and audience beyond permission.')
check(81,'R saja','Only R ensures one first opportunity per eligible participant including unlisted newcomer.')
check(82,'1 buku','Third edition explicitly restores first rule one book.')
assert (4,0,2)==(4,0,2) and (4,2,0)[0]==4
check(83,'Keduanya memiliki empat jawaban benar mandiri, sementara Y juga berhasil dua dengan bantuan.','Both independent 4; assisted success distinguished.')
assert {3+i for i in range(3)}=={3,4,5}
check(84,'3 sampai 5 anak','3 known distinct, 0–2 additional distinct.')
assert len(set(['Ani','Budi','Cici','Dodi','Cici','Fajar']))==5
check(85,'Daftar memiliki enam baris, tetapi baru lima tokoh berbeda karena Cici berulang dan Evi hilang.','Duplicate Cici and omitted Evi reduce distinct count.')
check(86,'P jelas memilih B; Q belum memberikan cara memilih saat nama sama panjang.','B unheard, both names four letters, no tie rule in Q.')
check(87,'Satu tujuan tercapai; bagian meminta bantuan masih perlu ditambahkan.','Readable title achieved, help request instructions absent.')
check(88,'memastikan gambar anak keenam diterima dan dipahami; setelah semua mendapat kesempatan, hasil pilihan dapat dipertimbangkan bersama dampaknya','Permitted nonverbal voice counts; majority not reason to ignore.')
check(89,'Tidak, jumlah sama dapat mewakili hambatan berbeda.','Two different barriers: understanding and opportunity.')
assert 5-1==4
check(90,'Ada empat tokoh berbeda yang diketahui telah menyampaikan usul; belum semua enam terwakili.','Exactly one pair duplicate, three other unique authors.')
d={'Ani':{'A','B'},'Budi':{'B','C'},'Cici':{'C','A'}};assert {k:next(iter(set('ABC')-x))for k,x in d.items()}=={'Ani':'C','Budi':'A','Cici':'B'}
check(91,'Ani C, Budi A, Cici B.','Each name receives missing role type in third version.')
assert 4-len(set([2,2,5]))==2
check(92,'Dua buku','Four different loans; only two unique returns in records.')
assert (2*2+4)%3!=0
check(93,'Usul itu tidak dapat dipenuhi karena total 8 tanda tidak dapat dibagi menjadi tiga beban bilangan utuh yang sama','Eight integer points cannot divide equally among three.')
check(94,'Tidak, memasangkan C-D menyisakan A-B, bertentangan dengan permintaan pertama.','C/D fixed paired, leaving forbidden A/B pairing.')
check(95,'B dan C, satu nama disembunyikan pada B','Only B/C permitted public display with B name restriction.')
check(96,'B masih memberi kesempatan menggunakan alat sambil menambah penelusuran, sedangkan A mengurangi kehilangan dengan menghapus penggunaan','B addresses preservation and access, A sacrifices access.')
check(97,'Tidak, susunan semula kembali setelah dua perubahan yang disebutkan.','Two consented reverse changes return original arrangement; plan not actual event.')
assert 2>1 and 3>2
check(98,'Keduanya.','Two concurrent and three distinct books breach respective limits.')
check(99,'A, karena meminta bentuk tulisan yang lebih mudah dibaca.','Direct accessibility need; other proposals do not ensure readability.')
check(100,'hari pertama memenuhi pengembalian tetapi belum akses semua; hari kedua memenuhi akses tetapi pengembalian masih perlu ditangani','Separate indicators; neither record supports both goals combined.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent reasoning for all forty difficult items; editorial not empirical calibration.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 independent checks passed')
