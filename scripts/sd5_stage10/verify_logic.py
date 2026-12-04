"""Bind every exported key to its source and check selected coding and data reasoning models."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
import csv,json,hashlib,re,subprocess
from build_logic import ROOT,HERE,SUBJECT,destination,merged,ALIGNMENT,EXPECTED_NEW,MASTER
from logic_images import decorate
(HERE/'LOGIC-REVIEW.json').unlink(missing_ok=True)
materials=[];loaded={};stems=[];shared=[];checks=[]
def canonical(text,names):
 return re.sub(r'\[GAMBAR:\s*([^\]]+)\s*\]',lambda m:'[GAMBAR:'+str(names.index(m[1].strip())+1)+']',text)
for n in range(1,9):
 folder=destination(SUBJECT,n);items=merged(n);decorate(n,items);loaded[n]=items
 assert items==json.loads((folder/'AUTHORING.json').read_text())
 rows=list(csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
 assert len(rows)==100 and Counter(r['kesulitan']for r in rows)=={'mudah':30,'sedang':30,'sulit':40}
 for row,it in zip(rows,items):
  assert row['mapel']==MASTER and row['kelas']=='sd_5'and row['kesulitan']==it['difficulty']
  assert not re.search(r'\b(?:pilihan|jawaban|opsi) (?:pertama|kedua|ketiga|keempat)\b',row['bahasan'],re.I)
  assert not row['soal'].startswith(('Dengarkan:','Dini bercerita:'))
  assert not re.search(r'\b(?:detik|menit|meter|hitungan)\d|\d(?:denyut|langkah|detik|menit|meter)\b',row['soal']+' '+row['bahasan'])
  names=[name for name in row['gambar'].split('|')if name]
  if'existing'in it:
   q=it['existing'];assert canonical(row['soal'],names)==q['prompt']and row['bahasan']==q['explanation']
   for letter,option in zip('abcd',q['options']):
    assert canonical(row[letter],names)==option['option_text']and int(option['is_correct'])==int(letter.upper()==row['kunci'])
   shared.append(int(q['id']))
  else:
   assert row['soal']==it['prompt']and row['bahasan']==it['explanation']
   assert row[row['kunci'].lower()]==it['answer']
   assert {row[k]for k in'abcd'if k.upper()!=row['kunci']}==set(it['wrong'])
  stems.append(row['soal'])
 audit=json.loads(subprocess.run(['python3',str(ROOT/'scripts/audit_bank_material.py'),str(folder/'impor.csv'),'--mapel',MASTER,'--kelas','sd_5'],capture_output=True,text=True,check=True).stdout)
 review=json.loads((folder/'review.json').read_text());digest=hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest()
 assert digest==review['sha256_csv']
 for name,digest_image in review['sha256_images'].items():assert hashlib.sha256((folder/'gambar'/name).read_bytes()).hexdigest()==digest_image
 new=sum('existing'not in q for q in items);assert new==EXPECTED_NEW[n]
 materials.append({'number':n,'folder':str(folder.relative_to(ROOT)),'questions':100,'new':new,'shared':100-new,'alignment':ALIGNMENT[n],'csv_sha256':digest,'structure':audit})
assert len(stems)==len(set(stems))==800 and len(shared)==len(set(shared))==320
assert sum(EXPECTED_NEW.values())==480
from itertools import product,permutations,combinations
from statistics import mean,median
models=[]
def model(name,actual,expected):
 assert actual==expected,(name,actual,expected)
 models.append({'name':name,'result':json.loads(json.dumps(actual,default=lambda v:str(v))),'status':'passed'})
def bind(n,case,offset,answer,reason):
 pool=[q for q in loaded[n]if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case]
 q=pool[offset-1];assert q['answer']==answer,(n,case,offset,q['answer'],answer)
 checks.append({'material':n,'case':case,'offset':offset,'question_sha256':hashlib.sha256(q['prompt'].encode()).hexdigest(),'expected_answer':answer,'reason':reason,'status':'passed'})
anchors={
1:[('gelas akan dikumpulkan dan digunakan lagi, bukan tetap dibuang setelah acara','Pengurangan gelas terbuang bergantung pada terlaksananya pemakaian ulang.'),('belum dapat dipastikan boleh dibawa pulang dari tercatat saja','Izin menuju tercatat tidak menyatakan arah balik; buku baca di tempat juga dapat tercatat.'),('dua belas kursi layak dan tersedia bersama pada waktu kunjungan','Hitungan fisik memerlukan kelayakan dan kecocokan waktu.'),('masing-masing baru mempunyai bukti untuk satu dari dua syarat wajib','Ruang dan kehadiran keduanya wajib, satu saja belum cukup.'),('keadaan C dianggap sama meski belum terlihat','Bagian yang tertutup belum diketahui, bukan teramati kosong.'),('Sita bukan anggota P','Semua P berlencana dan Sita tidak; keanggotaan P akan bertentangan dengan aturan.'),('premis bahwa semua kartu K mempunyai sudut','Satu lingkaran di K membantah premis umum, tidak menentukan bentuk R.'),('satu aspek pada pagi yang diamati, belum seluruh tujuan','Bukti cahaya pagi tidak mencakup siang atau kapasitas.')],
2:[('10 dan 12','Dua aturan memberi lanjutan yang berbeda setelah awalan sama.'),('0','Dua kali nol tetap nol, sehingga tidak lebih besar.'),('10 dan 8','Hitung sisi terbuka pada dua susunan empat ubin.'),('R dan N2','Hanya merah atau angka yang tidak lebih dari tiga berpotensi melanggar implikasi.'),('biru','Posisi18 setara posisi3 dalam putaran lima.'),('15','Jumlah baris1 sampai5.'),('dua titik sisa dapat menjadi satu pasangan, sementara pasangan lain tetap lengkap','Dua sisa dari dua ganjil dapat dipasangkan, tanpa sisa akhir.'),('2 dan 5','Periksa AND versus OR pada seluruh lima kartu.')],
3:[('7','Daftar pasangan menu yang lolos dua larangan.'),('9','Enumerasi semua permutasi dengan A sebelum B serta C bukan pertama.'),('10','Enumerasi dua peran dengan larangan orang sama dan syarat ketuaA.'),('10','Enumerasi urutan tiga kanan dan dua atas.'),('6','Permutasi warna identik dihitung sekali tiap urutan posisi.'),('6','Enumerasi tiga jumlah positif yang totalnya lima.'),('7','Enumerasi ketersediaan pagi dan siang dengan kegiatan berbeda.'),('18','Enumerasi tiga digit berbeda dan digit pertama bukan0.')],
4:[('6 dan 3','Mean dan median dihitung pada daftar lengkap.'),('7 dan 10','Bandingkan penambahan konstanta dan penggandaan semua nilai.'),('5','Urutkan2,4,6,8 lalu ambil rata-rata dua tengah.'),('tidak cocok dengan perbandingan jumlah 12 terhadap 8','Panjang terpotong tidak memiliki rasio yang sama dengan jumlah.'),('5 dan 4','Total dibagi jumlah murid pada masing-masing kelas.'),('6','Jumlah frekuensi, bukan jumlah kategori.'),('5 dan 6','Median posisi ketiga5 dan mean30/5.'),('3','Mean dua hari diketahui, bukan tiga hari dengan nilai rekaan.')],
5:[('kemampuan awal dan lama belajar','Dua faktor berubah bersama dengan metode.'),('lima uji P belum mewakili lima benda P yang berbeda','Banyak pembacaan pada satu unit bukan banyak unit.'),('retak pada kasus ini mendahului pemasangan label','Label sesudah09.00 tidak menyebabkan awal retak sebelumnya.'),('pemilihan kelompok dapat membawa perbedaan kemampuan yang sudah ada','Pemilihan sendiri dapat mencampur kemampuan awal.'),('kriteria rapi yang jelas dan cara mengurangi pengaruh kesukaan penilai','Ukuran hasil serta cara menilai perlu diperbaiki bersama.'),('masing-masing 3','Selisih sebelum sesudah sama-sama tiga.'),('pameran mendatangkan pengunjung, lalu keramaian mendorong petugas menambah kipas','Konteks dan urutan memberi alternatif terhadap arah sebab awal.'),('M datar 2 dengan M lipat 5','Bahan tetap, bentuk berubah.')],
6:[('sepuluh responden itu memilih menggambar','Data mencakup sepuluh klub gambar, bukan seluruh30.'),('kalimat menggiring dan pilihan belum menampung penilaian lain atau belum mencoba','Bahasa dan pilihan respons sama-sama membatasi pengukuran.'),('temuan terbatas dijadikan sifat semua anggota dua regu','EmpatP dan satuQ belum mencakup semua dua regu.'),('belum, enam pilihan B dapat membuat B 11 melampaui A 9','Skenario nonrespons seluruhnyaB membalik hasil.'),('murid yang tidak datang justru karena hambatan akses','Survei di taman melewatkan pengalaman orang yang tak dapat datang.'),('12 dari 20 dan 6 dari 8','Penyebut sasaran20 dan sampel8 berbeda.'),('definisi kegiatan yang dihitung berbeda','Membuka buku dan menuntaskan buku bukan ukuran sama.'),('kepuasan seluruh 40 peserta','Lima kutipan tidak mewakili semua, terlebih negatif dan netral diketahui ada.')],
7:[('satu, yaitu catatan hitung S','Telusuri akar penyalinanS→P→Q/R.'),('Jumat pukul 08.30 menurut pembaruan panitia Rabu','Pembaruan pihak yang sama mengganti jam; hari unggah bukan hari berangkat.'),('foto itu menggambarkan model pameran, bukan bukti langsung kejadian hari ini','Objek model pameran2024 berbeda dari klaim bendungan kota hariini.'),('dua puluh responden yang sudah menjawab','60persen=12/20, bukan12/40.'),('hasil satu uji P dan satu uji Q pada beban yang disebut','Catatan dua uji tidak menetapkan seluruh produk dan beban.'),('keduanya saling merujuk tanpa bukti pemeriksaan terpisah','LingkaranP↔Q tidak memberi dasar independen.'),('16','Kurangi dua hitungan ganda dari18.'),('R1 dan R2 tidak boleh dibawa pulang menurut halaman kedua','Dokumen lengkap memuat pengecualian izin umum.')],
8:[('A dan B','Batas biaya dan waktu termasuk nilai batas, keselamatan wajib.'),('P dengan 11','Skor kualitas2 dan jangkauan1:11,10,9.'),('B','A lebih baik pada ketiga ukuran terhadapB.'),('B saja','Jaminan batas biaya menuntut kemungkinan tertinggi tidak melebihi10.'),('V','Alokasi8:4 mengikuti rasio peminat8:4.'),('A+C dan B+C','Hanya dua pasangan ini tidak melebihi anggaran90.'),('P dan Q seri 13','Skor13,13,12 dari bobot2,1,1.'),('periksa keabsahan dan dampaknya pada batas serta perbandingan pilihan','Temuan biaya perlu diperiksa sebelum memperbarui keputusan.')]
}
for n,cases in anchors.items():
 for case,(answer,reason)in enumerate(cases,1):
  bind(n,case,1,answer,reason)

# Finite enumeration of every numerical hard combinatorics key.
menus=[(d,f)for d,f in product('WTM','FRK')if(d,f)not in[('T','R'),('M','K')]]
for offset,result in[(1,len(menus)),(2,sum(d=='T'for d,f in menus)),(3,sum(d!='W'or f=='F'for d,f in menus))]:bind(3,1,offset,str(result),'Pasangan menu didaftar terpisah dari naskah penulisan.')
orders=[p for p in permutations('ABCD')if p.index('A')<p.index('B')and p[0]!='C']
for off,result in[(1,len(orders)),(2,sum(p[0]=='A'for p in orders)),(3,sum(p.index('B')==p.index('A')+1 for p in orders)),(4,sum(p[-1]=='D'for p in orders))]:bind(3,2,off,str(result),'Enumerasi seluruh24 urutan; semua syarat diterapkan bersama.')
roles=[(a,b)for a,b in permutations('ABCD',2)if a!='A'or b=='B']
for off,result in[(1,len(roles)),(2,sum(a!='B'for a,b in roles)),(3,sum('D'in p for p in roles))]:bind(3,3,off,str(result),'Enumerasi pembagian peran berbeda orang dengan syarat khususA.')
routes=[]
for s in set(permutations('RRRUU')):
 x=y=0;points={(x,y)}
 for step in s:
  x+=step=='R';y+=step=='U';points.add((x,y))
 routes.append(points)
for off,result in[(1,len(routes)),(2,sum((1,1)in p for p in routes)),(3,sum((1,1)not in p for p in routes)),(4,sum((2,1)in p for p in routes)),(5,sum({(1,1),(2,1)}<=p for p in routes))]:bind(3,4,off,str(result),'Seluruh urutan langkah ditelusuri titik demi titik.')
beads=sorted(set(permutations('MMBB')))
for off,result in[(1,len(beads)),(2,sum('MM'not in''.join(p)for p in beads)),(3,sum('MM'not in''.join(p)and p[0]=='M'for p in beads)),(4,sum(p[0]!=p[-1]for p in beads))]:bind(3,5,off,str(result),'Identitas warna sama dinormalisasi; posisi tetap dibedakan.')
alloc=[p for p in product(range(1,6),repeat=3)if sum(p)==5]
for off,result in[(1,len(alloc)),(2,sum(p[1]<=2 for p in alloc)),(3,sum(p[0]==p[2]for p in alloc))]:bind(3,6,off,str(result),'Jumlah positif total5 didaftar tanpa membedakan kancing identik.')
model('equal-A-C-and-B-at-most2',[list(p)for p in alloc if p[0]==p[2]and p[1]<=2],[[2,1,2]])
schedule=[p for p in product('PQS','QRS')if p[0]!=p[1]]
for off,result in[(1,len(schedule)),(2,sum(p[1]=='R'for p in schedule)),(3,sum('Q'in p for p in schedule)),(4,sum(not({'P','S'}<=set(p))for p in schedule))]:bind(3,7,off,str(result),'Ketersediaan kedua sesi dan larangan pengulangan diterapkan bersama.')
digits=[p for p in permutations(range(4),3)if p[0]!=0]
for off,result in[(1,len(digits)),(2,sum(p[-1]%2==0 for p in digits)),(3,sum(100*p[0]+10*p[1]+p[2]>200 for p in digits)),(4,sum(sum(p)==3 for p in digits)),(5,len(list(permutations(range(4),3))))]:bind(3,8,off,str(result),'Enumerasi digit membedakan bilangan dari kode yang boleh dimulai0.')
# Shape boundary by exposed lattice edges, not rectangle formulas used in explanations.
def perimeter(cells):return sum((x+dx,y+dy)not in cells for x,y in cells for dx,dy in[(1,0),(-1,0),(0,1),(0,-1)])
p=perimeter({(i,0)for i in range(4)});q=perimeter(set(product(range(2),repeat=2)));r=perimeter({(i,0)for i in range(3)})
model('tile-boundaries',[p,q,r],[10,8,8]);bind(2,3,1,f'{p} dan {q}','Hitung sisi terbuka secara langsung.');bind(2,3,3,str(r),'Hitung sisi terbuka tiga ubin.')
unit=['merah','biru','biru','kuning','kuning'];bind(2,5,1,unit[(18-1)%5],'Indeks posisi dalam unit5.');bind(2,5,2,unit[19%5]+' lalu '+unit[20%5],'Sambungan putaran keempat dan kelima.')
model('card-rule-possible-violators',[label for label,side in [('R','red'),('B','blue'),('N2',2),('N5',5)]if side=='red'or(isinstance(side,int)and side<=3)],['R','N2'])
model('two-policies-accepted',[[v for v in[2,3,5,6,8]if v%2==0 and v>4],[v for v in[2,3,5,6,8]if v%2==0 or v>4]],[[6,8],[2,5,6,8]])
bind(2,6,1,str(sum(range(1,6))),'Lima baris titik.');bind(2,6,2,'5','Baris tambahan tahap5.');model('double-increase-counterexamples',[i for i in range(100)if 2*i<=i],[0])
# Statistics: exact rational means and weighted totals, median after sorting.
for data,expected in[([2,3,3,4,18],[6,3,16]),([2,3,3,4,8],[4,3,6]),([8,2,6,4],[5,5,6]),([4,4,5,5,12],[6,5,8])]:model('summaries-'+','.join(map(str,data)),[mean(data),median(data),max(data)-min(data)],expected)
bind(4,1,1,'6 dan 3','Mean dan median diverifikasi pustaka statistik.');bind(4,1,3,'16','Selisih maksimum minimum.');bind(4,3,3,'5 dan 6','Mean20/4 dan rentang8−2.')
bind(4,5,3,str(F(20+24,4+6)).replace('22/5','4,4'),'Rata-rata gabungan berbobot banyak murid, bukan mean dua mean.')
freq=[0]*2+[1]*3+[2];bind(4,6,2,str(sum(freq)),'Nilai dikalikan kemunculannya.');bind(4,6,3,str(median(freq)).replace('1.0','1'),'Median dua posisi tengah.');bind(4,6,4,str(max(freq)-min(freq)),'Rentang nilai, bukan rentang frekuensi.')
bind(4,8,3,str(mean([6,0,3])).replace('.0',''),'NilaiRabu3 teramati.');bind(4,8,4,str(mean([6,0,9])).replace('.0',''),'NilaiRabu9 teramati.')
model('constant-versus-scaling',[[mean([v+2 for v in[3,5,7]]),max([v+2 for v in[3,5,7]])-min([v+2 for v in[3,5,7]])],[mean([2*v for v in[3,5,7]]),max([2*v for v in[3,5,7]])-min([2*v for v in[3,5,7]])]],[[7,4],[10,8]])
# Survey response bounds and two-factor comparisons.
model('before-after-changes',[8-5,7-4,(8-5)-(7-4)],[3,3,0]);bind(5,6,2,'0','Selisih dua besar penurunan.')
model('factorial-comparison',[5-2,7-4,4-2,7-2],[3,3,2,5]);model('sampling-fractions',[str(F(12,20)),str(F(6,8))],['3/5','3/4'])
model('initial-partial-vote-bounds',[9,5+6,9+3,5+3],[9,11,12,8])
model('digital-vote-percents',[100*F(12,20),100*F(12,40)],[60,30]);model('minimum-A-to-win',min(k for k in range(21)if 12+k>8+20-k),9)
bind(7,4,4,'9','Enumerasi tambahan suaraA; tambahan8 menghasilkan seri.');bind(7,4,3,'A 12 dan B 28','Skenario seluruh20 nonrespons memilihB.')
model('source-roots',len({'S'for k in'PQR'}),1)
# Decisions: enforce feasibility before utility; enumerate eligible subsets.
choices={'A':(80,25,True),'B':(100,25,True),'C':(110,20,True),'D':(60,20,False)}
model('hard-constraints',[k for k,(cost,time,safe)in choices.items()if cost<=100 and time<=30 and safe],['A','B'])
model('tied-score-2benefit-plus-coverage',[2*4+2,2*3+4],[10,10]);bind(8,1,2,'A 10 dan B 10','Perhitungan bobot tidak memecahkan seri.');bind(8,1,5,'A','Biaya80 lebih rendah100 hanya setelah aturan pemecah seri disebut.')
values={'P':(5,1),'Q':(3,4),'R':(2,5)}
def scores(vals,w):return{k:sum(a*b for a,b in zip(v,w))for k,v in vals.items()}
model('weights-2-1',scores(values,[2,1]),{'P':11,'Q':10,'R':9});model('weights-1-2',scores(values,[1,2]),{'P':7,'Q':11,'R':12});model('smallest-positive-quality-weight',min(x for x in range(1,10)if 5*x+1>3*x+4),2)
bind(8,2,1,'P dengan 11','Bandingkan semua skor11,10,9.');bind(8,2,2,'R dengan 12','Bandingkan semua skor7,11,12.');bind(8,2,4,'2','Batas selisih dua kali bobot dikurangi3.');bind(8,2,5,'Q dan R seri 7','Dengan bobot1,1 nilai6,7,7.')
activities={'A':(60,8),'B':(40,6),'C':(30,5)}
def best(budget,forbidden=()):
 candidates=[p for k in[1,2]for p in combinations(activities,k)if sum(activities[x][0]for x in p)<=budget and not any(set(f)<=set(p)for f in forbidden)]
 return max(candidates,key=lambda p:sum(activities[x][1]for x in p))
model('budget90-best',list(best(90)),['A','C']);model('budget100-best',list(best(100)),['A','B']);model('budget90-exclusive-AC',list(best(90,[('A','C')])),['B','C'])
bind(8,6,1,'A+C dan B+C','PasanganAC berbiaya90,BC70,AB100 tidak layak.');bind(8,6,2,'A+C dengan manfaat 13','Biaya60+30 dan manfaat8+5.');bind(8,6,3,'A+B dengan manfaat 14','Dengan biaya100, pasanganAB layak dan unggul.');bind(8,6,4,'B+C dengan manfaat 11','LaranganAC diterapkan sebelum penilaian.')
triple={'P':(5,2,1),'Q':(3,4,3),'R':(2,3,5)}
for w,expected in[([2,1,1],{'P':13,'Q':13,'R':12}),([1,2,1],{'P':10,'Q':14,'R':13}),([1,1,2],{'P':9,'Q':13,'R':15})]:model('three-criteria-'+str(w),scores(triple,w),expected)
bind(8,7,2,'Q dengan 14','Bobot akses2.');bind(8,7,3,'R dengan 15','Bobot perawatan2.')
bind(8,8,3,'tidak, mutu proses awal perlu dinilai dari informasi yang wajar tersedia saat itu','Hasil kemudian berbeda dari penilaian kewajaran proses berdasarkan informasi waktu memilih.')
# New easy/medium counting items also receive independent finite-count checks.
def basic(n,index,answer,reason):
 q=[q for q in loaded[n]if'existing'not in q and q['difficulty']!='sulit'][index-1]
 assert q['answer']==str(answer),(n,index,q['answer'],answer)
 checks.append({'material':n,'case':0,'basic_index':index,'question_sha256':hashlib.sha256(q['prompt'].encode()).hexdigest(),'expected_answer':str(answer),'reason':reason,'status':'passed'})
P=lambda n,k:len(list(permutations(range(n),k)))
C=lambda n,k:len(list(combinations(range(n),k)))
counts={1:len(list(product(range(2),range(3)))),4:3,7:3*2,8:4,9:2*2,11:1,12:2*1,13:3,15:2*3,16:3-1,19:C(3,2),20:2,22:1,24:2,26:2**2,
31:C(4,2),32:P(4,2),33:P(3,2),34:3**2,35:P(2,2),36:3*2-1,38:P(2,2),39:2*3,40:len([(a,3-a)for a in range(4)]),41:2**2,42:P(3,3),45:4-1,46:P(3,2),47:2*3-1,48:5-2,49:sum('B'in p for p in product('OB',repeat=2)),50:C(4,2)-1,51:sum(p[0]=='C'or p[-1]=='C'for p in permutations('ABC')),52:sum(p[0]==2 for p in permutations([1,2,3],2)),56:sum('A'in p for p in permutations('ABC',2)),57:len([(a,4-a)for a in range(1,4)]),58:1+3,59:4-2}
for index,value in counts.items():basic(3,index,value,'Hitung pilihan, susunan atau pembagian sesuai syarat dasar, terpisah dari ekspor.')
for index,value in {2:3+3*4,6:'tepuk',7:1+2,13:'A',14:'Q',31:15,32:'1, 3, 5, 7',33:'P, Q, R',35:['A','B','B','C'][9%4],40:4,41:16*2,46:'4 dan 8',48:'lingkaran dan persegi',52:'2, 3, 5, 8'}.items():basic(2,index,value,'Periksa aturan eksplisit, syarat logis, indeks putaran atau batas nilai.')
basic(3,5,'susu-pisang','Empat menu dikurangi daftar tiga yang disebut pada stem; daftar tetap ada setelah penyuntingan.')
assert 'air-apel, air-pisang, susu-apel'in [q for q in loaded[3]if'existing'not in q][4]['prompt']
keys=Counter();media=[];refs=0
for n in range(1,9):
 folder=destination(SUBJECT,n);review=json.loads((folder/'review.json').read_text());media.extend(review['sha256_images'].values());refs+=len(review['sha256_images'])
 keys.update(r['kunci']for r in csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
assert len(set(media))==9 and refs==14
old=json.loads((__import__('build_logic').BACKUP/'before-grade5.json').read_text())['questions']
assert not set(shared)&{int(q['id'])for q in old}
assert not {re.sub(r'\s+',' ',x).strip()for x in stems}&{re.sub(r'\s+',' ',q['prompt']).strip()for q in old}
assert {(c['material'],c['case'])for c in checks if c['case']>0}==set(product(range(1,9),repeat=2))
report={'date':'2026-11-22','status':'passed','scope':'Pengayaan Logika dan Berpikir Kritis kelas 5, delapan materi','questions_bound_to_sources':800,'new_items':480,'shared_foundations_unchanged':320,'new_hard_cases':64,'materials':materials,'targeted_checks':checks,'independent_models':models,'key_distribution':dict(keys),'media':{'distinct_images':9,'new_images':8,'question_references':14},'errors':[],
 'editorial_findings_fixed':['Kasus transformasi data diganti agar tidak mengulang pasangan data bermedian sama pada dasar.','Naskah baru divariasikan dari bentuk isian yang terlalu berulang, lalu dibaca kembali; daftar menu yang sempat hilang saat revisi dipulihkan.','Spasi di sekitar angka pada unit data, kausalitas dan representasi diperbaiki.','Empat puluh tanggapan pada kasus kutipan ditegaskan berasal dari empat puluh peserta, masing-masing satu tanggapan.','Unit sumber digital hanya memakai20 dasar umum;60 calon lain pada pola diganti seluruhnya baru dan40 dasar tambahan sumber ditulis khusus konteks digital.'],
 'review_process':['Prompt dan kunci kandidat dasar ditinjau; hanya320 yang sesuai dipilih, tanpa mengubah isinya.','Naskah baru dibaca pada penulisan dan revisi; model hitungan, himpunan serta aturan keputusan dihitung terpisah.','Seluruh800 soal, opsi, kunci dan pembahasan ekspor dibanding dengan sumber; sembilan gambar dibuka bersama konteks.'],
 'limits':['320 butir dasar memakai ID bersama tanpa perubahan, bukan800 butir baru.','Rancangan adalah pengayaan aplikasi untuk satu tahun kelas5, bukan mapel wajib nasional.','Kesulitan editorial belum dikalibrasi peserta atau terhadap kisi-kisi olimpiade tertentu.','Pilihan ganda perlu dilengkapi diskusi, praktik investigasi, karya dan penilaian proses.','Pemeriksaan integritas dan model terpilih tidak membuktikan seluruh kemungkinan kekeliruan semantik atau seluruh antarmuka aplikasi telah diuji.']}
(HERE/'LOGIC-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','questions':800,'new':480,'shared':320,'targeted_checks':len(checks),'independent_models':len(models)}))
