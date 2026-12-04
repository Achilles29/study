"""Manual editorial keys: concise wording without altering the intended meaning."""
from pathlib import Path
HERE=Path(__file__).resolve().parent
assert not any(list((HERE.parents[1]/'docs/kurikulum/kelas-06-sd/bank-soal'/s).glob('*/import-receipt.json'))for s in ['seni-musik','seni-rupa','seni-tari']),'Published authoring frozen'
def keys(s,n,t):
 p=HERE/f'{s}-{n:02}.txt';lines=p.read_text().splitlines();values=[v.strip()for v in t.strip().splitlines()];assert len(values)==40,(s,n,len(values));j=0
 for i,l in enumerate(lines):
  if l.startswith('h|'):
   a=l.split('|');a[2]=values[j];assert len(set(a[2:6]))==4;(j:=j+1);lines[i]='|'.join(a)
 assert j==40;p.write_text('\n'.join(lines)+'\n')
keys('seni-musik',1,'''
urutan nada sama, pola durasi berbeda
pindahkan satu ketukan mi ke do
letak nada panjang tetap berbeda
menepuk pola durasi dengan tempo tetap
irama kedua versi berbeda
petak kelima dan keenam
satu do ditahan versus dua do terpisah
empat ketukan
diam hilang, panjang kartu tetap
lanjutkan do tanpa serangan baru
pola naik-turun sama, titik awal berbeda
nama nada yang dilalui berbeda
akhirnya tidak kembali ke do
re–mi–fa–mi–re
urutan nada dengan panah arah
 do–mi–re–do, tiap nada satu ketukan
panjang tepat, akhir belum do
akhir masih re meskipun lebih lama
cek pola awal, durasi dan akhir
semua frasa wajib mengikuti latihan ini
ada diam tambahan sebelum do
sambungan pembuka4 menuju hitungan1
tetap pada hitungan1
hitungan berlanjut dengan pembuka pada4
letak masuk do terhadap pengiring
bunyi bergiliran pada setiap ketukan
bunyi bertumpuk dan ada sela kosong
hubungan waktu baru diuji saat digabung
jaga hitungan dan letak masuk Q
diam memberi ruang bagi bagian lain
A dan B
perubahan durasi dengan urutan nada tetap
semuanya empat ketukan
tempo, dinamika dan warna bunyi
tinggi nada berbeda dari tempo
nada kedua pada frasa kedua
mi langsung ke do, lalu do diulang
jumlah serta durasi nada masih sama
latih mi–re–do lalu sambungkan
re terdengar di antara mi dan do
''')
keys('seni-musik',2,'''
kekuatan bunyi, dengan tempo tetap
bunyi menguat, ketukan tetap
latih dua kendali terpisah lalu gabungkan
dinamika dapat berubah tanpa tempo
ketukan merapat, dinamika belum menguat
lambatkan akhir A, pulihkan saat B
kembali ke tempo awal
tanda masuk B dengan tempo awal
waktu antarketukan membesar
tempo pulih, dinamika tetap lembut
A bertahap, B menekankan satu bunyi
lembut–kuat–lembut
aksen tunggal berubah menjadi peningkatan
catat kekuatan tiga bunyi berurutan
tempo, tinggi nada dan durasi
ganti dinamika tepat pada batas
pilihan harus mendukung rancangan
batas bagian serta kekuatan relatif
dinamika berubah, tempo dapat tetap
rekam sambungan kedua bagian
atur keseimbangan menurut peran
lembut dapat mempunyai fungsi penting
uji gabungan dari posisi pendengar
jarak sumber terhadap mikrofon
lembutkan pengiring pembuka lalu uji
Q dan R
dinamika berbeda, tempo sama
tempo serta dinamika berubah bersama
telaah perbedaan pada kondisi uji
instrumen, nada dan pola durasi
gerak persiapan berbeda dari perubahan
masih lembut
tandai batas serta hitungan perubahan
kompak tetapi letak perubahan belum tepat
sudah serempak; kuat mulai birama ketiga
lembutkan dengan tempo serta akhir tetap
kekuatan berbeda dari durasi
tahan empat ketukan sambil melembut
hubungan pelembutan dengan saat akhir
latih waktu dahulu, lalu dinamika
''')
keys('seni-musik',3,'''
Sari–Bima–Raka–Bima
mi penutup urutan
pergiliran pemain membentuk melodi
periksa teknik dan kondisi bersama guru
hanya perangkat latihan yang dijelaskan
pelajari sistem penyetelan dahulu
kontur, irama serta penyajian teramati
adaptasi dengan penyetelan sekolah
ada penjelasan lain selain kerusakan
acuan nada serta penggunaannya
tanda akhir mendahului selesainya gerak
atur penanda baru dan sebut inspirasi
hubungan tanda pemain dan respons penari
fungsi bunyi juga perlu dipahami
fungsi pada konteks lain belum dipastikan
variasi pembuka pada dua contoh
susunan bagian awal
alasan pembuka pada penampilan ini
sebut versi, sumber serta perbedaan
pembuka baru pada aransemen kelas
jawaban bertumpuk sebelum gilirannya
latih akhir panggilan dan masuk jawaban
menjaga kata serta letak suku kata
artinya masih perlu dikonfirmasi
jawaban masuk sesudah panggilan
sumber getar serta tekniknya berbeda
nama serta asal tepat instrumen
warna bunyi
teknik mengikuti struktur alat
bandingkan bunyi, teknik serta label
jangkauan tinggi melodi
kenyamanan seluruh pola setelah dipindah
adaptasi dapat diakui dan disesuaikan
lagu daerah dengan penyesuaian tinggi
tinjau tinggi atau pembagian bagian
kesamaan negara menutupi keragaman
sebut kesamaan yang sungguh teramati
pengamatan dapat ditelusuri versinya
kenali pola, timbre dan peran bunyi
contoh serta konteks menjelaskan keragaman
''')
keys('seni-musik',4,'''
latih re–sol lalu sambungkan
sambungan sebelum-sesudah belum diuji
ketepatan berulang dengan tempo terjaga
setelah cukup stabil dan terkendali
lancar terpisah, tersendat saat disambung
napas pada batas dengan kata utuh
baca frasa lalu nyanyikan bertahap
ucapan serta kesinambungan frasa
berhenti dan meminta arahan
nada benar, frasa belum tentu baik
cocokkan setiap ulangan dengan acuan
acuan tetap perlu didengar serta diikuti
akhir motif makin mendahului acuan
nada baik, tempo perlu dilatih
coba bersama pengiring pada acuan sama
pastikan pelafalan lalu latih dalam ritme
koordinasikan dua tuntutan bertahap
kejelasan suku kata dengan ketukan tetap
klarifikasi perbedaan pelafalan
jelas lambat, akan diuji dalam frasa
perbaiki posisi serta pembagian napas
letak putus pada frasa pembanding
mengendalikan perbedaan tugas
hentikan paksaan dan minta penyesuaian
perawatan, posisi dan napas mendukung
satu sasaran dulu, gabungkan bertahap
ritme sederhana dan tempo terkendali
setelah sasaran awal cukup stabil
bagian, kesalahan, koreksi dan hasil
capaian tiap aspek dapat berbeda
bagian awal tidak terekam
rekam sebelum persiapan dengan acuan
tempo berbeda memengaruhi pembandingan
perhatian dapat difokuskan saat mendengar
awal perlu direkam ulang
periksa teknik sebelum menambah durasi
perlambat, koreksi gerak dan beri jeda
bunyi tepat serta gerak terkendali
minta penyesuaian pada guru
selesai lagu, teknik cepat perlu koreksi
''')
keys('seni-musik',5,'''
P, dengan iringan pada1 dan3
instrumen, dengan nada serta durasi tetap
pengiring memiliki pola serta fungsi sendiri
tata kepadatan atau kekuatan pengiring
melodi utuh, iringan pada tempatnya
pola pengiring yang berulang
acuan pola tetap hilang
melodi dapat berubah di atas pola tetap
dengarkan dua frasa dengan pengiring
dinamika lebih lembut, pola tetap
kontras sebelum penutup bersama
hitung diam dan ikuti tanda masuk
penyatuan pada nada do
akhir B–jeda–penutup bersama
giliran, lama diam dan tempat penutup
awal pianika; tengah tambah tepuk; akhir tipis
dinamika berbeda dari jumlah lapisan
kekuatan serta kepadatan tepuk
peran lonceng terhadap tekstur akhir
urutan masuk dan keluar tiap lapisan
P, mengisi ruang longgar melodi
akhir isian sebelum melodi kembali
sesuaikan panjang isian
ruang kosong menonjolkan bagian lain
pilih isian menurut kebutuhan melodi
motif kembali, dinamika berbeda
A kembali lebih lembut setelah B
hubungan materi dengan label bentuk
tunjukkan motif yang kembali
motif A tetap, bunyi lebih lembut
nada masih harus ditahan dua ketukan
melodi terdengar sendiri sebelum akhir
melodi1–4; pengiring bunyi1–2, diam3–4
ulang nada akhir dengan hitungan
melodi terdengar pada3–4, lalu lepas
asal melodi tetap perlu diakui
pisahkan asal melodi dan penataan
peran, pola pengiring serta susunan masuk
tulis yang terverifikasi, tanpa nama rekaan
kreativitas disertai penjelasan asal
''')
keys('seni-musik',6,'''
hitung empat ketukan awal melodi
saat melodi mulai setelah persiapan
memperjelas saat masuk yang sama
latih sambungan persiapan hingga masuk
melodi sendiri, kemudian pengiring masuk
lepas A tepat pada batas B
napas bukan acuan yang disepakati
akhir A dan awal B dengan ketukan
kesinambungan ketukan pendukung
batas A/B jelas, pengiring berlanjut
P/Q bergiliran, R menahan
bunyi panjang menjadi serangan berulang
agar durasi serta lepas tetap tepat
periksa giliran dan kesinambungan R
atur kekuatan atau timbre R
makna simbol belum diterapkan sama
baca legenda lalu uji pola
peralihan bunyi-diam dalam hitungan
diam tepat tanpa menggeser ketukan
arti dapat berbeda pada sistem lain
mulai dari awal pola pada giliran B
mereka berada pada tahap berbeda
hitung bersama dan tandai masuk B
selesaikan B tanpa mengejar akhir A
pola benar, selisih dua ketukan terjaga
tata posisi serta kekuatan bunyi
perlu selaras dengan bagian lain
sambungan menuju penutup
tanda visual yang disepakati
penutup tepat setelah acuan jelas
jaga ketukan, sederhanakan isian
bagian berubah serta tanda yang tetap
unsur pokok masih dipertahankan
uji versi sederhana secara utuh
versi dengan pengiring disederhanakan
selaraskan suara dan tanda tangan
cara menerima tanda dapat berbeda
uji tanda dahulu, lalu bunyi
arti serta waktu tanda pemimpin baru
acuan jelas, selaras dan terjangkau
''')
keys('seni-musik',7,'''
beri ruang bagi tanda musikal
ucapan–perkusi–masuk lagu
terlihat dan dipahami pemain terkait
konteks panggung menambah koordinasi
masuk tepat setelah tanda yang jelas
tata ruang, pelafalan dan dukungan suara
kejelasan kata serta hubungan melodi
alat aktif belum menjamin bunyi jelas
latih dua kata dalam dinamika nyaman
petugas atau pendamping yang kompeten
akhir A–jeda–tanda masuk B
menunggu akhir serta tanda masuk
ikuti pengaturan dan tanda bersama
A selesai, B mulai bersama setelah jeda
menguji hubungan serta kesiapan antarkarya
perubahan jarak dan dinamika
uji pada posisi serta dinamika pentas
volume bukan ukuran ketepatan nada
jaga posisi dan minta bantuan petugas
kejelasan melodi serta keseimbangan
jaga waktu, kembali di frasa bertanda
posisi frasa menjadi tidak sesuai
menjaga acuan pemulihan
lirik serta sambungan masuk ulang
nilai lupa dan pemulihan terpisah
ruang aman, bunyi dan tanda terjangkau
akses tanda serta keseimbangan baru
ruang serta posisi sumber berubah
awal, pergantian peran dan akhir
sepakati, coba dan jaga fungsi peran
periksa cakupan izin serta dokumentasi
asal melodi serta kontribusi aransemen
evaluasi internal sesuai izin sekolah
mutu artistik berbeda dari persetujuan
bahas penggunaan sejak persiapan
fokus sampai lepas, lalu pindahkan alat
diam serta gerak sesudah akhir
akhir penyajian juga perlu dijaga
rekaman akhir tanpa gangguan
nada tepat; jaga fokus sampai selesai
''')
keys('seni-musik',8,'''
tugas dan tempo berubah sekaligus
materi lengkap pada tempo sebanding
hasil bagian yang benar-benar dimainkan
cuplikan belum mewakili keseluruhan
uji kemajuan pada tugas sebanding
nada tepat; akhir tempo dan kata direvisi
latih akhir dan dua kata sasaran
capaian nada perlu dipertahankan
uji aspek sama dengan kriteria semula
nada tepat; jaga akhir dan dua kata
tujuan kejelasan melodi pembuka
catat preferensi sebagai tanggapan
tata pengiring khusus pembuka
kejelasan melodi di atas pengiring
bedakan preferensi dan tujuan musikal
latih masuk dua pemain setelah jeda
unsur serta lokasinya belum disebut
jeda menuju masuk dengan acuan
ketepatan nada setelah masuk
dua pemain masuk selaras
pengaruh tiap perubahan secara terpisah
uji faktor bergantian pada kondisi tetap
versi gabungan lebih rapi pada uji
masuk, ketukan serta keseimbangan
agar keputusan dapat dipahami kembali
bukti sebelum-sesudah dan alasan
acuan perubahan serta alasan
tandai tanggal belum pasti
isian dipendekkan demi masuk melodi
hasil akhir belum menjelaskan seluruh proses
uji dua versi menurut kejelasan lirik
lirik, posisi dengar dan tempo
cari keseimbangan, bukan dua ekstrem
pilihan didukung uji kata dan pola
hargai pengusul serta jelaskan alasan
kontras dua bagian dengan tempo tetap
latih dan dengar kontras bagian
rekaman pembanding dua bagian
catat kemajuan dinamika dan kendala tempo
sasaran dipilih, diuji dan ditinjau
''')
keys('seni-rupa',1,'''
kurangi pesaing merah dan beri ruang
merah lain bersaing di sekitarnya
apakah perhatian terarah pada buah
arah perhatian dalam komposisi
hubungan warna, ukuran dan ruang
uji kelompok bidang kecil di kanan
ukuran, nilai dan letak juga berpengaruh
apakah kanan kini terlalu dominan
hubungannya tetap ditata dengan sengaja
sketsa alternatif dan alasan susunan
arah serta karakter garis
warna dan bidang utama
makna bergantung konteks gambar
telusuri hubungan aliran garis
atur sambungan serta jarak lengkung
tekstur nyata versus kesan visual
rasa permukaan saat diraba
kembangkan titik dan arsiran
pasir nyata versus gambar permukaan
efek serupa melalui teknik berbeda
pulihkan urutan pergantian motif
ulang bentuk dan pergantian teratur
fungsi penanda pusat pada tujuan baru
ukuran, warna dan jarak
variasi perlu berhubungan tujuan
ruang terang antar cabang
ruang memperjelas batas bentuk
kejelasan celah dan sambungan cabang
uji keterbacaan cabang dari jarak pakai
ruang sekitar ikut membentuk komposisi
tambah kontras nilai serta penanda
warna berbeda belum tentu beda nilai
petunjuk kategori selain warna
uji warna dan hitam-putih ukuran akhir
beda warna pasti cukup kontras
ciri tetap, arah daun bervariasi
hubungan variasi dengan kesatuan seri
lihat berdampingan serta sebut ciri
beberapa unsur dapat membentuk kesatuan
jelaskan unsur tetap dan berubah
''')
keys('seni-rupa',2,'''
ukuran tampak dan tumpang tindih sesuai
ukuran nyata tiang jauh pasti lebih kecil
hubungan tertutup tidak lagi konsisten
sama tinggi, berbeda ukuran tampak
cek ukuran relatif dan ketertutupan
satukan acuan garis kedalaman
lebar nyata tidak harus menyempit
hubungan garis dengan acuan baru
titik merupakan acuan konstruksi gambar
garis mata serta arah kedalaman
sudut pandang berbeda
posisi pengamat masing-masing
di kanan menurut pandangan Ana
informasi sisinya berbeda
nilai menurut acuan pandang
hapus garis yang tersembunyi buku
sebagian mangkuk masih terlihat
tandai batas tampak dan urutan ruang
ketertutupan berubah, bukan ukuran
sesuaikan garis dengan bagian tampak
arah bayangan jatuh
permukaan objek versus bidang penerima
amati ulang cahaya serta bayangan
menguji konsistensi terhadap acuan
semua benda selalu berbayang ke kanan
foto depan dan denah saling melengkapi
letak pada bidang lantai
B terhalang dari arah kamera
mencegah pertukaran acuan pandangan
cek konsistensi posisi antaracuan
pandangan berubah, objek tetap
urutan serta posisi pengamatan
bagian botol yang kini terbuka
ukuran tampak bukan pengukuran nyata
hubungkan perubahan tampak dan posisi
ketegasan serta kontras sesuai acuan
kabut dan jarak memengaruhi tampilan
letak serta ukuran bentuk
tumpang tindih dan ukuran relatif
sesuaikan nilai dengan kondisi pandang
''')
keys('seni-rupa',3,'''
perintang berbeda dari cetak langsung
kemiripan hasil tidak memastikan proses
simulasi krayon–cat air dengan arahan
percobaan perintang pada kertas
hargai teknik serta konteks keduanya
dua lapisan dipotong saat terlipat
tambah variasi setelah dibuka
kesamaan teknik bukan seluruh budaya
bentuk, ruang potong dan simetri
lipatan, potongan dan perubahan
adaptasi bentuk dengan sumber disebut
periksa konteks serta penjelasan sumber
hasil adaptasi berbeda dari sumber
cara mempelajari dan menjelaskan asal
bedakan pengamatan, adaptasi dan batas
saling silang versus tempelan
telusuri lintasan atas-bawah pita
kesesuaian silang serta susunannya
asal memerlukan sumber lain
model silang dan tempelan
wadah ruang versus kartu datar
pola disusun menurut bidang baru
tinjau skala serta susunan tepi
fungsi adat kartu pasti sama
hubungkan bentuk, fungsi dan asal
prinsip serupa, konteks belum sama
bahan, langkah dan penggunaan
kemiripan bukan bukti sejarah penyalinan
jelaskan ciri serta konteks terverifikasi
fakta teknik disesuaikan untuk SD
hubungan bagian khas burung
kejelasan hubungan bagian dengan gagasan
gambar sudah diolah, bukan foto
cara stilisasi tanpa menyamakan makna
sketsa, penyederhanaan dan alasannya
utamakan sumber yang dapat ditelusuri
ciri visual tanpa klaim asal rekaan
petunjuk proses selain motif
semua motif sama pasti sama penggunaan
kepekaan visual dan ketepatan konteks
''')
keys('seni-rupa',4,'''
perjelas hierarki pesan dan tindakan
hiasan dapat mengalihkan perhatian
uji tindakan yang dipahami pembaca
kejelasan tindakan membawa botol
dukung urutan baca dan tindakan
waktu pada bidang tenang dan kontras
isi benar belum tentu terbaca
uji jam pada ukuran dan jarak pakai
kontras mungkin tetap kurang
waktu pada bidang polos yang kontras
utamakan pesan sesuai jarak baca
rincian pendukung yang tetap terakses
kondisi membaca koridor berbeda
uji cetakan pada posisi koridor
hierarki mengikuti pembaca dan tempat
tambah nama serta ikon berbeda
konsistensi arti serta contoh
isi kategori masih keliru
uji pengelompokan contoh oleh pengguna
akses dan kebenaran isi bersama
teks pada ruang tanpa pesaing detail
pembagian ruang mendukung keduanya
kontras serta urutan baca
jangan hilangkan konteks penting foto
ruang kosong dapat memperjelas hubungan
samakan lokasi menurut keputusan baru
isi berbeda meski tampilan mirip
panah dan peta yang merujuk lokasi
penanda versi yang jelas
cek isi serta kesetaraan versi
jaga hierarki P, perbaiki rincian
P pasti terbaik bagi semua kondisi
hierarki membantu urutan informasi
uji tindakan dan rincian kembali
P membantu, rincian perlu revisi
bedakan ilustrasi dan data acara
diagram peran harus akurat
visual dapat memberi kesan keliru
uji pembedaan ilustrasi dan data
jelaskan fungsi simbol bagi pembaca
''')
keys('seni-rupa',5,'''
P untuk kabut, uji Q untuk daun
keadaan lapisan serta penyebaran
kertas, campuran dan sapuan
tepi lebih lembut pada kondisi uji
permukaan, kelembapan dan hasil tepi
periksa keutuhan garis krayon
teknik memengaruhi hasil bahan
media serta tahapannya berbeda
uji garis dan sapuan pada sampel
hubungan bahan, permukaan dan teknik
jaga posisi kertas
kesan visual tekstur
kurangi tekanan atau sesuaikan kertas
sifat kertas memengaruhi jejak
jejak ganda terjadi setelah bergeser
lapisan tipis Q, lalu uji ulang
cap dan kertas sama
catat media baru dan uji detail
tekan dan angkat tanpa geser
cat, permukaan serta gerak cap
waktu dan penanganan belum sama
samakan bahan serta waktu tunggu
jaga susunan pada alas yang sesuai
cairan, kertas dan pengeringan
Q diangkat sebelum kering
uji lapisan yang tembus sesuai tujuan
daya tembus terhadap bidang bawah
tinjau jumlah serta ketebalan lapisan
acuan bahan dan efek tumpukan
sifat bahan serta penumpukan
sesuaikan bahan dan dukungan bentuk
mengetahui respons terhadap lipatan
cara sambungan serta bidang pertemuan
tekstur dan gagasan visual
hubungkan sifat, fungsi dan efek
kesan volume versus susunan nyata
visual serta sifat permukaannya
uji skala, kontras dan cetak
kolase serta olahan foto karya sendiri
media baru mengubah pengalaman bahan
''')
keys('seni-rupa',6,'''
tata alas serta hubungan penopang
arah lain serta penopang belum diuji
model badan dan kondisi meja
tinjau bentuk alas serta siluet
gabungkan uji bentuk dan penopang
penguat serta sambungan rangka
penyebab teramati pada sambungan
struktur, bentuk dan urutan rakit
ubah penguat dan uji ulang
sketsa sambungan serta hasil uji
dua pandangan berlabel
representasi datar versus ruang nyata
bagian dalam tertutup dari depan
pandangan yang menunjukkan gagang
foto depan membuktikan belakang tak ada
atur lidah tanpa menghalangi tutup
bidang rekat mengganggu bukaan
uji buka-tutup setelah cukup kering
tandai lipat, sambungan dan ruang bebas
uji pola sebagai benda berfungsi
bidang, relief dan model bebas
relief terkait bidang latarnya
sudut lihat serta cahaya
mutu pasti dari banyaknya bahan
setiap dimensi memberi pengalaman berbeda
tata hiasan agar tingkat terbaca
keterbacaan bentuk juga sasaran
sudut yang relevan bagi penonton
proporsi, sambungan dan keseluruhan
pertahankan penopang, perbaiki penutup
bentuk luar serupa, konstruksi berbeda
permukaan menutup informasi dalam
foto proses atau potongan rancangan
titik gantung serta penguat sesuai
tampilan belum mewakili seluruh sifat
siapkan sisi sesuai cara melihat
satu foto mempunyai cakupan terbatas
stabilitas serta sambungan
jelaskan tujuan baru dan uji kelayakan
cara pamer menentukan kesiapan sisi
''')
keys('seni-rupa',7,'''
A/B dengan catatan kejelasan bentuk
pilihan ruang B diterapkan pada C
bukti alternatif serta perubahan
alasan serta pilihan sebelumnya
ruang ditambah dan hasil diuji
nilai bertahap mendukung kesan bulat
dua sampel serta keterangan teknik
sebut media sebagai batas uji
menjelaskan alternatif dan efek lain
pilih teknik menurut efek tujuan
urutkan ciri tahap, tandai tanggal belum pasti
nama belum menjamin isi tahap
penopang sebelum lapisan penutup
identitas serta tahap yang konsisten
hubungkan isi, tahap dan kepastian
dua perubahan belum dipisahkan
versi antara dengan uji terarah
satu perubahan pasti penyebab seluruh hasil
laporkan hasil dua perubahan bersama
uji peran tiap perubahan
kredit tiap pembuat dan penyusun
catatan peran serta bukti tahap
kredit bersama sesuai proses
peran penyusun diakui tersendiri
catat keputusan, asal dan peran
kurangi foto berulang, tambah uji bahan
banyak bukti dari tahap yang sama
sifat, hasil dan kaitan gagasan
jelaskan keterbatasan bukti yang ada
pilih bukti relevan bagi tujuan
uji hubungan hiasan dan penekanan
versi sebanding dan uji perhatian
jelaskan perubahan tujuan dan alasannya
kesukaan perlu dihubungkan fungsi
hiasan disukai, pengaruh belum diuji
bedakan jenis masukan dan relevansinya
kurangi kontras latar demi objek
versi serta alasan menerima hasil
hargai dan jelaskan keputusan
bukti mengarahkan percobaan selanjutnya
''')
keys('seni-rupa',8,'''
hubungkan tahap serta alasan karya
penanda serta penjelasan keputusan
kesatuan bingkai bukan hubungan isi
uji pemahaman hubungan tahap
penataan mendukung gagasan kuratorial
atur posisi serta arah cahaya
arah serta pantulan berpengaruh
cek detail dari posisi penonton
keadaan karya dan pemasangan aman
kebutuhan lihat dapat berbeda
sesuaikan display dengan bentuk karya
sisi lain perlu diakses
stabilitas, jarak dan jalur
jelaskan batas dan beri pandangan lain
hubungkan objek, ruang dan pengunjung
koreksi medium, jaga bagian tepat
memahami teknik serta sifat visual
karya, proses atau konfirmasi pembuat
koreksi katalog terkait
label harus terbaca dan akurat
bedakan tanda serta posisi interaksi
sampel memberi pengalaman terbatas
uji tindakan yang dipahami pengunjung
sebut bagian bahan yang diwakili
rancang pengalaman serta perlindungan
hubungan karya dengan tema
kaitan visual atau gagasan ruang
lingkup pameran berbeda dari mutu
jelaskan tema serta pilihan nyata
kriteria terkait tujuan dan ruang
label kanan sulit dibaca
catat sebagai tanggapan visual
posisi pengunjung yang terhambat
pengalaman serta kebutuhan dapat beragam
bedakan tanggapan dan tindak lanjut
catat, komunikasikan dan sepakati penanganan
pembanding kondisi awal-akhir
sifat karya dan persetujuan diperlukan
fakta perubahan serta tindakan pasti
rancang pengelolaan sampai pengembalian
''')
keys('seni-tari',1,'''
ciri serupa belum memastikan identitas
sumber, nama serta penjelasan pelaku
arah, posisi dan bunyi yang teramati
kreasi kelas dengan inspirasi dijelaskan
hubungkan gerak dengan sumber budaya
variasi pembuka pada dua contoh
rangkaian, iringan dan konteks
bagian belum dapat diamati
kualitas gerak serta tujuan juga penting
alasan pembuka berbeda
bagian berpasangan dalam karya kelompok
bingkai foto tidak memuat semuanya
kontribusi pada komposisi
cuplikan pasangan dari kelompok enam
bedakan bagian dan keseluruhan
properti disederhanakan untuk latihan
fungsi arah, jangkauan dan gagasan
uji ulang jarak serta urutan
makna memerlukan konteks
jelaskan sumber, perubahan dan batas
sumber bunyi bertambah pada kreasi
aksen, frasa serta waktu gerak
fungsi tepuk dan keseimbangan bunyi
kreasi dengan tambahan rekaman
iringan mengubah keterbacaan motif
hubungan bentuk dengan konteks acara
gerak, pola serta unsur pendukung
satu contoh menjadi klaim semua
alasan penyesuaian untuk ruang festival
praktik dan sumber menjelaskan variasi
makna berlaku pada contoh bersumber
arah tangan dan perpindahan berulang
sumber kegiatan serta pengolahannya
atur ruang, waktu dan tenaga
hubungkan bentuk dan keterangan makna
bedakan latar, pengamatan dan adaptasi
membatasi lingkup versi yang ditonton
periksa lingkup serta konteks
hubungan gerak dan unsur pendukung
bedakan bukti serta batas pengamatan
''')
keys('seni-tari',2,'''
A lambat-kuat, B cepat-ringan
waktu gerak
kualitas tetap perlu kendali
uji tempo dan tenaga secara terarah
catat tempo serta tenaga terpisah
lintasan berubah versus arah hadap
arah hadap ke depan
jalur perpindahan Rani
denah dengan dua penanda berbeda
bedakan posisi, jalur dan hadap
motif kedua
acuan tubuh berbeda dari ujung tangan
atur tempo serta tumpuan
awal-akhir dan kendali peralihan
satu level menentukan makna semua tari
jangkauan ruang gerak
jarak antarpenari serta ruang
durasi sama, ruang dapat berbeda
sesuaikan jangkauan dengan tempo
uji ruang, waktu dan kendali
orientasi, fokus dan tangan
petunjuk tubuh dapat berbeda
uji tafsir dengan bukti gerak
telaah petunjuk dan coba alternatif
uji hubungan gerak dengan niat
kiri sesuai hubungan pantulan
orientasi serta tujuan berbeda
waktu sama, pantulan belum sesuai
jelaskan sisi serta pasangan bentuk
nilai menurut hubungan yang dirancang
hubungkan pandang dan tangan
kepala, tangan serta tubuh
jelaskan dan uji gagasan baru
waktu fokus serta hubungan motif
fokus mendukung keseluruhan gerak
jangkauan versus kualitas aliran
apakah hentakan memutus aliran
hubungan ruang antarpemain berubah
uji tempo sama, catat ruang dan tenaga
sebut unsur serta alasan ekspresi
''')
keys('seni-tari',3,'''
delapan hitungan mencakup dua frasa
awal frasa kedua
lama diam serta letak masuk
hitung dua frasa dan tandai batas
akhir tepat di frasa kedua
aksen pertama, aliran tiga berikut
letak serta kualitas tekanan penting
putuskan hubungan gerak dengan aksen
uji satu kelompok empat ketukan
olah tenaga serta waktu dengan sadar
tinjau tempo, suara dan kesiapan
asal bunyi terhadap tubuh penari
tuntutan koordinasi serta napas bertambah
kejelasan bunyi dan ketepatan gerak
sumber memengaruhi cara berlatih
gerak mengikuti rancangan saat bunyi diam
hitungan internal serta tanda
jangkauan, tempo atau susunan langkah
lingkaran selesai saat bunyi masuk
diam dapat menjadi ruang aktif
B berlangsung lebih singkat
sesuaikan jangkauan atau susunan
lama hitungan mengikuti tempo
uji B bertahap dengan kendali
hitungan sama, waktu nyata berbeda
acuan masuk sesuai versi baru
suntingan mengubah bagian awal
dengarkan dan tandai frasa baru
pilih versi sesuai atau tata ulang awal
periksa isi versi yang digunakan
selaraskan waktu tanda dan bunyi
melengkapi acuan yang kurang terdengar
uji aksen, tanda dan gerak
menilai kemampuan dari cara menerima
acuan selaras serta terjangkau
kontras terencana dapat sesuai
pertemuan frasa dan gagasan
revisi waktu atau susunan gerak
hubungan gerak panjang dan bunyi pendek
nilai hubungan, termasuk kontras
''')
keys('seni-tari',4,'''
ubah hubungan posisi penari
membedakan hadap dan lintasan
rute awal-akhir serta jarak
hadap berubah, formasi belum diagonal
bedakan tiga informasi ruang
dua hitungan setelah A
motif B tidak lagi lengkap
selisih masuk serta pola sendiri
hubungan tidak serentak dirancang
baca awal, panjang dan akhir bagian
urutan buka-tutup dengan level baru
ciri gerak terhadap A awal
tinjau transisi serta jangkauan
ciri tetap dengan unsur berkembang
bedakan inti motif dan variasi
atur selang atau jalur alternatif
perjalanan menuju akhir dapat bertemu
ruang Q dan hubungan musik
uji perpindahan perlahan bertahap
tata ruang-waktu sepanjang transisi
cermin menjadi pecah terencana
motif penghubung serta transisi
cara dan waktu perubahan desain
tetap ada hubungan yang disepakati
jelaskan hubungan serta pelaksanaan
transisi arah serta tangan
kendala dapat muncul saat beralih
atur ulang isi atau durasi motif
akhir A–transisi–awal B
rancang hubungan pose sebagai gerak
gagasan, alur dan kesiapan
perubahan jangkauan yang jelas
variasi awal kecil sesuai kemampuan
uji perubahan yang terbaca
pilih gerak menurut fungsi
atur jarak serta jalur kipas
ruang tubuh dan sapuan properti
uji lengkap dengan ukuran baru
layak sekaligus menjaga gagasan
uji ruang bergerak, bukan pose saja
''')
keys('seni-tari',5,'''
selaraskan waktu serta arti tanda
uji satu gerak setelah tanda selaras
akses berbeda pada waktu sama
atur akses posisi atau tanda
komunikasi jelas dan teruji
uji gabungan dengan properti nyata
jalur, giliran dan cara membawa kain
konteks orang lain belum diuji
keterbacaan gagasan pertukaran
uji hubungan pada kondisi rancangan
nilai selisih sesuai rancangan
konsistensi motif serta giliran
selisih dua hitungan tidak terjaga
latih acuan masuk R terhadap Q
perbedaan terencana dapat kompak
latih sambungan akhir A ke B
tumpuan, arah dan waktu transisi
versi gerak serta hitungan yang berlaku
sambungan terkendali sesuai waktu
latihan bagian disertai penyatuan
hubungan waktu, motif dan ekspresi
periksa tanda serta susunan gerak
kontribusi pada motif dan struktur
jaga gagasan serta hubungan motif
variasi bermakna untuk tujuan bersama
sebut bukti sesuai kriteria
belajar melakukan serta membaca gerak
akhir tepat8, hadap tengah diperbaiki
jelaskan batas dan ubah posisi lihat
masukan spesifik sesuai sasaran
periksa versi serta acuan masuk
satu versi, tanda dan pengelola
awal berkas sampai masuk motif
penyebab mungkin bahan pendukung
kelola bahan dan komunikasi perubahan
bukti perpindahan menuju akhir
tata jalur serta waktu pertemuan
musik, formasi dan gagasan
bukti satu posisi pada satu saat
nilai perpindahan serta hasil posisi
''')
keys('seni-tari',6,'''
laju, tumpuan dan langkah lanjut
proses datang serta beralih tidak tampak
putaran dan langkah lanjut bertahap
waktu transisi serta kendali
motif, tumpuan dan waktu sesuai
atur jangkauan atau jarak bersama
aliran serta garis gerak
sapuan berubah selama motif
uji motif dan titik terdekat
cari gabungan jarak serta jangkauan
olah level, lengan dan tenaga ringan
uji keterbacaan naik serta ringan
tenaga seluruh tubuh terhadap gagasan
cek frasa serta aksen gerak baru
jelaskan pengganti dan uji hasil
siapkan tumpuan untuk awal B
akhir A memengaruhi kesiapan B
uji sambungan pada hitungan tetap
arah, formasi dan motif berikut
B tanpa jeda, hubungan bentuk terjaga
atur sudut dan jalur kipas
arah penonton yang dituju
jangkauan serta jarak pasangan
sudut serta lintasan mengubah tampilan
ubah sudut lalu uji fokus dan jarak
hubungkan wajah, fokus dan langkah
tafsir mengikuti rangkaian dan konteks
uji wajah pada motif pembanding
jelaskan tujuan baru dan konsistensinya
petunjuk gerak serta tafsir beralasan
atur posisi agar level terbaca
bedakan tindakan dan keterlihatannya
transisi, jarak dan komposisi
penari tidak melakukan variasi level
level dilakukan dan terbaca dari depan
pengaruh jarak secara terpisah
uji dua jarak, faktor lain tetap
waktu, kendali dan kesinambungan
cari cara menjaga teknik serta gagasan
versi gabungan membaik pada uji
''')
keys('seni-tari',7,'''
tata hadap dan fokus tiga sisi
uji lihat dari tiga sisi
lintasan, jarak dan tanda
fokus dapat dibagi secara terencana
gagasan terbaca dan alur terjaga
atur giliran atau jalur masuk
sapuan, waktu lewat dan tempat siap
hitungan serta tanda terkait
cepat dapat mengurangi kendali
uji tunggu–masuk dengan properti
arti tanda terhadap awal gerak
tanda terlihat belum tentu dimaknai sama
uji tunggu, persiapan dan masuk
tata acuan bersama petugas
masuk tepat dari posisi tunggu
jaga ruang, kembali di motif penghubung
memberi acuan pemulihan
jaga alur serta tanda yang disepakati
urutan dan sambungan pemulihan
bedakan kekeliruan serta pemulihan
tinjau hiasan terhadap gerak dan fokus
gerak yang memakai pandang dan jangkauan
fungsi visual serta kenyamanan
kostum mengubah kondisi gerak
jelaskan kondisi yang perlu uji
cek tempat dan acuan, lalu uji bertahap
acuan serta jalur dapat terganggu
acuan pengganti yang jelas dan teruji
titik arah dan kendali berpindah
rangkaian terkendali pada kondisi nyata
tahan pose lalu keluar sesuai tanda
durasi pose bagian komposisi
pelepasan, jalur keluar dan properti
waktu serta lintasan keluar
pose baik; jaga durasi sebelum keluar
nilai yang tampak, tambah bukti tumpuan
cakupan tubuh dan lantai yang relevan
berasal dari kondisi berbeda
cakupan sesuai aspek posisi
formasi tampak, tumpuan tertentu belum
''')
keys('seni-tari',8,'''
ketajaman wajah bukan bukti level
cari bukti tubuh dengan kondisi jelas
ekspresi wajah yang terlihat
kurangi pengaruh cara merekam
A untuk level, B untuk wajah
pengamatan, kesan, lalu saran
hubungan alur dengan frasa musik
pengalaman penonton yang dapat dibahas
alur dan batas musik
pilah jenis serta relevansi masukan
konflik turun, formasi perlu ditata
jaga jalur, sesuaikan titik akhir
lintasan dan formasi sebelum-sesudah
kondisi serta konsistensi belum universal
jalur membantu, berikutnya uji akhir
kebutuhan serta peran gerak
level terkendali sesuai hitungan
fokus mendukung motif dan pasangan
kontribusi pada struktur bersama
evaluasi pribadi lalu uji kelompok
akui peran serta sumber nyata
catatan rancangan, versi dan tugas
kontribusi berbeda dapat diakui
sebut pengembangan bersama
hubungkan eksplorasi, susunan dan sumber
penggunaan ruang meluas, panggung tetap
jangkauan serta sebaran posisi
kelayakan daerah sapuan
lintasan penuh tidak tampak
formasi meluas, transisi perlu diuji
perjelas transisi sesuai perkembangan
catat selera menurut hubungannya
uji gagasan dengan bukti gerak
durasi dan susunan penghubung
timbang gagasan, bukti serta tanggapan
kendali level pada motif tengah
pecah lalu sambungkan kembali
pola lantai serta hubungan musik
kendali pada uji pembanding
perubahan tumpuan, waktu dan sambungan
''')
# Local, bounded typography changes; never split Indonesian words globally.
import re
for p in HERE.glob('seni-*.txt'):
 t=p.read_text()
 t=re.sub(r'\b(ketukan|hitungan|birama|pada|setelah|selama|bertanda|akhir|pembuka|melodi|pengiring|angka|kelas|bunyi|diam|dan|berskala|durasi|versi|atau|sampai|tepat|persiapan|sejak)(?=\d)',r'\1 ',t,flags=re.I)
 t=re.sub(r'\bQ(?=\d)', 'Q ', t)
 t=t.replace('dua tiang nyata sama tinggi berada pada jarak berbeda','dua tiang nyata sama tinggi berada pada permukaan datar dengan jarak berbeda')
 t=t.replace('jalan lurus mendatar menjauh','jalan lurus mendatar berlebar tetap yang menjauh')
 p.write_text(t)
# Context-specific questions replace repeated editorial prompts; answer meaning stays the same.
STEMS={
('seni-rupa',1,5):'Apa dasar mempertahankan irama sambil memberi variasi pada hiasan?',
('seni-rupa',1,8):'Bagaimana pembuat menjelaskan hubungan antar-gambar dalam seri?',
('seni-rupa',2,7):'Saat menulis keterangan dua sketsa, hubungan apa yang perlu dijelaskan?',
('seni-rupa',2,8):'Apa dasar memilih tingkat kabur-tegas pohon pada gambar ini?',
('seni-rupa',3,3):'Apa yang harus dipisahkan ketika menulis catatan adaptasi sampul?',
('seni-rupa',3,5):'Apa yang penting saat menjelaskan kartu yang mengambil pola wadah?',
('seni-rupa',4,1):'Apa dasar memilih unsur yang perlu menonjol pada poster ini?',
('seni-rupa',4,5):'Apa fungsi ruang kosong di sisi foto bagi susunan pesan?',
('seni-rupa',4,6):'Pemeriksaan akhir berbagai versi poster perlu mencakup apa?',
('seni-rupa',5,2):'Hal apa yang perlu dicatat agar efek perintang dapat dicoba kembali?',
('seni-rupa',5,4):'Faktor apa yang perlu dicatat untuk mempertahankan detail cetak?',
('seni-rupa',5,7):'Bagaimana pembuat memilih bahan untuk bagian lipat dan bagian tegak?',
('seni-rupa',5,8):'Apa yang berubah ketika kolase dialihkan menjadi gambar cetak?',
('seni-rupa',6,1):'Bagaimana menilai model burung setelah alas direvisi?',
('seni-rupa',6,4):'Pola kotak sudah rapi di kertas. Bagaimana menilai fungsi rancangannya?',
('seni-rupa',6,5):'Apa yang dijelaskan perbandingan gambar, relief dan model ikan?',
('seni-rupa',6,6):'Bagaimana mencatat keputusan revisi model menara?',
('seni-rupa',6,7):'Mengapa kajian model buah belum cukup dengan melihat permukaan luarnya?',
('seni-rupa',6,8):'Apa acuan menentukan sisi patung yang perlu disiapkan?',
('seni-tari',1,4):'Apa yang perlu dimuat dalam keterangan properti latihan yang disederhanakan?',
('seni-tari',1,5):'Apa yang perlu dipahami saat iringan baru ditambahkan pada motif sumber?',
('seni-tari',1,6):'Bagaimana menjelaskan variasi penyajian yang telah ditelaah?',
('seni-tari',1,7):'Apa hubungan catatan bentuk gerak dan keterangan makna dalam kajian?',
('seni-tari',1,8):'Apa yang perlu dibedakan agar laporan tidak mencampurkan jenis informasi?',
('seni-tari',2,1):'Bagaimana mencatat perbandingan A/B sebelum menafsir ekspresinya?',
('seni-tari',2,2):'Informasi ruang apa yang harus dipisahkan pada contoh Rani/Seno?',
('seni-tari',2,4):'Apa yang perlu diuji ketika ukuran langkah divariasikan?',
('seni-tari',2,6):'Apa dasar menilai pasangan cermin sebagai kompak?',
('seni-tari',2,8):'Apa yang perlu dijelaskan saat memilih salah satu pengembangan gelombang?',
('seni-tari',3,2):'Apa dasar memakai aksen dalam penyusunan gerak?',
('seni-tari',3,3):'Apa implikasi pilihan sumber iringan bagi proses latihan?',
('seni-tari',3,4):'Apa fungsi diam musik pada susunan lingkaran ini?',
('seni-tari',3,5):'Apa hubungan jumlah hitungan dan lama waktu ketika tempo berubah?',
('seni-tari',3,6):'Apa acuan memastikan kecocokan iringan setelah berkas disunting?',
('seni-tari',4,1):'Bagaimana membaca hubungan tiga jenis informasi pada denah?',
('seni-tari',4,3):'Bagaimana menjelaskan pengembangan A tanpa kehilangan hubungan dengan A awal?',
('seni-tari',4,4):'Apa yang harus ditata agar pertukaran sisi berjalan sesuai rancangan?',
('seni-tari',4,6):'Bagaimana dua pose perlu dipikirkan ketika disusun sebagai koreografi?',
('seni-tari',4,7):'Apa dasar memilih gerak tambahan pada karya benih tumbuh?',
('seni-tari',4,8):'Uji apa yang diperlukan saat motif memakai kipas?',
}
for (s,n,case),stem in STEMS.items():
 p=HERE/f'{s}-{n:02}.txt';lines=p.read_text().splitlines();c=0;number=0
 for i,l in enumerate(lines):
  if l.startswith('@ '):c+=1;number=0
  elif l.startswith('h|'):
   number+=1
   if c==case and number==5:
    parts=l.split('|');parts[1]=stem;lines[i]='|'.join(parts)
 p.write_text('\n'.join(lines)+'\n')
p=HERE/'seni-musik-06.txt';t=p.read_text().replace('Kelompok B memainkan pola yang sama, tetapi mulai dua ketukan setelah A.','Kelompok B juga mengulang pola itu dua kali, tetapi mulai dua ketukan setelah A.');p.write_text(t)
