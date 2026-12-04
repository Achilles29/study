from author import *
from itertools import permutations,combinations

def nq(s,n,l,d,p,v,why,c,unit='',wrong=None):
 v=F(v);suffix=(' '+unit)if unit else''
 if wrong is None:wrong=[v+1,v+2,max(F(0),v-1),v+3,v+4]
 wrong=list(dict.fromkeys(F(x)for x in wrong if F(x)!=v))[:3];assert len(wrong)==3,(d,v,wrong)
 number(s,n,l,d,p,str(v)+suffix,[str(x)+suffix for x in wrong],why,c)
S='informatika-kompetitif'
# Fungsi murni, parameter, nilai balik, ruang lingkup, komposisi, pengujian, dan modul.
for t in range(3):
 a,b=3+t,2+t
 examples=[
 ('return','Fungsi dua_kali(x) mengembalikan 2*x. Berapa nilai dua_kali('+str(a)+')?',2*a,'Nilai argumen menggantikan x; keluaran adalah dua kali argumen.',{'kind':'mul','a':2,'b':a}),
 ('parameter',f'Fungsi luas(p,l) mengembalikan p*l. Pada pemanggilan luas({a},{b}), berapa hasilnya?',a*b,'Parameter p dan l menerima nilai sesuai urutan pemanggilan; keduanya dikalikan.',{'kind':'mul','a':a,'b':b}),
 ('bukan-cetak',f'Fungsi tambah(x) mengembalikan x+{b}, tanpa mencetak. Program hanya menjalankan y=tambah({a}). Berapa nilai y?',a+b,'Nilai balik disimpan pada y. Tidak adanya cetakan tidak menghilangkan nilai balik.',{'kind':'add','a':a,'b':b}),
 ('default',f'Fungsi ongkos(jumlah,tarif=3) mengembalikan jumlah*tarif. Argumen tarif tidak diberikan pada ongkos({a}). Berapa hasilnya?',a*3,'Tanpa argumen tarif, nilai baku 3 digunakan untuk setiap satuan jumlah.',{'kind':'mul','a':a,'b':3}),
 ('lokal',f'Program memiliki x={a}. Di dalam fungsi f(), dibuat variabel lokal x={a+7}; fungsi tidak mengubah variabel luar. Berapa x di luar setelah f() selesai?',a,'Variabel lokal berada di ruang lingkup fungsi; nilai x di luar tidak berubah.',{'kind':'identity','a':a}),
 ('panjang',f'Fungsi banyak(data) mengembalikan jumlah anggota daftar. Berapa banyak({list(range(a))})?',a,'Jumlah anggota daftar dihitung satu kali per anggota, termasuk nilai 0.',{'kind':'length','data':list(range(a))}),
 ('selisih',f'Fungsi sisa(awal,pakai) mengembalikan awal-pakai. Kotak memiliki {a+9} kartu dan dipakai {a}. Berapa nilai sisa({a+9},{a})?',9,'Fungsi mengurangi jumlah terpakai dari jumlah awal sesuai kontraknya.',{'kind':'sub','a':a+9,'b':a}),
 ('argumen-ulang',f'Fungsi plus(x) mengembalikan x+{b}. Dua pemanggilan plus({a}) dilakukan tanpa mengubah data luar. Berapa hasil pemanggilan kedua?',a+b,'Fungsi murni dengan argumen sama mengembalikan hasil sama, bukan melanjutkan hitungan sebelumnya.',{'kind':'add','a':a,'b':b}),
 ('maksimum',f'Fungsi terbesar(a,b) mengembalikan nilai yang lebih besar. Berapa terbesar({a},{a+4})?',a+4,'Fungsi membandingkan kedua nilai, bukan menjumlahkan keduanya.',{'kind':'max','data':[a,a+4]}),
 ('pembungkus',f'Modul label memiliki fungsi kode(x) yang mengembalikan x+10. Program memanggil label.kode({a}). Berapa nilai baliknya?',a+10,'Nama modul menunjukkan tempat fungsi; aturan perhitungan kode tetap x+10.',{'kind':'add','a':a,'b':10})]
 for d,p,v,w,c in examples:nq(S,3,'mudah',f'{d}-{t}',p,v,w,c)
for t in range(3):
 a,b=4+t,2+t;data=[a,b,a+2]
 examples=[
 ('komposisi',f'f(x)=x+{b}, sedangkan g(x)=2*x. Berapa f(g({a}))?',2*a+b,'Kerjakan g lebih dulu, lalu masukkan hasilnya sebagai argumen f.',{'kind':'affine','x':a,'a':2,'b':b}),
 ('urutan',f'kurang(x,y) mengembalikan x-y. Berapa kurang({a+5},{b})?',a+5-b,'Argumen pertama menjadi bilangan yang dikurangi; urutan argumen memengaruhi hasil.',{'kind':'sub','a':a+5,'b':b}),
 ('akumulasi',f'Fungsi jumlah(data) memulai total=0, lalu menambahkan setiap anggota data sekali. Berapa jumlah({data})?',sum(data),'Akumulator dijumlahkan dengan setiap unsur, bukan hanya unsur terakhir.',{'kind':'sum','data':data}),
 ('filter',f'Fungsi hitung_genap(data) menghitung anggota yang habis dibagi 2. Berapa hasil untuk {list(range(a,a+6))}?',3,'Enam bilangan bulat berurutan memuat tiga bilangan genap.',{'kind':'even_count','data':list(range(a,a+6))}),
 ('nilai-balik-awal',f'Fungsi batas(x): jika x>{a}, kembalikan {a}; selain itu kembalikan x. Berapa batas({a+2})?',a,'Ketika cabang pertama mengembalikan nilai, fungsi selesai; cabang berikutnya tidak dijalankan.',{'kind':'clamp','x':a+2,'cap':a}),
 ('dua-keluaran',f'Fungsi rentang(data) mengembalikan pasangan (terkecil,terbesar). Untuk data {data}, berapa jumlah kedua komponen pasangan itu?',min(data)+max(data),'Ambil nilai minimum dan maksimum lalu jumlahkan sesuai pertanyaan, bukan seluruh data.',{'kind':'minmaxsum','data':data}),
 ('baku-diganti',f'Fungsi harga(n,tarif=5) mengembalikan n*tarif. Berapa harga({a},{b})?',a*b,'Argumen tarif yang diberikan menggantikan nilai baku 5.',{'kind':'mul','a':a,'b':b}),
 ('salinan',f'Daftar asal berisi {data}. Fungsi salin_tambah membuat salinan daftar, menambahkan 99 ke salinan, lalu mengembalikan salinan. Berapa panjang daftar asal setelah satu pemanggilan?',3,'Yang ditambah adalah salinan; daftar asal tetap beranggotakan tiga unsur.',{'kind':'length','data':data}),
 ('kontrak',f'Kontrak fungsi segitiga(n) adalah jumlah 1 sampai n. Implementasi mengembalikan n*n. Pada n={a}, berapa hasil yang seharusnya menurut kontrak?',a*(a+1)//2,'Jumlah bilangan berurutan dapat dipasangkan dari dua ujung: n(n+1)/2.',{'kind':'triangular','n':a}),
 ('modul-komposisi',f'Modul ukur menyediakan cm(m)=100*m. Modul kemasan menyediakan tambah_ruang(cm)=cm+{b}. Berapa tambah_ruang(ukur.cm({a}))?',100*a+b,'Konversi panjang dilakukan dulu; tambahan ruang memakai satuan sentimeter yang sama.',{'kind':'affine','x':a,'a':100,'b':b})]
 for d,p,v,w,c in examples:nq(S,3,'sedang',f'{d}-{t}',p,v,w,c)
for t in range(4):
 a=t+3;data=[a,0,a+2,a-1]
 examples=[
 ('pemanggilan-bersarang',f'h(x)=2*x+1. Program menetapkan y=h(h({a}))-h({a}). Berapa y?',2*a+2,'h(h(a))=4a+3 dan h(a)=2a+1; selisihnya 2a+2.',{'kind':'affine','x':a,'a':2,'b':2}),
 ('samping',f'Daftar data mula-mula [{a}]. Fungsi catat(x) menambahkan x ke data yang sama, lalu mengembalikan panjang data. Program menghitung catat(8)+catat(9), dari kiri ke kanan. Berapa hasilnya?',5,'Pemanggilan pertama mengembalikan 2 dan kedua 3; mutasi daftar bertahan di antara pemanggilan.',{'kind':'append_calls','initial':[a],'adds':[8,9]}),
 ('rekursi-terbatas',f'Fungsi r(0)=1 dan r(n)=r(n-1)+2 untuk n bulat positif. Berapa r({a})?',1+2*a,'Dari 0 ke n ada n penambahan sebesar 2; dasar perhitungan adalah 1.',{'kind':'recurrence_add','n':a,'base':1,'step':2}),
 ('cache',f'Fungsi mahal(x) murni. Pembungkus cache menyimpan hasil per nilai x dan memanggil mahal hanya untuk nilai yang belum tersimpan. Cache mula-mula kosong. Berapa panggilan mahal untuk urutan [{a}, {a+1}, {a}, {a+2}, {a+1}, {a}]?',3,'Ada tiga argumen berbeda; setiap nilai baru memerlukan satu perhitungan dan sisanya memakai hasil tersimpan.',{'kind':'unique_count','data':[a,a+1,a,a+2,a+1,a]}),
 ('keliru-reset',f'Fungsi rata(data) seharusnya mengembalikan rata-rata. Versi salah mengatur total=0 di awal setiap putaran, lalu total=total+x. Untuk data [{a}, {a+3}, {a+6}], versi salah mengembalikan total/3. Berapa selisih hasil benar dikurangi hasil salah?',F(2*a+3,3),'Hasil benar a+3; versi salah hanya menyisakan anggota terakhir, sehingga mengembalikan (a+6)/3.',{'kind':'mean_reset_error','data':[a,a+3,a+6]}),
 ('alias',f'a=[{a}, {a+2}]. Fungsi ubah(data) menambahkan 1 ke anggota pertama daftar yang diterimanya, tanpa membuat salinan. Program menjalankan ubah(a) dua kali. Berapa jumlah anggota a akhirnya?',2*a+4,'Dua pemanggilan mengubah daftar yang sama; anggota pertama naik 2, anggota kedua tetap.',{'kind':'mutate_first','data':[a,a+2],'calls':2,'delta':1}),
 ('validasi',f'Fungsi aman(x) menerima hanya bilangan bulat dari 0 sampai {a}, termasuk batas. Penguji mencoba semua bilangan bulat dari -2 sampai {a+2}. Berapa masukan yang harus ditolak?',4,'Bilangan -2,-1 dan dua bilangan di atas batas atas berada di luar kontrak.',{'kind':'rejected_range','low':0,'high':a,'testlow':-2,'testhigh':a+2}),
 ('rekursi-pohon',f'Fungsi f(0) langsung mengembalikan 1. Untuk n>0, f(n) memanggil f(n-1) dua kali, tanpa cache. Berapa total pemanggilan fungsi, termasuk pemanggilan awal, untuk f({a})?',2**(a+1)-1,'Banyak pemanggilan mengikuti C(0)=1 dan C(n)=1+2C(n-1); setiap tingkat bercabang dua.',{'kind':'binary_calls','n':a}),
 ('komposisi-tak-komutatif',f'f(x)=x+{a} dan g(x)=3*x. Berapa f(g(2))-g(f(2))?',-2*a,'Urutan fungsi berbeda: f(g(2))=6+a, sedangkan g(f(2))=6+3a.',{'kind':'mul','a':-2,'b':a}),
 ('antarmuka',f'Modul menghitung potongan harga dalam rupiah: potong(harga,persen)=harga*persen/100. Pemanggil salah memberikan {a}/100 sebagai persen untuk harga 10000. Berapa selisih potongan yang benar untuk {a}% dan potongan versi salah?',99*a,'Masukan persen seharusnya berupa angka a, bukan pecahan a/100; potongan benar 100a dan versi salah a.',{'kind':'mul','a':99,'b':a})]
 for d,p,v,w,c in examples:nq(S,3,'sulit',f'{d}-{t}',p,v,w,c,wrong=[F(v)+1,F(v)+2,F(v)-1])
# Pencarian/pengurutan: jejak, invariant, duplikat, dan biaya yang didefinisikan eksplisit.
for t in range(5):
 a=t+2;xs=[a+4,a,a+2,a+1]
 cases=[
 ('linear',f'Pencarian linear memeriksa daftar {xs} dari kiri, berhenti pada kecocokan pertama. Berapa perbandingan untuk menemukan {a+2}?',3,{'kind':'linear','data':xs,'target':a+2},'Target berada pada posisi ketiga; dua anggota sebelumnya tetap diperiksa.'),
 ('tak-ada',f'Daftar terurut {list(range(a,a+5))} diperiksa dari kiri sampai nilai pertama yang lebih besar dari target. Berapa perbandingan untuk mencari {a+2.5}?',4,{'kind':'linear_sorted','data':list(range(a,a+5)),'target':str(F(2*a+5,2))},'Tiga nilai pertama lebih kecil dari target; nilai keempat lebih besar sehingga pencarian selesai.'),
 ('minimum',f'Satu tahap selection sort memilih nilai terkecil dari bagian belum terurut. Daftar awal {xs}. Berapa nilai pertama setelah tahap pertama?',a,{'kind':'min','data':xs},'Nilai minimum dipindah ke posisi pertama; bagian lain belum harus terurut.'),
 ('swap',f'Bubble sort menaik melakukan satu sapuan dari kiri pada {list(range(a+3,a-1,-1))}; setiap pasangan menurun ditukar. Berapa pertukaran pada sapuan itu?',3,{'kind':'bubble_pass','data':list(range(a+3,a-1,-1))},'Anggota terbesar bergerak ke kanan melalui tiga pertukaran bertetangga.'),
 ('insertion',f'Bagian terurut [{a}, {a+2}, {a+4}] menerima nilai {a+1}. Berapa anggota lama yang harus digeser satu tempat ke kanan pada insertion sort?',2,{'kind':'greater_count','data':[a,a+2,a+4],'target':a+1},'Hanya dua anggota yang lebih besar dari nilai sisipan yang perlu digeser.'),
 ('pencarian-biner',f'Pencarian biner memakai indeks mulai 0 dan titik tengah dibulatkan ke bawah. Pada {list(range(a,a+7))}, berapa perbandingan untuk menemukan {a+6}?',3,{'kind':'binary','data':list(range(a,a+7)),'target':a+6},'Titik tengah yang diperiksa adalah indeks 3, lalu 5, lalu 6.')]
 for d,p,v,c,w in cases:nq(S,1,'sedang',f'{d}-{t}',p,v,w,c)
 hard=[
 ('inversi',f'Daftar {xs} diurutkan menaik hanya dengan pertukaran dua anggota bersebelahan. Berapa pertukaran minimum yang diperlukan?',4,{'kind':'inversions','data':xs},'Setiap pertukaran bertetangga memperbaiki paling banyak satu inversi. Terdapat empat pasangan yang urutannya terbalik.'),
 ('duplikat',f'Pencarian harus mengembalikan indeks pertama target, indeks mulai 0. Daftar [{a-1}, {a}, {a}, {a}, {a+1}]. Berapa keluaran yang benar untuk target {a}?',1,{'kind':'first_index','data':[a-1,a,a,a,a+1],'target':a},'Walau ada tiga kecocokan, kontrak meminta indeks terkecil, yaitu 1.'),
 ('biner-maks',f'Pencarian biner standar pada daftar terurut tanpa duplikat berukuran {2**(t+2)-1} membagi interval pada titik tengah dibulatkan ke bawah. Berapa perbandingan maksimum sampai suatu target yang ada ditemukan?',t+2,{'kind':'binary_max','size':2**(t+2)-1},'Daftar berukuran 2^k-1 membentuk pohon pencarian seimbang dengan k tingkat; target terdalam membutuhkan k perbandingan.'),
 ('biaya-gabungan',f'Strategi A mencari linear dengan biaya {a+5} per kueri. Strategi B mengurutkan sekali dengan biaya {3*(a+3)} dan mencari dengan biaya {a+2} per kueri. Biaya dinyatakan dalam unit yang sama. Berapa kueri bulat terkecil agar B lebih murah daripada A?',a+4,{'kind':'search_cost','sort':3*(a+3),'linear':a+5,'binary':a+2},'Syaratnya 3(a+3)+(a+2)q<(a+5)q, sehingga q>a+3; kesamaan biaya belum memenuhi lebih murah.')]
 for d,p,v,c,w in hard:nq(S,1,'sulit',f'{d}-{t}',p,v,w,c)
# Graf: semua bobot nonnegatif, arah dan makna simpul dinyatakan.
for t in range(5):
 a=t+2
 easy=[
 ('derajat',f'Graf tak berarah mempunyai simpul pusat A dan {a+1} simpul luar. A dihubungkan ke setiap simpul luar tepat satu kali, tanpa sisi lain. Berapa derajat A?',a+1,{'kind':'identity','a':a+1},'Setiap sisi yang menempel pada A menyumbang satu pada derajatnya; tidak ada gelang atau sisi ganda.'),
 ('lintasan',f'Jaringan tak berarah berbentuk rantai P0–P1–…–P{a+3}; setiap sisi panjangnya 1 unit. Berapa jarak P1 ke P{a+2}?',a+1,{'kind':'sub','a':a+2,'b':1},'Pada rantai hanya ada satu lintasan sederhana; jumlah sisi sama dengan selisih indeks.'),
 ('arah',f'Rute satu arah terdiri atas A→B berbobot {a}, B→C berbobot 3, dan A→C berbobot {a+5}. Berapa biaya A ke C melalui B?',a+3,{'kind':'add','a':a,'b':3},'Biaya lintasan A→B→C adalah jumlah dua sisinya; arah keduanya sesuai perjalanan.'),
 ('isolasi',f'Graf memiliki dua rantai terpisah; rantai pertama berisi {a+1} simpul dan kedua {a+2} simpul. Tidak ada penghubung atau simpul lain. Berapa komponen terhubungnya?',2,{'kind':'identity','a':2},'Setiap rantai terhubung di dalamnya; kedua rantai terpisah sehingga membentuk dua komponen.'),
 ('bobot',f'Jalan A–B panjangnya {a} km dan B–C {a+1} km. Peta hanya memuat dua jalan ini. Berapa panjang perjalanan A ke C?',2*a+1,{'kind':'add','a':a,'b':a+1},'Karena tidak ada jalan lain, kedua ruas harus dilalui dan panjangnya dijumlahkan.'),
 ('tetangga',f'A terhubung langsung ke {a} simpul pada peta jaringan. Salah satu tetangganya terhubung lagi ke simpul Z yang tidak bertetangga dengan A. Tanpa menghitung A, berapa simpul yang dapat dicapai dalam paling banyak satu sisi?',a,{'kind':'identity','a':a},'Hanya tetangga langsung yang tercapai dalam satu sisi. Z memerlukan dua sisi sehingga tidak dihitung.')]
 for d,p,v,c,w in easy:nq(S,5,'mudah',f'{d}-{t}',p,v,w,c)
 medium=[
 ('terpendek',f'Graf berarah mempunyai A→B={a}, B→D=4, A→C=2, C→D={a+1}, A→D={a+8}. Angka menyatakan biaya, tanpa sisi lain. Berapa biaya minimum A ke D?',a+3,{'kind':'shortest','edges':[['A','B',a],['B','D',4],['A','C',2],['C','D',a+1],['A','D',a+8]],'start':'A','end':'D'},'Tiga pilihan biayanya a+4,a+3,a+8; yang melalui C paling murah.'),
 ('jembatan',f'Dua kelompok simpul masing-masing merupakan graf lengkap dengan {a+1} dan {a+2} simpul. Hanya satu sisi menghubungkan kedua kelompok. Setelah sisi itu dihapus, berapa komponen tersisa?',2,{'kind':'identity','a':2},'Masing-masing kelompok tetap terhubung di dalamnya, tetapi tidak saling terjangkau tanpa penghubung.')]
 for d,p,v,c,w in medium:nq(S,5,'sedang',f'{d}-{t}',p,v,w,c)
 hard=[
 ('kupon',f'Graf berarah: A→B={2*a}, B→D=8, A→C={a+1}, C→D=10. Kupon boleh membagi dua biaya tepat satu sisi; tidak wajib dipakai. Berapa biaya terkecil A ke D?',min(a+8,a+6),{'kind':'discount_path','edges':[['A','B',2*a],['B','D',8],['A','C',a+1],['C','D',10]],'start':'A','end':'D'},'Periksa kedua lintasan serta pilihan sisi yang didiskon. Jalur melalui C dengan diskon pada C→D memberi a+6, dan tidak ada pilihan yang lebih murah.'),
 ('batas-sisi',f'Graf berarah: A→B=1, B→C=1, C→D={a}, A→C={a+3}, A→D={a+8}. Perjalanan memakai paling banyak dua sisi. Berapa biaya minimum A ke D?',min(2*a+3,a+8),{'kind':'limited_path','edges':[['A','B',1],['B','C',1],['C','D',a],['A','C',a+3],['A','D',a+8]],'start':'A','end':'D','max_edges':2},'Rute murah A–B–C–D dilarang karena tiga sisi. Bandingkan biaya A–C–D dengan A–D; ambil yang lebih kecil. Batas dua sisi harus diterapkan sebelum memilih rute.'),
 ('lintasan-dag',f'Graf satu arah berlapis: S menuju tiap simpul pada lapis pertama yang berisi {a} simpul. Tiap simpul lapis pertama menuju kedua simpul lapis kedua. Kedua simpul lapis kedua menuju T. Tidak ada sisi lain. Berapa lintasan S ke T?',2*a,{'kind':'mul','a':a,'b':2},'Pilih satu dari a simpul lapis pertama dan satu dari 2 simpul lapis kedua; setiap pasangan menentukan satu lintasan.'),
 ('tambah-penghubung',f'Graf tak berarah memiliki {a+2} komponen terpisah. Sisi baru dapat menghubungkan dua simpul mana pun. Berapa sisi baru minimum agar semua komponen terhubung?',a+1,{'kind':'sub','a':a+2,'b':1},'Satu sisi dapat mengurangi jumlah komponen paling banyak satu; k komponen memerlukan dan cukup k−1 penghubung.'),
 ('hambatan',f'Graf berarah A→B={a}, B→D=2, A→C=3, C→D={a+2}, B→C=1. Sisi B→D ditutup. Berapa biaya minimum A ke D yang masih tersedia?',a+5,{'kind':'shortest','edges':[['A','B',a],['A','C',3],['C','D',a+2],['B','C',1]],'start':'A','end':'D'},'Bandingkan A–C–D (a+5) dan A–B–C–D (2a+3); untuk a≥2 nilai minimum adalah a+5, dengan seri saat a=2.'),
 ('kunjung-wajib',f'Graf berarah A→B={a}, A→C=1, C→B=1, B→D=3, C→D=1. Perjalanan A ke D wajib singgah di B. Berapa biaya minimumnya?',min(a,2)+3,{'kind':'visit_path','edges':[['A','B',a],['A','C',1],['C','B',1],['B','D',3],['C','D',1]],'start':'A','end':'D','via':'B'},'Jalur sangat murah lewat C langsung ke D tidak memenuhi syarat B. Biaya ke B minimum 2, lalu B→D menambah 3.'),
 ('kapasitas',f'Dua lintasan A ke D tidak berbagi sisi: A–B–D berkapasitas {a} dan {a+2} paket, A–C–D berkapasitas 3 dan {a+1} paket. Paket boleh dibagi ke kedua lintasan. Berapa total maksimum yang terkirim dalam satu putaran?',a+3,{'kind':'parallel_capacity','paths':[[a,a+2],[3,a+1]]},'Setiap lintasan dibatasi sisi berkapasitas terkecil. Kapasitas kedua lintasan dapat dijumlahkan karena tidak berbagi sisi.')]
 for d,p,v,c,w in hard:nq(S,5,'sulit',f'{d}-{t}',p,v,w,c)
# Simulasi dasar: status awal, batas, urutan peristiwa, dan pembaruan serentak.
for t in range(5):
 a=t+2
 cases=[
 ('henti',f'Simulasi dimulai x={a}. Selama x<{a+7}, x bertambah 2 setiap putaran. Berapa nilai x ketika berhenti?',a+8,{'kind':'while_add','start':a,'limit':a+7,'step':2},'Empat kenaikan diperlukan untuk mencapai atau melewati batas; nilai akhir boleh lebih besar dari batas.'),
 ('serentak',f'Model dua kotak mula-mula A={a}, B={a+3}. Dalam satu langkah serentak, A_baru=B_lama dan B_baru=A_lama+1. Berapa B sesudah langkah pertama?',a+1,{'kind':'add','a':a,'b':1},'Pembaruan serentak memakai A lama, bukan A yang sudah diperbarui.'),
 ('antrean',f'Antrean mula-mula berisi {a+4} orang. Dalam satu langkah, 2 orang dilayani lebih dahulu, lalu 3 orang datang. Berapa panjang antrean setelah satu langkah?',a+5,{'kind':'queue_step','initial':a+4,'served':2,'arrivals':3},'Kurangi dua orang yang sudah dilayani, kemudian tambahkan tiga kedatangan.'),
 ('saldo',f'Dalam model permainan, saldo awal {a}. Tiga peristiwa berurutan adalah tambah 5, pakai 2, tambah 1. Berapa saldo akhir?',a+4,{'kind':'sum','data':[a,5,-2,1]},'Peristiwa diproses berurutan; perubahan bersihnya +4.'),
 ('pantul',f'Penanda mulai pada posisi {a-1} di garis 0 sampai {a}. Ia bergerak satu langkah ke kanan; tepat saat menyentuh ujung, arah dibalik untuk langkah berikutnya. Berapa posisi sesudah dua langkah?',a-1,{'kind':'reflect','start':a-1,'maximum':a,'steps':2},'Langkah pertama sampai ujung a; langkah kedua kembali satu posisi ke kiri.'),
 ('nol-langkah',f'Model pertumbuhan mulai dengan {a+3} titik. Setiap langkah menggandakan titik. Pengguna memilih 0 langkah. Berapa titik yang harus ditampilkan?',a+3,{'kind':'identity','a':a+3},'Tanpa langkah, kondisi awal tetap ditampilkan; simulasi tidak boleh menjalankan satu langkah secara otomatis.')]
 for d,p,v,c,w in cases:nq(S,6,'mudah',f'{d}-{t}',p,v,w,c)
# Pertidaksamaan dan batas: semua domain dan kondisi kesamaan dinyatakan.
S='matematika-olimpiade'
for t in range(22):
 a=2+t%5;b=3+t;limit=a*(b+2)+1
 design=t%4
 if design==0:p=f'Bilangan bulat x memenuhi {a}x+1≤{limit}. Berapa nilai x terbesar?';v=b+2;c={'kind':'integer_inequality','a':a,'b':1,'op':'<=','limit':limit};w=f'Kurangi kedua ruas dengan 1 lalu bagi dengan {a}; nilai batasnya {v}, termasuk karena tandanya ≤.'
 elif design==1:p=f'{a}x−{b}<{a*(b+2)-b}. Jika x bilangan bulat, berapa nilai x terbesar?';v=b+1;c={'kind':'integer_inequality','a':a,'b':-b,'op':'<','limit':a*(b+2)-b};w='Setelah disederhanakan, x lebih kecil dari batas b+2. Karena x bulat, ambil satu di bawah batas itu.'
 elif design==2:p=f'Panjang pita {a*(b+1)+2} cm. Setiap potongan harus sepanjang {a} cm dan sisa boleh dibuang. Berapa potongan utuh paling banyak?';v=(a*(b+1)+2)//a;c={'kind':'floor','a':a*(b+1)+2,'b':a};w='Banyak potongan utuh adalah hasil bagi yang dibulatkan ke bawah; potongan tambahan tidak boleh melebihi panjang pita.'
 else:p=f'Tiket satu orang berharga {a} ribu rupiah. Dana {a*b+1} ribu rupiah dan tidak ada biaya lain. Berapa orang paling banyak yang dapat dibelikan tiket?';v=(a*b+1)//a;c={'kind':'floor','a':a*b+1,'b':a};w='Biaya a×b masih terjangkau, tetapi tiket berikutnya melampaui dana yang tersedia.'
 nq(S,7,'mudah',f'batas-awal-{t}',p,v,w,c)
for t in range(23):
 a=t+4;d=t%5
 if d==0:p=f'x dan y bilangan bulat positif dengan x+y={a+8}. Berapa nilai xy terbesar?';v=((a+8)//2)*((a+9)//2);c={'kind':'max_product','sum':a+8};w='Untuk jumlah tetap, pasangan dengan selisih paling kecil memberikan hasil kali terbesar. Dua bilangan bulat dibuat sedekat mungkin.'
 elif d==1:p=f'Bilangan bulat x memenuhi 2x≥{2*a-1} dan 3x<{3*(a+5)}. Ada berapa nilai x yang mungkin?';v=5;c={'kind':'interval_count','a':2,'b':3,'lower':2*a-1,'upper':3*(a+5)};w=f'Syarat pertama memberi x≥{a}; syarat kedua x<{a+5}. Bilangan yang diperbolehkan adalah {a} sampai {a+4}, sebanyak 5.'
 elif d==2:p=f'Dua bilangan real x,y berjumlah {2*a}. Berapa nilai minimum x²+y²?';v=2*a*a;c={'kind':'min_square_sum','sum':2*a};w='Dari (x−y)²≥0 diperoleh x²+y²≥(x+y)²/2. Batas tercapai saat x=y.'
 elif d==3:p=f'Kotak memuat {a+3} bola merah dan {a+5} bola biru. Tanpa melihat, berapa bola minimum yang harus diambil agar pasti memperoleh setidaknya {a} bola berwarna sama?';v=2*a-1;c={'kind':'pigeonhole','colors':2,'target':a};w='Sebanyak 2(a−1) masih dapat terbagi rata tanpa mencapai a. Satu pengambilan berikutnya memastikan salah satu warna mencapai a; stok kedua warna mencukupi.'
 else:p=f'Bilangan bulat tak negatif x,y memenuhi 3x+5y≤{5*a+2}. Berapa nilai y terbesar?';v=a;c={'kind':'floor','a':5*a+2,'b':5};w='Karena x≥0, 5y tidak boleh melampaui anggaran. Batas y dicapai dengan x=0, sehingga layak.'
 nq(S,7,'sedang',f'batas-gabungan-{t}',p,v,w,c)
for t in range(3):
 a=t+12
 vals=[x*y*z for x in range(1,a)for y in range(1,a-x)if(z:=a-x-y)>0];v=max(vals)
 nq(S,7,'sulit',f'tiga-faktor-{t}',f'Bilangan bulat positif x,y,z memenuhi x+y+z={a}. Berapa nilai terbesar xyz?',v,'Jika dua anggota berbeda sedikitnya 2, memindahkan satu dari yang besar ke yang kecil menaikkan hasil kali pasangan tanpa mengubah jumlah. Maka maksimum tercapai ketika ketiganya berbeda paling banyak 1.',{'kind':'triple_product','sum':a})
# Tekanan: model fluida diam, massa jenis dan g diberikan, tidak menugaskan tindakan berbahaya.
S='sains-olimpiade-ipa'
for t in range(5):
 a=t+2;rho=800+50*t;h=F(a,10)
 easy=[
 ('permukaan',f'Gaya tegak lurus {20*a} N menekan bidang seluas 0,02 m². Berapa tekanannya?',1000*a,{'kind':'pressure','force':20*a,'area':'1/50'},'Tekanan adalah gaya tegak lurus dibagi luas bidang kontak; luas sudah dalam m².','Pa'),
 ('hidrostatik',f'Cairan diam bermassa jenis {rho} kg/m³. Pada kedalaman {h} m dari permukaan, berapa tekanan akibat cairan saja? Gunakan g=10 m/s².',rho*10*h,{'kind':'hydrostatic','rho':rho,'g':10,'h':str(h)},'Tekanan ukur akibat kolom cairan adalah ρgh; tekanan udara tidak ditambahkan karena yang ditanya cairan saja.','Pa'),
 ('gaya',f'Tekanan merata {200*a} Pa bekerja tegak lurus pada permukaan 0,03 m². Berapa besar gayanya?',6*a,{'kind':'pressure_force','pressure':200*a,'area':'3/100'},'Dari P=F/A diperoleh F=P×A.','N'),
 ('luas',f'Gaya {30*a} N menghasilkan tekanan {1000*a} Pa. Berapa luas bidang tekan?',F(3,100),{'kind':'pressure_area','force':30*a,'pressure':1000*a},'Luas diperoleh dari F/P; faktor a saling menghilangkan.','m²'),
 ('kedalaman',f'Air bermassa jenis 1000 kg/m³, g=10 m/s². Tekanan ukur pada sensor {1000*a} Pa. Berapa kedalaman sensor dari permukaan air?',F(a,10),{'kind':'depth','pressure':1000*a,'rho':1000,'g':10},'Susun ulang P=ρgh menjadi h=P/(ρg); tekanan yang diberikan adalah tekanan ukur.','m'),
 ('beda-tekanan',f'Dua titik di air diam selisih kedalamannya {a} m. Dengan ρ=1000 kg/m³ dan g=10 m/s², berapa selisih tekanan kedua titik?',10000*a,{'kind':'hydrostatic','rho':1000,'g':10,'h':str(a)},'Selisih tekanan hanya dipengaruhi beda kedalaman dalam fluida yang sama.','Pa')]
 for d,p,v,c,w,u in easy:nq(S,3,'mudah',f'{d}-{t}',p,v,w,c,u)
 medium=[
 ('pascal',f'Model hidraulik ideal mempunyai luas piston kecil {a} cm² dan besar {5*a} cm². Gaya masuk 12 N. Abaikan beda ketinggian dan gesekan. Berapa gaya keluar?',60,{'kind':'hydraulic','force':12,'small':a,'large':5*a},'Tekanan yang diteruskan sama, sehingga gaya keluar berbanding lurus dengan luas piston.','N'),
 ('apung',f'Benda tercelup seluruhnya dalam cairan bermassa jenis {rho} kg/m³ dan memindahkan volume 0,002 m³. Gunakan g=10 m/s². Berapa gaya apungnya?',F(rho,50),{'kind':'buoyancy','rho':rho,'g':10,'volume':'1/500'},'Gaya apung sama dengan berat cairan yang dipindahkan, yaitu ρgV.','N'),
 ('absolut',f'Tekanan udara di permukaan cairan 100000 Pa. Cairan bermassa jenis {rho} kg/m³; sensor berada {a} m di bawah permukaan. Berapa tekanan absolutnya jika g=10 m/s²?',100000+rho*10*a,{'kind':'absolute_pressure','surface':100000,'rho':rho,'g':10,'h':a},'Tekanan absolut menjumlahkan tekanan permukaan dan tekanan hidrostatik.','Pa'),
 ('ubah-luas',f'Balok menekan meja dengan gaya tetap {40*a} N. Bidang kontak diubah dari 0,04 m² menjadi 0,01 m². Berapa kenaikan tekanan pada meja?',3000*a,{'kind':'pressure_difference','force':40*a,'area1':'1/25','area2':'1/100'},'Hitung F/A untuk tiap posisi lalu kurangkan tekanan akhir dengan tekanan awal.','Pa'),
 ('timbang-dalam-air',f'Berat benda di udara {15*a} N. Saat seluruhnya tercelup air, gaya apung {3*a} N. Dalam model setimbang, berapa bacaan neraca pegas?',12*a,{'kind':'sub','a':15*a,'b':3*a},'Neraca menahan bagian berat yang tidak ditopang gaya apung: T=W−F_apung.','N'),
 ('dua-cairan',f'Kolom cairan X bermassa jenis 800 kg/m³ setinggi {a} m memberi tekanan ukur yang sama dengan kolom air 1000 kg/m³. Berapa tinggi kolom air? Kedua permukaan mendapat tekanan udara sama.',F(4*a,5),{'kind':'equal_columns','rho1':800,'h1':a,'rho2':1000},'Samakan ρ₁gh₁ dan ρ₂gh₂. Faktor g dan tekanan udara permukaan saling menghilangkan.','m')]
 for d,p,v,c,w,u in medium:nq(S,3,'sedang',f'{d}-{t}',p,v,w,c,u)
 hard=[
 ('berlapis',f'Bejana terbuka memuat minyak 800 kg/m³ setebal {F(a,10)} m di atas air 1000 kg/m³ setebal 0,3 m. Sensor berada di dasar. Dengan g=10 m/s², berapa tekanan ukur dasar?',800*a+3000,{'kind':'layer_pressure','layers':[[800,str(F(a,10))],[1000,'3/10']],'g':10},'Tekanan dari tiap lapisan dijumlahkan: ρ_minyak gh_minyak + ρ_air gh_air. Yang ditanya tekanan ukur, tanpa tekanan atmosfer.','Pa'),
 ('piston-beda-tinggi',f'Dalam model fluida hidraulik diam, piston kecil berada {F(a,10)} m lebih tinggi daripada piston besar. Tekanan tepat di bawah piston kecil 2000 Pa, massa jenis fluida 1000 kg/m³, g=10 m/s². Luas piston besar 0,02 m². Berapa gaya fluida pada piston besar relatif terhadap tekanan udara luar yang sama?',40+20*a,{'kind':'lower_piston_force','pressure':2000,'rho':1000,'g':10,'h':str(F(a,10)),'area':'1/50'},'Piston yang lebih rendah menerima tekanan ukur 2000+ρgh. Kalikan dengan luas piston besar untuk gaya bersih relatif udara luar.','N'),
 ('apung-pecahan',f'Balok homogen bermassa jenis {400+50*t} kg/m³ terapung setimbang di air 1000 kg/m³. Volume balok 0,02 m³. Berapa volume bagian yang tercelup?',F(400+50*t,50000),{'kind':'floating_volume','bodyrho':400+50*t,'fluidrho':1000,'volume':'1/50'},'Saat terapung, berat balok sama dengan berat air yang dipindahkan; V_celup=ρ_balok V_balok/ρ_air.','m³'),
 ('benda-ditahan',f'Benda bervolume 0,003 m³ bermassa {a} kg ditahan seluruhnya dalam air 1000 kg/m³. Gunakan g=10 m/s². Berapa besar gaya penahan yang diperlukan agar setimbang? Nyatakan besar gaya, tanpa arah.',abs(10*a-30),{'kind':'held_submerged','mass':a,'volume':'3/1000','rho':1000,'g':10},'Gaya apung 30 N. Besar gaya penahan adalah selisih mutlak berat dan gaya apung; arahnya mengikuti gaya yang perlu diseimbangkan.','N'),
 ('volume-hidraulik',f'Piston kecil ideal berluas {a} cm² bergerak turun 12 cm. Piston besar berluas {4*a} cm². Fluida tak termampatkan, tanpa kebocoran. Berapa perpindahan naik piston besar?',3,{'kind':'hydraulic_distance','small':a,'large':4*a,'distance':12},'Volume perpindahan sama: A_kecil×12=A_besar×s. Rasio luas 1:4 membuat perpindahan 3 cm.','cm'),
 ('massa-tambahan',f'Rakit model bervolume maksimum terendam 0,02 m³ bermassa {a} kg. Rakit mengapung di air 1000 kg/m³. Berapa massa tambahan maksimum sebelum seluruh volume tepat tercelup? Abaikan volume muatan.',20-a,{'kind':'raft_load','rho':1000,'volume':'1/50','mass':a},'Batas massa total adalah ρ_air×V=20 kg. Kurangi massa rakit; g hilang dari keseimbangan.','kg'),
 ('kedalaman-dari-selisih',f'Tekanan absolut sensor P adalah {110000+1000*a} Pa dan Q 100000 Pa dalam air diam yang sama. Dengan ρ=1000 kg/m³ dan g=10 m/s², berapa selisih kedalaman P dan Q?',1+F(a,10),{'kind':'depth_difference','p1':110000+1000*a,'p2':100000,'rho':1000,'g':10},'Tekanan permukaan yang sama hilang saat dua tekanan dikurangkan; beda kedalaman adalah ΔP/(ρg).','m'),
 ('massa-jenis-pengukuran',f'Benda beratnya 20 N di udara dan {10+t} N saat tercelup penuh dalam cairan 1000 kg/m³. Abaikan gaya apung udara. Berapa massa jenis benda?',F(20000,10-t),{'kind':'density_from_weights','airweight':20,'subweight':10+t,'fluidrho':1000},'Volume diperoleh dari selisih berat (gaya apung). Karena massa=W/g, ρ_benda=ρ_cairan×W/(W−W_tercelup).','kg/m³')]
 for d,p,v,c,w,u in hard:nq(S,3,'sulit',f'{d}-{t}',p,v,w,c,u)
# Gelombang; jumlah tambahan mudah16 sedang20.
for t in range(4):
 a=t+2
 for d,p,v,w,c,u in [
 ('frekuensi',f'Dalam rekaman percobaan, bandul membuat {5*a} getaran penuh selama 5 s. Berapa frekuensinya?',a,'Frekuensi menyatakan jumlah getaran penuh tiap sekon, yaitu N/t.',{'kind':'division','a':5*a,'b':5},'Hz'),
 ('periode',f'Benda bergetar {4*a} kali dalam {2*a} s. Berapa periodenya?',F(1,2),'Periode ialah waktu untuk satu getaran penuh: t/N.',{'kind':'division','a':2*a,'b':4*a},'s'),
 ('panjang-gelombang',f'Jarak antara dua puncak berturutan pada model gelombang adalah {a} m. Berapa panjang gelombangnya?',a,'Satu panjang gelombang diukur antara dua titik sefase terdekat, misalnya puncak berturutan.',{'kind':'identity','a':a},'m'),
 ('cermin',f'Benda diletakkan {a} cm di depan cermin datar. Berapa jarak bayangan dari cermin?',a,'Cermin datar membentuk bayangan sejauh jarak benda, pada sisi belakang cermin.',{'kind':'identity','a':a},'cm')]:nq(S,4,'mudah',f'{d}-{t}',p,v,w,c,u)
 for d,p,v,w,c,u in [
 ('cepat-rambat',f'Gelombang berfrekuensi {a} Hz mempunyai panjang gelombang 3 m. Berapa cepat rambatnya?',3*a,'Gunakan v=fλ; satuan Hz×m setara m/s.',{'kind':'mul','a':a,'b':3},'m/s'),
 ('gema',f'Pulsa bunyi kembali sebagai gema setelah {F(a,10)} s. Cepat bunyi dalam model 340 m/s. Berapa jarak pemancar ke dinding?',17*a,'Waktu gema mencakup perjalanan pergi dan pulang; jarak ke dinding adalah vt/2.',{'kind':'echo','speed':340,'time':str(F(a,10))},'m'),
 ('dua-cermin',f'Jarak benda ke cermin datar semula {a+5} cm. Benda digeser 2 cm mendekati cermin. Berapa jarak benda dengan bayangannya sekarang?',2*(a+3),'Jarak baru benda ke cermin adalah a+3; bayangan sama jauh di belakang, sehingga jarak keduanya dua kali itu.',{'kind':'mul','a':2,'b':a+3},'cm'),
 ('periode-f',f'Sumber gelombang memiliki periode {F(1,a)} s dan panjang gelombang 2 m. Berapa cepat rambat gelombang?',2*a,'Frekuensi adalah kebalikan periode. Maka v=λ/T, bukan λ×T.',{'kind':'division','a':2,'b':str(F(1,a))},'m/s'),
 ('pantul-sudut',f'Sinar datang membentuk sudut {20+5*a}° terhadap permukaan cermin datar. Berapa sudut pantul terhadap garis normal?',70-5*a,'Sudut datang terhadap normal adalah 90° dikurangi sudut terhadap permukaan. Sudut pantul sama dengan sudut datang.',{'kind':'sub','a':90,'b':20+5*a},'°')]:nq(S,4,'sedang',f'{d}-{t}',p,v,w,c,u)
if __name__=='__main__':finish(__file__)
