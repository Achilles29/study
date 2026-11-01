#!/usr/bin/env python3
"""Generate original Grade 1 Pendidikan Pancasila practice banks for review/import."""
from __future__ import annotations
import csv, hashlib, json, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/kurikulum/kelas-01-sd/bank-soal/pendidikan-pancasila'
TOPICS=[
 ('01-bendera-merah-putih','Bendera Negara Indonesia',1),
 ('02-lagu-indonesia-raya','Lagu Kebangsaan Indonesia Raya',1),
 ('03-garuda-dan-simbol-pancasila','Garuda Pancasila dan simbol sila',1),
 ('04-nilai-pancasila-di-keluarga','Nilai Pancasila dalam keseharian keluarga',1),
 ('05-aturan-dan-tanggung-jawab','Aturan dan tanggung jawab sederhana',1),
 ('06-identitas-diri-dan-teman','Identitas diri dan teman',1),
 ('07-menghargai-perbedaan','Menghargai perbedaan dan kebersamaan',2),
 ('08-lingkungan-dan-gotong-royong','Lingkungan sekitar dan gotong royong',2),
]
CP_URL='https://kurikulum.kemendikdasmen.go.id/file/1753929861_manage_file.pdf'
GUIDE_URL='https://kurikulum.kemendikdasmen.go.id/file/panduan/dokumen/2.%20Final%20Panduan%20Mata%20Pelajaran%20Pendidikan%20Pancasila_12_09_2025_Revisi%203.pdf'
BOOK_URL='https://buku.kemendikdasmen.go.id/katalog/pendidikan-pancasila-untuk-sdmi-kelas-i'
BG_URL='https://static-sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/Pendidikan-Pancasila-BG-KLS-I.pdf'
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
NAMES=['Alya','Bima','Citra','Damar','Eka','Farhan','Gita','Hana','Intan','Jati','Kirana','Lukman','Mira','Niko','Oki','Putu','Qori','Raka','Sari','Tono']
items=[]; image_specs={}

def q(topic,n,prompt,answer,wrong,why):
    # Keep text-only references literal; the importer treats a standalone
    # “gambar” clue as an explicit attachment requirement.
    if topic==1:
        prompt=(prompt.replace('Satu gambar bendera pada buku','Susunan bendera pada buku')
            .replace('ada gambar bendera kelompok','ada bendera kelompok')
            .replace('gambar pertama','susunan pertama')
            .replace('Pada gambar tugas','Dalam tugas kelas').replace('pada gambar tugas','dalam tugas kelas')
            .replace('satu gambar untuk sampul tugas','satu contoh bendera untuk sampul tugas')
            .replace('Gambar mana yang paling sesuai','Contoh mana yang paling sesuai')
            .replace('gambar lain','susunan lain').replace('gambar yang keliru','susunan yang keliru')
            .replace('gambar dan konteks','susunan dan konteks'))
    elif topic==3:
        prompt=re.sub(r'\bgambar\b','simbol',prompt,flags=re.I)
    elif topic in (4,5):
        prompt=prompt.replace('alat gambar','alat mewarnai').replace('merusak gambar kakak','merusak karya kakak')
    elif topic==6:
        prompt=prompt.replace('sedang membuat gambar','sedang menggambar')
    elif topic==7:
        prompt=prompt.replace('Gambar yang paling sesuai','Adegan yang paling sesuai')
    wrong=list(dict.fromkeys(x.strip() for x in wrong if x.strip()!=answer.strip()))
    if len(wrong)<3: raise ValueError(f'Need 3 distinct distractors: {topic} #{n}: {prompt}')
    # Rotate the key position in a stable way; answer and explanation remain explicit.
    choices=(wrong[:3]+[answer]); shift=(n*3+topic)%4; choices=choices[shift:]+choices[:shift]
    key='ABCD'[choices.index(answer)]
    items.append(dict(topic=topic,n=n,prompt=prompt,a=choices[0],b=choices[1],c=choices[2],d=choices[3],key=key,why=why,band='mudah' if n<=30 else ('sedang' if n<=60 else 'susah'),image=''))

def intro(frame,name,context):
    return frame.format(name=name,context=context)

# Data rows are deliberately varied by setting and action. The 3 easy and medium
# phrasings deepen familiarity; hard items combine clues while keeping language short.
DATA={
1:{
'easy':[
('Bendera Merah Putih memiliki dua warna. Apa saja?', 'Merah dan putih', ['Merah dan biru','Kuning dan hijau','Putih dan hitam'], 'Warna bendera Indonesia adalah merah dan putih.'),
('Pada bendera Indonesia, warna merah berada di bagian mana?', 'Di atas warna putih', ['Di bawah warna putih','Di tengah warna biru','Di samping warna putih'], 'Bendera Merah Putih tersusun dengan merah di atas dan putih di bawah.'),
('Bendera Merah Putih merupakan lambang negara yang mana?', 'Indonesia', ['Jepang','Thailand','Singapura'], 'Merah Putih adalah bendera negara Indonesia.'),
('Apa sebutan yang biasa digunakan untuk bendera Indonesia?', 'Merah Putih', ['Biru Kuning','Hijau Putih','Merah Biru'], 'Nama Merah Putih mengingatkan kita pada dua warnanya.'),
('Di antara benda berikut, mana yang dapat menunjukkan warna Merah Putih?', 'Kain merah di atas kain putih', ['Kain putih di atas kain merah','Kain biru di atas kain kuning','Kain hijau dengan lingkaran putih'], 'Susunan warna pada bendera adalah merah di bagian atas, lalu putih.'),
('Ketika bendera dipasang, bagian putih terletak di mana?', 'Di bawah bagian merah', ['Di atas bagian merah','Di sebelah kiri bagian merah','Di tengah bagian merah'], 'Bagian putih berada di bawah bagian merah.'),
('Bendera yang memperlihatkan lambang negara Indonesia adalah ...', 'Bendera Merah Putih', ['Bendera dengan tiga garis biru','Bendera bergambar bulan sabit hijau','Bendera kuning bergaris hitam'], 'Merah Putih merupakan bendera negara Indonesia.'),
('Lambang apa yang sering dikibarkan saat upacara di sekolah Indonesia?', 'Bendera Merah Putih', ['Bendera kelas berwarna ungu','Kain bergambar bola','Papan nama sekolah'], 'Dalam upacara, bendera negara Indonesia dikibarkan.'),
('Jika ingin menggambar bendera Indonesia, dua warna apa yang perlu disiapkan?', 'Merah dan putih', ['Merah dan hijau','Biru dan putih','Kuning dan merah'], 'Gambar bendera Indonesia memakai warna merah dan putih.'),
('Bendera merah putih kecil di kelas mengingatkan kita pada ...', 'Negara Indonesia', ['Nama satu murid','Nama sebuah permainan','Mata pelajaran olahraga'], 'Merah Putih adalah salah satu identitas negara Indonesia.'),
],
'med':[
('Di kelas, Rani membuat dua bidang warna untuk bendera. Susunan mana yang tepat?', 'Merah di atas, putih di bawah', ['Putih di atas, merah di bawah','Merah di kiri, biru di kanan','Biru di atas, putih di bawah'], 'Susunan Merah Putih ialah merah pada bagian atas dan putih di bawahnya.'),
('Sebuah bendera kecil terjatuh di lantai saat latihan upacara. Apa tindakan yang baik?', 'Mengambilnya dengan hati-hati lalu menyerahkannya kepada guru', ['Menendangnya ke tepi ruangan','Membiarkannya terinjak','Melipatnya sembarangan untuk bercanda'], 'Bendera negara perlu diperlakukan dengan hormat; mintalah bantuan guru.'),
('Mira diminta memilih kain untuk membuat bendera Indonesia pada poster. Kain mana yang ia pilih?', 'Kain merah dan putih dengan merah di atas', ['Kain merah dan putih dengan putih di atas','Kain hijau dan putih','Kain merah dan biru'], 'Poster harus menampilkan warna dan urutan bendera Indonesia.'),
('Saat menggambar, Dito memakai merah, putih, dan biru untuk bendera Indonesia. Apa yang perlu ia perbaiki?', 'Menghapus biru dan memakai merah serta putih saja', ['Menghapus warna putih','Menambah warna hijau sebagai garis ketiga','Membalik kertas saja'], 'Bendera Indonesia terdiri atas merah dan putih.'),
('Bendera dipasang dekat jendela yang terbuka dan terkena hujan. Apa yang sebaiknya dilakukan?', 'Memindahkannya ke tempat yang aman dan kering', ['Membiarkan kain basah berhari-hari','Menariknya sampai robek','Menutupinya dengan sampah'], 'Menjaga bendera tetap bersih dan baik merupakan sikap hormat.'),
('Dalam pameran kelas ada bendera Indonesia dan bendera kelompok. Bagaimana membedakannya?', 'Bendera Indonesia berwarna merah di atas putih', ['Bendera Indonesia selalu bergambar nama murid','Bendera Indonesia berwarna hijau polos','Bendera Indonesia harus bergambar hewan'], 'Ciri utamanya ialah dua bidang merah dan putih dengan merah di atas.'),
('Raka melihat bendera Indonesia dan bendera permainan yang sama-sama merah. Apa petunjuk paling tepat untuk mengenali Merah Putih?', 'Ada bidang putih tepat di bawah bidang merah', ['Ada gambar bola pada kain','Ada tiga garis biru','Ada tulisan nama Raka'], 'Susunan merah di atas putih membedakan bendera Merah Putih.'),
('Kain merah dan kain putih akan ditempel untuk membuat bendera. Bagaimana menatanya?', 'Tempel kain merah di atas kain putih', ['Tempel kain putih di atas kain merah','Letakkan kedua kain berdampingan','Ganti salah satunya dengan kain kuning'], 'Bendera Merah Putih disusun mendatar: merah di atas, putih di bawah.'),
('Saat menyiapkan kelas, kelompok A hendak mengibarkan bendera; kelompok B ingin menaruhnya di lantai sebagai alas. Pilihan mana yang lebih tepat?', 'Kelompok A mengibarkan bendera dengan bantuan guru', ['Kelompok B memakai bendera sebagai alas','Kedua kelompok menarik bendera','Bendera dibiarkan di lantai'], 'Bendera negara bukan alas bermain dan sebaiknya dipasang dengan hormat.'),
('Satu gambar bendera pada buku terbalik: putih di atas. Apa yang harus dilakukan agar benar?', 'Membalik urutannya sehingga merah di atas', ['Menambahkan garis biru','Menghapus warna merah','Menggambar matahari di tengah'], 'Urutan yang benar adalah merah lalu putih dari atas ke bawah.'),
],
'hard':[
('Kelompok Lala hanya punya potongan kain merah, putih, dan biru. Mereka ingin membuat lambang bendera Indonesia tanpa membuang kain yang masih dapat dipakai untuk hiasan. Apa rencana terbaik?', 'Gunakan merah di atas putih untuk bendera; simpan biru sebagai hiasan lain', ['Masukkan biru sebagai garis ketiga bendera','Gunakan putih di atas merah lalu sebut Merah Putih','Pakai biru dan putih saja'], 'Merah Putih harus terdiri dari merah dan putih; kain biru dapat dipakai untuk karya berbeda.'),
('Sebelum upacara, dua bendera ditemukan: satu bersih tetapi urutannya putih-merah, satu lagi merah-putih tetapi jatuh di lantai. Apa yang sebaiknya dilakukan?', 'Minta guru menyiapkan bendera merah-putih yang bersih dan dipasang baik', ['Pakai yang urutannya salah karena bersih','Pakai yang jatuh tanpa memeriksa kondisinya','Pilih salah satu dengan undian'], 'Bendera harus benar warna dan susunannya serta dalam keadaan layak; guru dapat membantu.'),
('Pada poster kelas, bendera Indonesia terlihat merah di atas putih. Di sampingnya ada gambar bendera kelompok berwarna biru. Apa yang membuat gambar pertama dapat dikenali sebagai Merah Putih?', 'Susunan dua warna merah lalu putih', ['Letaknya paling besar','Ada warna biru di dekatnya','Dibuat oleh ketua kelas'], 'Yang menentukan adalah warna dan urutan Merah Putih, bukan siapa yang menggambar.'),
('Angin membuat bendera di halaman tersangkut pada pagar. Bima ingin menolong, tetapi ia tidak dapat menjangkaunya dengan aman. Apa keputusan terbaik?', 'Memanggil guru atau orang dewasa untuk membantu melepasnya', ['Memanjat pagar sendirian','Menarik kain dengan benda tajam','Membiarkannya sampai robek'], 'Menolong harus dilakukan dengan aman. Orang dewasa dapat membantu menjaga bendera dan Bima.'),
('Panitia memiliki waktu singkat: mereka harus memasang Merah Putih, membersihkan kelas, dan menghias meja. Tindakan mana yang paling tepat lebih dahulu?', 'Memasang bendera dengan benar dan aman bersama guru, lalu melanjutkan tugas lain', ['Menghias meja dahulu dan meletakkan bendera di lantai','Membiarkan teman memasangnya sendirian di tempat tinggi','Mengganti warna bendera agar cocok dengan hiasan'], 'Bendera perlu dipasang benar dan aman dengan bantuan orang dewasa.'),
('Dua contoh kain menunjukkan susunan warna berbeda. Kain A merah di atas putih; kain B putih di atas merah. Susunan mana yang cocok dengan bendera Indonesia?', 'Kain A', ['Kain B','Keduanya sama tepat','Tidak satu pun karena harus ada warna biru'], 'Merah berada di atas putih pada bendera Indonesia.'),
('Niko ingin membuat miniatur bendera, tetapi hanya menemukan kertas putih dan merah. Ia juga ingin menambahkan nama kelompok. Bagaimana menjaga bendera tetap dikenali?', 'Buat bidang merah di atas putih; tulis nama kelompok di kartu terpisah', ['Tulis nama besar di atas bidang merah dan putih sampai tertutup','Balik urutan warna agar nama muat','Tambahkan warna lain sebagai bidang ketiga'], 'Bidang merah-putih perlu tetap jelas; identitas kelompok dapat ditaruh pada kartu lain.'),
('Bendera di ruang kelas mulai berdebu. Sari ingin membersihkannya tanpa merusak kain. Apa langkah paling baik?', 'Meminta izin dan bantuan guru untuk membersihkannya dengan lembut', ['Menggosoknya keras di lantai','Mencoret bagian yang kotor','Memotong bagian berdebu'], 'Bersihkan bendera secara hati-hati dan minta arahan guru.'),
('Saat latihan, bendera sudah terpasang dengan benar tetapi talinya hampir lepas. Upacara akan dimulai sebentar lagi. Apa yang paling aman?', 'Memberi tahu guru agar tali diperiksa sebelum kegiatan', ['Menaiki tiang sendiri','Menarik tali sekuat mungkin dari bawah','Mengabaikannya karena warnanya sudah benar'], 'Kondisi pemasangan juga harus aman; guru dapat memeriksa tali.'),
('Tiga kelompok menggambar bendera Indonesia. Satu memakai urutan merah-putih, satu putih-merah, dan satu merah-biru. Bagaimana memberi umpan balik yang membantu?', 'Jelaskan bahwa hanya susunan merah di atas putih yang sesuai, lalu ajak memperbaiki gambar lain', ['Mengejek gambar yang keliru','Membiarkan semua gambar disebut benar','Mencoret gambar teman tanpa izin'], 'Koreksi yang santun membantu teman memahami ciri bendera dengan tepat.'),
('Dewi membawa bendera kecil saat piknik. Setelah bermain, kainnya tertinggal dekat tempat sampah. Apa tindakan terbaik?', 'Mengambilnya dengan bersih dan menyimpannya baik-baik', ['Menutupinya dengan sampah','Membiarkannya diinjak orang','Memakainya untuk mengelap meja'], 'Bendera sebaiknya dijaga bersih dan tidak digunakan untuk hal yang merendahkan.'),
('Pada gambar tugas, Merah Putih terlihat benar tetapi dibuat sebagai taplak meja untuk permainan. Pesan apa yang perlu disampaikan?', 'Bendera adalah lambang negara, jadi gunakan dengan sikap hormat', ['Bendera boleh dijadikan benda apa saja','Warna bendera hanya hiasan tanpa arti','Semua benda merah-putih pasti bendera'], 'Warna saja tidak menghapus makna bendera sebagai lambang negara.'),
('Guru meminta anak memastikan bendera siap sebelum upacara. Manakah urutan kerja yang paling masuk akal?', 'Periksa kain, minta bantuan memasang dengan urutan benar, lalu berdiri tertib', ['Berlari memanjat tiang, memasang terbalik, lalu bermain','Meletakkan bendera di tanah, kemudian mencari tali','Menghias bendera dahulu hingga warnanya berubah'], 'Urutan aman dimulai dari memeriksa, meminta bantuan, dan memasang dengan benar.'),
('Alya dan Jati berbeda pendapat tentang apakah warna merah perlu di atas. Bagaimana mereka dapat memastikan jawabannya?', 'Melihat contoh bendera Indonesia atau bertanya kepada guru', ['Memilih pendapat yang paling keras','Mengubah warna sesuka hati','Menyobek kertas lalu berhenti'], 'Contoh resmi atau penjelasan guru membantu memastikan susunan yang benar.'),
('Bendera kelas terkena cipratan cat saat kegiatan seni. Cat menutupi sedikit bidang putih. Apa yang sebaiknya dilakukan?', 'Beri tahu guru dan minta bendera dibersihkan atau diganti dengan layak', ['Menambahkan banyak cat agar sama rata','Menyembunyikan noda dengan coretan','Mengibarkannya tanpa memberi tahu siapa pun'], 'Guru dapat menentukan cara aman merawat atau mengganti bendera yang kotor.'),
('Satu tim ingin memasang bendera di tempat tinggi; tim lain belum menemukan tangga yang aman. Apa yang patut mereka lakukan?', 'Menunggu bantuan orang dewasa dan tidak memanjat sendiri', ['Menyusun kursi bertumpuk untuk memanjat','Melempar bendera ke atas','Menggantungnya pada kabel listrik'], 'Keselamatan lebih penting; pemasangan di tempat tinggi perlu bantuan orang dewasa.'),
('Reno harus memilih satu gambar untuk sampul tugas “Identitas Indonesia”. Gambar mana yang paling sesuai untuk mewakili bendera negara?', 'Merah di atas putih tanpa urutan warna lain', ['Putih di atas merah dengan tiga garis biru','Kuning penuh dengan nama kelas','Biru penuh dengan gambar bola'], 'Merah Putih adalah lambang negara yang dikenali dari dua warna tersebut.'),
('Seorang teman mengira bendera kelompok merah-putih dengan lambang bola adalah bendera negara. Apa cara menjelaskan yang paling baik?', 'Tunjukkan ciri merah di atas putih dan jelaskan bahwa bola menandai bendera kelompok', ['Katakan ia tidak boleh bertanya','Robek bendera kelompok itu','Sebut semua bendera merah-putih pasti bendera negara'], 'Warna merah-putih penting, tetapi gambar dan konteks membantu membedakan karya kelompok.'),
('Bendera Merah Putih harus dipindahkan karena halaman sekolah akan dibersihkan. Siapa yang paling tepat membantu dan bagaimana?', 'Murid memberi tahu guru, lalu memindahkannya bersama dengan hati-hati', ['Murid menariknya sendiri melewati tanah','Murid menyimpannya di bawah tumpukan sepatu','Murid melipatnya sambil bercanda'], 'Bekerja dengan guru menjaga bendera tetap baik dan kegiatan tetap aman.'),
('Di kelas terdapat satu bendera dengan warna benar tetapi kainnya sobek, serta kain baru yang belum disusun. Apa pilihan terbaik untuk pajangan?', 'Minta guru membantu memasang kain baru dengan susunan merah-putih yang tepat', ['Pajang kain sobek tanpa memberi tahu guru','Ganti putih dengan warna lain','Jadikan kain baru sebagai alas meja'], 'Pajangan harus benar dan layak; guru dapat membantu menyiapkannya.'),
],
},
2:{
'easy':[
('Apa judul lagu kebangsaan Indonesia?', 'Indonesia Raya', ['Garuda di Dadaku','Hari Merdeka','Naik Delman'], 'Lagu kebangsaan negara Indonesia berjudul Indonesia Raya.'),
('Lagu Indonesia Raya merupakan lagu kebangsaan negara ...', 'Indonesia', ['Malaysia','Jepang','Australia'], 'Indonesia Raya adalah lagu kebangsaan Indonesia.'),
('Saat lagu Indonesia Raya diperdengarkan pada upacara, sikap yang baik adalah ...', 'Bersikap tertib dan menghormati', ['Berteriak mengobrol','Berlari bermain bola','Menyalakan musik lain'], 'Kita menunjukkan hormat dengan bersikap tertib saat lagu kebangsaan.'),
('Di sekolah, kapan murid dapat mendengar lagu kebangsaan?', 'Saat kegiatan upacara bendera', ['Saat bel istirahat saja','Saat pertandingan pribadi di rumah','Hanya ketika sedang tidur'], 'Lagu kebangsaan sering dinyanyikan atau diperdengarkan saat upacara.'),
('Lagu Indonesia Raya menjadi salah satu tanda bahwa kita berasal dari ...', 'Indonesia', ['Sebuah kelompok bermain saja','Satu ruang kelas','Satu keluarga tertentu'], 'Lagu kebangsaan adalah identitas bersama bangsa Indonesia.'),
('Ketika teman menyanyikan lagu kebangsaan, apa yang menunjukkan kita menghargainya?', 'Mendengarkan atau ikut bernyanyi dengan tertib', ['Mengejek suaranya','Menutup telinga sambil berteriak','Mengganggu barisan'], 'Sikap tertib menjaga suasana hormat dan kebersamaan.'),
('Dalam kegiatan resmi sekolah, lagu kebangsaan yang dikenal murid kelas 1 adalah ...', 'Indonesia Raya', ['Balonku','Pelangi-Pelangi','Cicak di Dinding'], 'Indonesia Raya ialah lagu kebangsaan, sedangkan pilihan lain lagu anak.'),
('Jika teman bertanya nama lagu kebangsaan Indonesia, jawaban yang tepat ialah ...', 'Indonesia Raya', ['Bendera Merah Putih','Garuda Pancasila','Bhinneka Tunggal Ika'], 'Indonesia Raya adalah nama lagu, Merah Putih bendera, dan Garuda lambang negara.'),
('Apa yang sebaiknya tidak dilakukan ketika lagu kebangsaan sedang diputar di sekolah?', 'Bermain dan mengganggu teman', ['Berdiri tertib bila diminta guru','Mendengarkan dengan tenang','Mengikuti kegiatan bersama'], 'Mengganggu kegiatan tidak menunjukkan sikap hormat.'),
('Indonesia Raya disebut lagu kebangsaan karena ...', 'Menjadi lagu yang mewakili bangsa Indonesia', ['Dinyanyikan hanya oleh satu orang','Merupakan lagu permainan kelas','Berisi nama semua murid'], 'Lagu kebangsaan menjadi identitas bersama negara.'),
],
'med':[
('Sebelum upacara dimulai, guru meminta barisan tenang karena lagu Indonesia Raya akan diperdengarkan. Apa yang perlu dilakukan anak-anak?', 'Berhenti bermain dan bersiap dengan tertib', ['Tetap berlari di antara barisan','Mengajak teman menyanyi lagu lain','Meninggalkan lapangan tanpa izin'], 'Anak-anak mengikuti arahan guru agar kegiatan berlangsung tertib.'),
('Suara lagu kebangsaan terdengar ketika Damar sedang mengobrol. Apa sikap yang lebih baik?', 'Menghentikan obrolan dan mendengarkan dengan hormat', ['Mengeraskan suara agar terdengar','Mengajak semua orang tertawa','Menutup pengeras suara'], 'Kita memberi perhatian ketika lagu kebangsaan diperdengarkan.'),
('Kelompok Rani akan membuka acara kelas dengan lagu Indonesia Raya. Sikap penonton yang sesuai adalah ...', 'Menjaga suasana tenang dan menghargai yang bernyanyi', ['Menyela dengan teriakan','Berjalan ke depan untuk bercanda','Melempar kertas ke panggung'], 'Pendengar bersikap tertib agar lagu dan penyanyi dihormati.'),
('Saat latihan, Bima belum hafal seluruh lagu. Apa yang tetap dapat ia lakukan?', 'Mendengarkan dengan tertib dan belajar mengikuti bersama guru', ['Membuat lirik sendiri lalu berteriak','Mengejek teman yang bernyanyi','Mengganggu barisan karena belum hafal'], 'Belum hafal bukan alasan mengganggu; ia dapat belajar sambil bersikap hormat.'),
('Lagu kebangsaan diputar di aula sekolah. Seorang murid ingin mengambil pensil yang jatuh di ujung aula. Apa pilihan yang tepat?', 'Bergerak dengan tenang hanya jika perlu, tanpa mengganggu kegiatan', ['Berlari melintasi barisan','Mendorong teman agar cepat','Berteriak memanggil seluruh kelas'], 'Jika perlu bergerak, lakukan dengan tenang dan tidak mengganggu orang lain.'),
('Pada acara kelas ada lagu Indonesia Raya dan lagu permainan. Guru mengajak murid menunjukkan sikap hormat. Kapan sikap tertib itu diperlukan?', 'Saat lagu kebangsaan diperdengarkan', ['Hanya saat lagu permainan dinyanyikan','Tidak pernah saat ada lagu','Hanya jika ada hadiah'], 'Lagu kebangsaan perlu dihormati; kegiatan lain tetap mengikuti aturan yang sesuai.'),
('Tono salah menyebut lagu kebangsaan sebagai Garuda Pancasila. Bagaimana membantunya?', 'Jelaskan bahwa Indonesia Raya adalah lagu, sedangkan Garuda Pancasila lambang negara', ['Menyuruhnya diam tanpa penjelasan','Mengatakan semua nama itu sama','Mengganti judul lagu dengan nama lambang'], 'Indonesia Raya adalah lagu kebangsaan; Garuda Pancasila adalah lambang negara.'),
('Saat upacara, beberapa anak di barisan belakang bercanda sehingga teman sulit mendengar lagu. Apa tindakan yang tepat?', 'Mengingatkan dengan sopan lalu kembali mendengarkan', ['Membalas bercanda lebih keras','Mendorong mereka','Menertawakan teman yang terganggu'], 'Pengingat santun menjaga ketertiban tanpa membuat suasana makin gaduh.'),
('Nisa diminta menggambar kegiatan yang cocok ketika lagu kebangsaan diperdengarkan. Adegan mana yang tepat?', 'Murid mengikuti upacara dengan tertib', ['Murid berebut bola di tengah barisan','Murid membuang sampah ke panggung','Murid mematikan pengeras suara'], 'Upacara merupakan salah satu kegiatan yang memuat lagu kebangsaan.'),
('Teman baru bertanya mengapa murid tidak bermain saat lagu Indonesia Raya diputar. Jawaban sederhana yang tepat adalah ...', 'Karena kita menghormati lagu kebangsaan dan kegiatan bersama', ['Karena bermain selalu dilarang di semua tempat','Karena lagu itu milik guru saja','Karena murid tidak boleh bernyanyi'], 'Sikap tertib menunjukkan hormat pada identitas bangsa dan kegiatan bersama.'),
],
'hard':[
('Barisan sudah siap. Tiba-tiba ada kertas jatuh di dekat kaki Sari ketika Indonesia Raya mulai diputar. Ia ingin mengambilnya. Apa yang paling tepat?', 'Menunggu sampai kegiatan selesai jika kertas itu tidak membahayakan', ['Membungkuk dan berlari ke tempat sampah','Melempar kertas ke depan','Mengajak teman berebut mengambilnya'], 'Jika tidak mendesak, ia dapat mengambilnya setelah lagu agar tetap tertib.'),
('Di aula ada murid yang belum bisa bernyanyi, murid yang suaranya pelan, dan murid yang sudah hafal. Sikap apa yang dapat dilakukan semua murid saat lagu kebangsaan?', 'Mengikuti dengan tertib sesuai kemampuan dan tidak mengganggu teman', ['Hanya yang hafal boleh berada di aula','Yang suaranya pelan harus keluar','Semua harus bernyanyi keras tanpa memperhatikan guru'], 'Setiap murid dapat menghormati lagu dengan tertib; kemampuan bernyanyi berbeda.'),
('Panitia meminta penonton tetap tenang, tetapi seorang teman mengajak Niko bermain tebak-tebakan saat Indonesia Raya diperdengarkan. Apa pilihan terbaik?', 'Menolak ajakan dengan sopan dan menyimak lagu', ['Ikut bermain agar tidak dianggap sombong','Berteriak agar panitia berhenti','Meninggalkan teman sambil mendorong'], 'Menolak dengan baik tetap menjaga persahabatan sekaligus menghormati lagu.'),
('Guru memperdengarkan lagu kebangsaan untuk latihan, bukan upacara. Bagaimana sikap murid?', 'Tetap mendengarkan dengan tertib karena lagunya tetap lagu kebangsaan', ['Boleh mengganggu karena bukan upacara','Mengubah lagu sesuka hati','Meminta teman menutup telinga'], 'Sikap hormat berkaitan dengan lagu kebangsaan, bukan hanya tempat acaranya.'),
('Dua kelompok membuat poster: satu menulis “Indonesia Raya—lagu kebangsaan”, lainnya menulis “Garuda Pancasila—lagu kebangsaan”. Poster mana yang perlu diperbaiki?', 'Poster yang menyebut Garuda Pancasila sebagai lagu kebangsaan', ['Poster Indonesia Raya','Keduanya benar','Tidak ada yang perlu diperbaiki'], 'Indonesia Raya adalah lagu kebangsaan; Garuda Pancasila adalah lambang negara.'),
('Saat acara sekolah, musik berhenti sebentar karena pengeras suara bermasalah. Murid-murid bingung. Apa yang sebaiknya dilakukan?', 'Tetap tenang dan menunggu arahan guru', ['Berteriak ramai-ramai','Membubarkan barisan tanpa izin','Mengejek petugas suara'], 'Tetap tertib sambil menunggu arahan membantu kegiatan berjalan aman.'),
('Raka ingin menghormati lagu tetapi temannya tidak tahu aturan kegiatan. Apa yang paling membantu?', 'Memberi contoh sikap tertib dan menjelaskan dengan ramah', ['Memarahinya di depan semua orang','Mendorongnya supaya berdiri','Mengganggu dia balik'], 'Teladan dan penjelasan ramah lebih membantu daripada mempermalukan teman.'),
('Di kelas, guru menanyakan perbedaan lagu kebangsaan dan lagu kesukaan. Jawaban yang paling tepat?', 'Lagu kebangsaan mewakili negara; lagu kesukaan dapat berbeda bagi tiap orang', ['Semua lagu kesukaan adalah lagu kebangsaan','Lagu kebangsaan hanya disukai guru','Lagu kesukaan harus sama dengan teman'], 'Lagu kebangsaan merupakan identitas bersama, sedangkan kesukaan pribadi bisa beragam.'),
('Mira perlu melintas untuk membantu teman yang merasa kurang sehat saat lagu diperdengarkan. Bagaimana ia sebaiknya bergerak?', 'Meminta izin atau bantuan guru lalu berjalan tenang', ['Berlari sambil berteriak','Meninggalkan teman dan terus bernyanyi','Mendorong barisan agar terbuka'], 'Keselamatan teman perlu dibantu tanpa membuat keributan; mintalah bantuan guru.'),
('Tiga murid memiliki cara berbeda untuk ikut menghormati lagu: bernyanyi pelan, mendengarkan tenang, dan mengobrol keras. Mana yang tidak sesuai?', 'Mengobrol keras hingga mengganggu', ['Bernyanyi pelan dengan tertib','Mendengarkan dengan tenang','Mengikuti arahan guru'], 'Mengobrol keras mengganggu orang lain dan tidak menghormati kegiatan.'),
('Seorang murid menyangka lagu Indonesia Raya hanya boleh dihormati jika ia hafal semua kata. Apa penjelasan yang benar?', 'Ia tetap dapat menghormati dengan bersikap tertib sambil belajar', ['Ia harus meninggalkan kegiatan','Ia boleh bercanda karena belum hafal','Ia harus mengganti kata-katanya'], 'Sikap tertib dapat dilakukan siapa pun, termasuk yang masih belajar lagunya.'),
('Pada saat latihan lagu, satu anak batuk dan perlu minum. Apa sikap teman yang baik?', 'Memberi ruang dan meminta bantuan guru tanpa membuat gaduh', ['Menertawakan anak itu','Menyuruhnya tetap bernyanyi keras','Merebut botol minumnya'], 'Kesehatan teman perlu diperhatikan dengan tenang sambil menjaga kegiatan.'),
('Guru berkata, “Dengarkan lagu kebangsaan dengan baik.” Dua tindakan berikut muncul: memperhatikan lagu dan menirukan suara burung untuk bercanda. Apa pilihan yang sesuai?', 'Memperhatikan lagu', ['Menirukan suara untuk bercanda','Melakukan keduanya bersamaan','Meminta lagu diganti'], 'Mendengarkan adalah cara sederhana menghormati Indonesia Raya.'),
('Teman mengira ia harus berteriak agar dianggap semangat saat lagu kebangsaan. Apa saran yang tepat?', 'Ikuti lagu dengan tertib dan suara yang wajar', ['Berteriak lebih keras dari pengeras suara','Menyanyi lagu lain','Membuat suara lucu'], 'Semangat dapat ditunjukkan tanpa mengganggu atau berteriak.'),
('Sebelum lagu diputar, kelas masih ramai. Apa urutan yang membantu semua siap?', 'Berhenti bermain, mendengarkan arahan guru, lalu mengikuti kegiatan', ['Tetap bermain sampai lagu selesai','Menyalakan musik lain lebih dahulu','Menyuruh teman keluar kelas'], 'Berhenti bermain dan mendengar arahan membuat suasana tertib.'),
('Damar menjadi pembawa acara. Ia lupa judul lagu kebangsaan, tetapi acara akan segera dimulai. Apa cara terbaik?', 'Bertanya singkat kepada guru sebelum menyebut judul yang benar', ['Mengarang judul sendiri','Menyebut nama bendera sebagai judul lagu','Menyalahkan peserta'], 'Memastikan informasi kepada guru mencegah kekeliruan.'),
('Lagu kebangsaan sudah selesai, lalu guru meminta murid kembali duduk. Apa yang menunjukkan mereka mengikuti kegiatan dengan baik?', 'Menunggu lagu selesai, lalu mengikuti arahan guru', ['Duduk dan bermain sebelum lagu selesai','Berlari meninggalkan lapangan','Mengganggu teman yang masih tertib'], 'Menyelesaikan kegiatan dengan tenang dan mengikuti arahan adalah sikap yang baik.'),
('Seorang teman menghormati lagu dengan berdiri, sedangkan teman lain melakukannya dengan mendengarkan sesuai arahan guru. Apa yang sebaiknya dinilai?', 'Keduanya menunjukkan hormat jika mengikuti aturan kegiatan dengan tertib', ['Hanya satu cara boleh dilakukan di semua keadaan','Yang mendengar pasti tidak hormat','Yang berdiri boleh mengganggu'], 'Kegiatan dan arahan guru menentukan sikap; inti utamanya tertib dan hormat.'),
('Saat lagu diputar di lapangan, angin menerbangkan topi seorang anak ke dekat barisan. Apa tindakan aman?', 'Minta bantuan guru setelah memastikan tidak mengganggu kegiatan', ['Menyelinap berlari di depan barisan','Melempar benda ke arah topi','Mendorong teman agar mengambilnya'], 'Barang yang terbang dapat diambil dengan aman dan mengikuti arahan guru.'),
('Kelompok membuat aturan penonton: tidak berteriak, mendengarkan lagu, dan memberi ruang bagi yang sakit. Mana alasan aturan itu paling sesuai?', 'Agar lagu dihormati dan semua orang merasa aman', ['Agar hanya ketua kelas boleh mendengar','Agar acara cepat selesai tanpa peserta','Agar murid tidak boleh menyukai lagu lain'], 'Aturan membantu menjaga hormat, ketertiban, dan keselamatan bersama.'),
],
},
3:{
'easy':[
('Lambang negara Indonesia bernama ...', 'Garuda Pancasila', ['Merah Putih','Indonesia Raya','Bhinneka Tunggal Ika'], 'Garuda Pancasila adalah lambang negara Indonesia.'),
('Simbol bintang pada perisai Garuda Pancasila berada pada sila ke ...', 'Satu', ['Dua','Tiga','Lima'], 'Bintang merupakan simbol sila pertama.'),
('Simbol rantai pada perisai menunjukkan sila ke ...', 'Dua', ['Satu','Tiga','Empat'], 'Rantai merupakan simbol sila kedua.'),
('Pohon beringin menjadi simbol sila ke ...', 'Tiga', ['Satu','Dua','Lima'], 'Pohon beringin melambangkan sila ketiga.'),
('Kepala banteng merupakan simbol sila ke ...', 'Empat', ['Satu','Dua','Lima'], 'Kepala banteng adalah simbol sila keempat.'),
('Padi dan kapas menjadi simbol sila ke ...', 'Lima', ['Satu','Tiga','Empat'], 'Padi dan kapas adalah simbol sila kelima.'),
('Di mana kita dapat melihat simbol-simbol sila Pancasila pada lambang negara?', 'Pada perisai di dada Garuda', ['Pada sayap burung saja','Pada kaki meja','Di balik bendera Merah Putih'], 'Lima simbol sila ditampilkan pada perisai Garuda Pancasila.'),
('Burung pada lambang negara Indonesia adalah ...', 'Garuda', ['Elang laut','Merpati putih','Ayam jantan'], 'Lambang negara Indonesia menampilkan Garuda Pancasila.'),
('Simbol yang berbentuk bintang pada perisai adalah lambang sila ...', 'Pertama', ['Kedua','Keempat','Kelima'], 'Bintang ditempatkan sebagai simbol sila pertama.'),
('Simbol sila kelima mudah dikenali dari gambar ...', 'Padi dan kapas', ['Rantai','Pohon beringin','Kepala banteng'], 'Padi dan kapas menandai sila kelima.'),
],
'med':[
('Pada kartu belajar, Intan melihat gambar rantai. Jika ia memasangkan gambar dengan nomor sila, nomor mana yang dipilih?', 'Sila kedua', ['Sila pertama','Sila ketiga','Sila kelima'], 'Rantai adalah simbol sila kedua.'),
('Guru menunjukkan bintang, pohon beringin, dan kepala banteng. Simbol yang berpasangan dengan sila ketiga adalah ...', 'Pohon beringin', ['Bintang','Kepala banteng','Padi dan kapas'], 'Pohon beringin adalah simbol sila ketiga.'),
('Saat menyusun gambar perisai, Raka menaruh padi dan kapas pada bagian sila keempat. Apa yang perlu ia lakukan?', 'Memindahkan padi dan kapas ke simbol sila kelima', ['Mengganti kepala banteng menjadi sila kelima','Memindahkan semua gambar ke bendera','Membiarkannya karena urutan tidak penting'], 'Padi dan kapas merupakan simbol sila kelima, bukan keempat.'),
('Satu kartu menampilkan kepala banteng dan kartu lain bertuliskan “sila empat”. Pasangan itu ...', 'Sesuai', ['Tidak sesuai; kepala banteng sila dua','Tidak sesuai; kepala banteng sila satu','Tidak sesuai; kepala banteng sila lima'], 'Kepala banteng menjadi lambang sila keempat.'),
('Dari bintang dan rantai, mana yang menjadi simbol sila pertama?', 'Bintang', ['Rantai','Keduanya sila lima','Tidak ada yang termasuk simbol'], 'Bintang merupakan simbol sila pertama.'),
('Hana ingin mencari lambang sila ketiga pada Garuda. Gambar mana yang perlu ia cari?', 'Pohon beringin', ['Padi dan kapas','Bintang','Rantai'], 'Pohon beringin menunjukkan sila ketiga.'),
('Lambang negara dan bendera sama-sama simbol Indonesia. Mana pasangan yang benar?', 'Garuda Pancasila adalah lambang negara; Merah Putih adalah bendera', ['Garuda Pancasila adalah lagu; Merah Putih adalah sila','Indonesia Raya adalah perisai; Garuda adalah warna','Semua nama itu berarti bendera'], 'Garuda Pancasila dan Merah Putih memiliki nama serta bentuk yang berbeda.'),
('Damar menemukan lima gambar: bintang, rantai, beringin, banteng, padi-kapas. Berapa gambar yang menjadi simbol pada perisai Pancasila?', 'Lima', ['Dua','Tiga','Empat'], 'Ada lima simbol, satu untuk setiap sila.'),
('Pada gambar perisai ada bintang, rantai, beringin, banteng, serta padi dan kapas. Gambar mana yang harus dicocokkan dengan sila kelima?', 'Padi dan kapas', ['Bintang','Rantai','Pohon beringin'], 'Simbol sila kelima adalah padi dan kapas.'),
('Dua anak menyebut simbol sila kedua: seorang memilih rantai, seorang memilih bintang. Siapa yang benar?', 'Anak yang memilih rantai', ['Anak yang memilih bintang','Keduanya benar untuk sila dua','Tidak ada yang benar'], 'Rantai adalah simbol sila kedua; bintang adalah simbol sila pertama.'),
],
'hard':[
('Pada papan, simbol sila pertama sampai keempat sudah terpasang: bintang, rantai, beringin, banteng. Simbol yang melengkapi urutan sila kelima ialah ...', 'Padi dan kapas', ['Bintang','Rantai','Pohon beringin'], 'Padi dan kapas melengkapi urutan sebagai simbol sila kelima.'),
('Mira mengingat dua petunjuk: simbol itu tumbuhan, dan berada pada sila ketiga. Gambar yang ia cari adalah ...', 'Pohon beringin', ['Padi dan kapas','Bintang','Kepala banteng'], 'Petunjuk sila ketiga menunjuk pohon beringin, bukan padi dan kapas di sila kelima.'),
('Kartu sila kedua tertukar dengan kartu simbol sila pertama. Agar benar, pasangan mana yang harus dibuat?', 'Sila satu–bintang dan sila dua–rantai', ['Sila satu–rantai dan sila dua–bintang','Sila satu–padi dan sila dua–banteng','Sila satu–beringin dan sila dua–kapas'], 'Bintang untuk sila pertama; rantai untuk sila kedua.'),
('Reno melihat sebuah simbol berkaki empat dengan tanduk pada kartu. Ia juga tahu simbol itu milik sila keempat. Nama simbol yang paling sesuai adalah ...', 'Kepala banteng', ['Pohon beringin','Padi dan kapas','Rantai'], 'Kepala banteng adalah lambang sila keempat.'),
('Ada dua kartu tanaman: satu pohon besar dan satu gambar padi bersama kapas. Jika tugasnya mencari simbol sila kelima, kartu mana dipilih?', 'Gambar padi dan kapas', ['Pohon besar','Keduanya simbol sila pertama','Tidak satu pun karena tanaman bukan simbol'], 'Padi dan kapas menandai sila kelima; pohon beringin untuk sila ketiga.'),
('Pada perisai, gambar bintang berada paling atas. Apakah letak paling atas itu yang membuatnya menjadi simbol sila pertama?', 'Tidak; bintang memang simbol sila pertama, bukan karena posisinya paling atas saja', ['Ya, semua gambar paling atas pasti sila pertama','Tidak; bintang selalu simbol sila kelima','Ya, karena bintang adalah lambang negara lain'], 'Pasangan simbol dan sila dikenali dari lambangnya, bukan sekadar letak paling atas.'),
('Kirana harus memilih satu lambang yang bukan nama gambar di perisai Pancasila. Pilihan mana yang bukan simbol sila?', 'Bendera Merah Putih', ['Bintang','Rantai','Kepala banteng'], 'Merah Putih adalah bendera negara; tiga pilihan lain merupakan simbol sila.'),
('Empat kelompok sudah memegang simbol bintang, rantai, beringin, dan banteng. Mereka hendak mewakili kelima sila tanpa ada yang sama. Apa yang masih dibutuhkan?', 'Padi dan kapas untuk sila kelima', ['Bintang kedua untuk sila kelima','Bendera Merah Putih','Lagu Indonesia Raya'], 'Simbol yang belum diwakili adalah padi dan kapas.'),
('Seorang murid berkata bahwa Garuda adalah nama lagu karena pernah mendengar “Garuda Pancasila”. Apa penjelasan yang benar?', 'Garuda Pancasila adalah lambang negara; lagu kebangsaan Indonesia Raya', ['Garuda Pancasila adalah bendera; lagu kebangsaan Merah Putih','Garuda adalah sila kelima','Keduanya nama lagu yang sama'], 'Lambang negara dan lagu kebangsaan adalah dua hal yang berbeda.'),
('Urutan kartu simbol yang diminta guru adalah sila 2, sila 4, lalu sila 5. Susunan yang tepat ialah ...', 'Rantai, kepala banteng, padi dan kapas', ['Bintang, pohon beringin, rantai','Padi dan kapas, bintang, pohon beringin','Kepala banteng, rantai, bintang'], 'Sila kedua–rantai, sila keempat–kepala banteng, sila kelima–padi dan kapas.'),
('Tiga simbol tersisa di meja: bintang, padi-kapas, dan pohon beringin. Jika tempat kosong bertuliskan sila ketiga, pilihan yang tepat adalah ...', 'Pohon beringin', ['Bintang','Padi dan kapas','Ketiganya harus ditaruh bersama'], 'Pohon beringin adalah simbol sila ketiga.'),
('Jati menemukan gambar rantai pada bahan belajar. Ia ingin mengetahui apakah itu simbol sila pertama atau kedua. Apa cara yang paling tepat?', 'Cocokkan dengan kartu pasangan simbol dan sila: rantai untuk sila kedua', ['Tentukan dari warna bajunya','Tebak berdasarkan ukuran gambar','Tanya teman yang paling cepat menjawab tanpa melihat'], 'Pasangan yang dipelajari adalah rantai–sila kedua.'),
('Sebuah perisai latihan memuat bintang, rantai, beringin, banteng, dan gambar kapas saja. Bagian yang kurang lengkap adalah ...', 'Simbol sila kelima perlu memperlihatkan padi dan kapas', ['Simbol sila pertama harus diganti rantai','Simbol sila ketiga harus jadi bendera','Tidak ada bagian yang perlu diperiksa'], 'Simbol sila kelima berupa padi dan kapas, bukan kapas saja.'),
('Dua gambar berbeda: satu menunjukkan kepala banteng, satu menunjukkan pohon beringin. Jika petunjuknya “sila yang gambarnya hewan”, mana yang dipilih?', 'Kepala banteng', ['Pohon beringin','Keduanya tanaman','Keduanya simbol sila pertama'], 'Banteng adalah hewan; simbol tersebut berkaitan dengan sila keempat.'),
('Pada kartu tidak tertulis nomor sila. Gambar rantai tampak, lalu ada daftar pilihan: sila 1, sila 2, sila 5. Pilihan mana yang didukung oleh simbol itu?', 'Sila 2', ['Sila 1','Sila 5','Ketiganya sama'], 'Rantai menunjukkan sila kedua.'),
('Bima menempel bintang pada sila kelima dan padi-kapas pada sila pertama. Bagaimana memperbaiki dua pasangan itu?', 'Tukar keduanya: bintang ke sila satu, padi-kapas ke sila lima', ['Tukar dengan rantai dan banteng','Hapus seluruh simbol','Biarkan sebab semua simbol dapat dipertukarkan'], 'Bintang adalah sila pertama dan padi-kapas sila kelima.'),
('Tugas kelompok meminta membedakan “nama lambang negara” dan “simbol sila”. Jawaban manakah yang paling teliti?', 'Garuda Pancasila adalah lambang negara; bintang, rantai, dan lainnya adalah simbol sila', ['Bintang adalah lagu kebangsaan','Merah Putih adalah gambar sila keempat','Indonesia Raya adalah lambang di dada Garuda'], 'Garuda menjadi lambang negara dan perisainya memuat simbol-simbol sila.'),
('Seseorang mengingat “padi dan kapas” tetapi lupa apakah nomor tiga atau lima. Petunjuk lain mengatakan simbol itu melengkapi urutan terakhir. Nomor yang tepat adalah ...', 'Lima', ['Satu','Dua','Tiga'], 'Padi dan kapas adalah simbol sila kelima.'),
('Dalam permainan mencocokkan, ada empat pasangan benar dan satu pasangan salah: bintang–1, rantai–2, beringin–3, banteng–4, padi-kapas–4. Pasangan mana perlu diperbaiki?', 'Padi dan kapas harus dipasangkan dengan sila 5', ['Bintang harus dipasangkan dengan sila 2','Rantai harus dipasangkan dengan sila 3','Beringin harus dipasangkan dengan sila 1'], 'Padi dan kapas adalah simbol sila kelima.'),
('Guru menyebut “simbol di perisai” dan “burung yang menjadi lambang negara”. Apa jawaban yang membedakan keduanya?', 'Simbol sila ada pada perisai; burung pada lambang negara adalah Garuda', ['Keduanya adalah lagu Indonesia Raya','Simbol sila adalah bendera; burungnya Merah Putih','Tidak ada perbedaan sama sekali'], 'Perisai memuat simbol-simbol sila, sedangkan Garuda adalah burung pada lambang negara.'),
],
},
}

# To keep the authoring auditable and complete, the remaining six curriculum units
# are generated below from explicit learning targets, concrete situations, and keys.
DATA.update({
4:{
'easy':[
('Adik kesulitan merapikan balok yang jatuh. Sikap yang baik adalah ...','Membantu adik',['Menertawakan adik','Menyembunyikan balok','Menyuruh adik menyerah'],'Membantu anggota keluarga menunjukkan sikap peduli.'),
('Kakak sedang bercerita. Apa sikap yang menghargainya?','Mendengarkan dengan baik',['Memotong cerita terus-menerus','Menutup telinga sambil mengejek','Merebut barangnya'],'Mendengarkan menunjukkan kita menghargai orang yang berbicara.'),
('Ibu membawa beberapa kantong belanja. Jika diminta dan aman, Bima dapat ...','Membantu membawa kantong yang ringan',['Menarik semua kantong dari tangan ibu','Membiarkan barang jatuh sambil tertawa','Menyebarkan belanjaan'],'Bantuan sederhana meringankan pekerjaan keluarga.'),
('Kakak dan adik sama-sama ingin memakai satu krayon. Apa tindakan yang baik?','Bergantian memakai krayon',['Merebutnya lebih dahulu','Menyembunyikan krayon','Melarang adik menggambar selamanya'],'Bergantian adalah cara adil saat memakai barang bersama.'),
('Nenek sedang beristirahat. Sikap yang menjaga kenyamanannya adalah ...','Berbicara dengan suara pelan',['Menjerit dekat telinganya','Menyalakan suara sangat keras','Melompat di samping tempat tidurnya'],'Suara pelan membantu orang yang sedang beristirahat.'),
('Keluarga akan makan bersama. Apa yang dapat dilakukan anak untuk membantu?', 'Menyiapkan alat makan sesuai arahan',['Melempar sendok ke meja','Menyembunyikan piring','Mengotori makanan'],'Menyiapkan alat makan dengan arahan merupakan bantuan yang aman.'),
('Kakak mendapat giliran bercerita lebih dahulu. Apa yang dilakukan adik sambil menunggu?', 'Menunggu giliran dengan tenang',['Memaksa kakak berhenti','Berteriak agar didahulukan','Menyobek kertas cerita'],'Menunggu giliran membuat semua anggota keluarga mendapat kesempatan.'),
('Ayah tidak menemukan kacamata yang biasa diletakkan di meja. Sikap peduli yang dapat dilakukan adalah ...','Membantu mencari sambil bertanya dengan sopan',['Menyembunyikan kacamata','Menyalahkan ayah','Membiarkannya terinjak'],'Menolong mencari barang adalah bentuk kepedulian.'),
('Saat saudara sedang sedih, tindakan yang baik ialah ...','Menanyakan kabarnya dan menemani jika ia mau',['Mengejeknya agar berhenti sedih','Memaksa mengambil barangnya','Meninggalkannya sambil tertawa'],'Menunjukkan perhatian dapat membuat saudara merasa didukung.'),
('Mainan bersama sudah selesai dipakai. Agar ruang keluarga nyaman, anak sebaiknya ...','Mengembalikan mainan ke tempatnya',['Meninggalkannya di jalan','Melemparkannya ke kamar orang lain','Menyembunyikannya di bawah karpet'],'Mengembalikan barang bersama merupakan tanggung jawab keluarga.'),
],
'med':[
('Rara ingin bercerita, tetapi kakaknya sedang menyelesaikan kalimat. Bagaimana Rara menunjukkan hormat?', 'Menunggu kakak selesai lalu berbicara bergantian',['Berteriak menutupi suara kakak','Menarik bukunya','Pergi sambil membanting pintu'],'Menunggu giliran memberi kesempatan kakak menyampaikan pikirannya.'),
('Dua saudara ingin duduk di kursi yang sama. Ada kursi lain yang aman di dekatnya. Apa jalan yang baik?', 'Menyepakati giliran atau memakai kursi lain',['Mendorong saudara dari kursi','Merebut kursi tanpa bicara','Merusak kursi agar tak dipakai'],'Berunding atau memilih kursi lain mencegah pertengkaran.'),
('Kakek meminta bantuan mengambilkan air, tetapi gelas berada dekat kompor panas. Apa yang sebaiknya dilakukan anak?', 'Memanggil orang dewasa untuk mengambilkannya',['Meraih gelas melewati api sendiri','Mematikan kompor tanpa izin','Membiarkan kakek kehausan sambil tertawa'],'Menolong perlu tetap aman; orang dewasa membantu mengambil gelas dekat kompor.'),
('Adik belum bisa memasang puzzle. Kakaknya sudah selesai. Pilihan yang membantu adik belajar adalah ...','Menunjukkan satu petunjuk lalu membiarkan adik mencoba',['Menyelesaikan semuanya tanpa bertanya','Menyembunyikan kepingan puzzle','Mengatakan adik pasti tidak bisa'],'Petunjuk kecil membantu tanpa mengambil alih seluruh pekerjaan.'),
('Saat membereskan meja, semua orang mendapat tugas. Hana selesai lebih dulu. Apa yang paling berguna?', 'Bertanya apakah ada bantuan lain yang diperlukan',['Menyuruh orang lain mengerjakan bagiannya','Mengacak barang yang sudah rapi','Langsung meninggalkan meja penuh barang'],'Menawarkan bantuan membuat kerja bersama lebih lancar.'),
('Adik tidak sengaja menumpahkan air. Apa tanggapan yang baik?', 'Membantu mengeringkan dan mengingatkan agar berhati-hati',['Mengejek lalu membiarkan lantai licin','Mendorongnya berjalan di atas genangan','Menyalahkan tanpa membantu'],'Membersihkan genangan mengurangi bahaya dan mengingatkan dengan baik.'),
('Kakak meminjam pensil Raka dan lupa mengembalikannya. Bagaimana Raka dapat menyelesaikannya dengan baik?', 'Meminta pensilnya kembali dengan sopan',['Mengambil barang lain milik kakak sebagai balasan','Berteriak dan merusak pensil','Tidak pernah bicara lagi kepada kakak'],'Permintaan sopan menyampaikan kebutuhan tanpa membalas dengan tindakan buruk.'),
('Keluarga ingin menentukan permainan malam ini. Satu anak mengusulkan kartu, yang lain ingin menggambar. Apa cara adil?', 'Mendengarkan usul lalu menyepakati pilihan atau bergiliran',['Mengikuti anak yang berteriak paling keras','Membatalkan semua permainan','Menyembunyikan kartu dan alat gambar'],'Mendengarkan dan membuat kesepakatan memberi ruang bagi semua.'),
('Ibu sedang berbicara di telepon. Anak perlu bertanya tentang jadwal. Apa yang sebaiknya dilakukan?', 'Menunggu sebentar atau memberi tanda tanpa berteriak',['Merebut telepon','Berteriak dekat telinga ibu','Memutus telepon tanpa izin'],'Menunggu atau memberi isyarat sopan menghargai percakapan.'),
('Kakak memakai alat gambar milik bersama. Adik ingin memakainya juga. Apa langkah yang tepat?', 'Bertanya kapan kakak selesai lalu menunggu giliran',['Mengambil paksa dari tangan kakak','Menyembunyikan semua alat','Mencoret gambar kakak'],'Kesepakatan giliran membuat penggunaan barang bersama lebih adil.'),
],
'hard':[
('Keluarga akan berangkat. Adik belum menemukan sepatu, sementara ibu sedang menggendong bayi dan kakak menyiapkan tas. Apa bantuan yang aman untuk Bima?', 'Membantu adik mencari sepatu tanpa mengganggu bayi atau barang kakak',['Menggendong bayi sambil berlari ke luar','Mengambil tas kakak lalu menyembunyikannya','Menyalahkan adik dan pergi sendiri'],'Bima memilih bantuan yang sesuai kemampuannya dan tidak membahayakan orang lain.'),
('Satu potong kue tersisa. Kakak belum mendapat bagian dan adik berkata ia masih lapar. Apa penyelesaian yang paling baik?', 'Bicarakan bersama orang dewasa cara membagi atau mencari tambahan',['Adik mengambilnya diam-diam','Kakak memaksa adik menyerahkan semua','Membuang kue agar tak ada yang mendapat'],'Berbicara bersama membantu mencari pembagian yang adil tanpa merebut atau membuang.'),
('Tono sedang membaca, sedangkan adiknya mengajak bermain. Adik belum tahu Tono perlu menyelesaikan satu halaman. Apa respons yang menghargai keduanya?', 'Tono menjelaskan dengan lembut kapan ia selesai, lalu mengajak bermain',['Tono merobek buku adik','Adik terus mengganggu sampai Tono marah','Tono berteriak dan pergi tanpa penjelasan'],'Penjelasan tenang menyampaikan kebutuhan Tono sekaligus memberi waktu untuk bermain bersama.'),
('Nenek meminta Rani menyimpan obat di meja tinggi. Rani tidak dapat menjangkaunya dan ada adik kecil di dekat meja. Apa keputusan paling bijak?', 'Memanggil orang dewasa agar obat disimpan dengan aman',['Memanjat kursi sambil menggendong adik','Memberikan obat kepada adik','Menyembunyikan obat di lantai'],'Obat perlu dijauhkan dari anak kecil; orang dewasa harus membantu.'),
('Dua anggota keluarga sedang berbicara dan keduanya ingin didengar. Cara mana yang menjaga percakapan tetap baik?', 'Bergantian berbicara dan mendengarkan sampai selesai',['Berbicara bersamaan makin keras','Meninggalkan ruangan sambil marah','Meminta satu orang tidak boleh bicara lagi'],'Bergiliran memungkinkan kedua orang menyampaikan pikiran.'),
('Saat bermain, Bima menang dan adiknya kalah. Adik tampak kecewa. Apa yang paling menunjukkan kasih sayang?', 'Menghibur adik dan mengajaknya bermain lagi dengan aturan yang sama',['Mengejek kekalahannya','Mengubah aturan agar adik selalu kalah','Menyembunyikan alat permainan'],'Menghibur teman bermain dan menjaga aturan menunjukkan sikap baik.'),
('Ayah meminta Sari menyapu remah, tetapi ia melihat lantai basah dekat stopkontak. Apa urutan tindakan aman?', 'Memberi tahu ayah tentang lantai basah, lalu menunggu bantuan sebelum menyapu dekat situ',['Menyapu air ke stopkontak','Menyentuh kabel dengan tangan basah','Menutup genangan dengan kertas lalu berlari'],'Air dekat listrik berbahaya; orang dewasa perlu menangani sebelum pekerjaan dilanjutkan.'),
('Kakak lupa mengembalikan buku pinjaman. Raka membutuhkan buku itu untuk belajar. Apa cara menyelesaikan masalah sambil menjaga hubungan?', 'Mengingatkan kakak dengan jelas dan sopan bahwa buku dibutuhkan',['Mengambil semua buku kakak','Mencoret bukunya sebagai balasan','Menyembunyikan buku keluarga'],'Mengingatkan dengan sopan menyelesaikan kebutuhan tanpa membalas dengan merusak.'),
('Ibu meminta bantuan merapikan ruang tamu. Hana memilih menyusun bantal, sedangkan adik ingin mengangkat meja berat. Apa pembagian yang tepat?', 'Hana merapikan bantal dan meminta orang dewasa menangani meja berat',['Membiarkan adik mengangkat meja sendirian','Hana mengangkat meja berat sambil berlari','Mereka mendorong meja dekat tangga'],'Pekerjaan ringan dapat dilakukan anak; benda berat perlu bantuan orang dewasa.'),
('Saat keluarga berdiskusi, usul Mira belum dipilih. Apa cara yang menunjukkan ia tetap menghormati kesepakatan?', 'Mendengarkan alasan pilihan bersama dan ikut menjalankannya',['Membatalkan kegiatan diam-diam','Berteriak sampai usulnya diterima','Mengganggu orang yang berbeda pendapat'],'Menghormati kesepakatan bersama tidak berarti semua usul harus menang.'),
('Adik ingin meminjam boneka yang sedang dipakai kakak. Kakak masih bermain sebentar lagi. Apa kesepakatan yang masuk akal?', 'Kakak memberi tahu kapan selesai, kemudian adik mendapat giliran',['Adik merebut boneka sekarang','Kakak melarang adik memakai selamanya','Boneka dibuang agar tidak diperebutkan'],'Gilirannya jelas dan kedua anak dapat menggunakan barang bersama.'),
('Keluarga sedang membersihkan rumah. Niko melihat nenek membawa keranjang penuh, tetapi ia juga sedang menjaga adik di dekat tangga. Apa langkah paling tepat?', 'Meminta orang dewasa lain membantu nenek dan tetap menjaga adik aman',['Meninggalkan adik sendirian di tangga','Membawa keranjang berat sambil menggendong adik','Menyuruh nenek berlari sendiri'],'Niko perlu mencari bantuan agar nenek ditolong dan adik tetap aman.'),
('Rani ingin meminta maaf karena tidak sengaja merusak gambar kakak. Apa tindakan yang paling bertanggung jawab?', 'Mengakui kesalahan, meminta maaf, lalu menawarkan membantu memperbaiki',['Menyembunyikan gambar dan menyalahkan adik','Mengatakan gambar itu memang jelek','Merobek gambar lain supaya sama'],'Mengakui dan mencoba memperbaiki kesalahan merupakan sikap bertanggung jawab.'),
('Kakak ingin belajar tenang; adik ingin memainkan drum mainan. Mereka berada di kamar yang sama. Apa jalan keluar yang baik?', 'Buat waktu bermain bergantian atau pindah ke tempat yang tidak mengganggu',['Adik harus membuang drum','Kakak merusak mainan','Keduanya berteriak lebih keras'],'Kesepakatan waktu atau tempat menghargai kebutuhan keduanya.'),
('Saat makan bersama, Damar melihat piring nenek jauh dari jangkauan. Ia dapat membantu tanpa membuat suasana terganggu dengan cara ...', 'Menawarkan mengambilkan piring atau meminta izin sebelum membantu',['Menarik taplak meja agar piring mendekat','Menyodorkan piring sambil berlari','Mengambil makanan dari piring nenek tanpa bertanya'],'Menawarkan bantuan dan meminta izin menunjukkan perhatian serta hormat.'),
('Kakak sedang kesal setelah bermain. Adik ingin bertanya tetapi khawatir membuatnya makin marah. Apa yang paling baik?', 'Menunggu sampai kakak lebih tenang lalu bertanya dengan suara lembut',['Memaksa kakak menjawab saat itu juga','Mengejeknya agar segera tersenyum','Mengambil barang kakak tanpa izin'],'Memilih waktu dan cara bicara yang baik membantu percakapan berlangsung tenang.'),
('Semua anggota keluarga mendapat tugas kecil. Pekerjaan Mira selesai, tetapi pekerjaan adiknya masih banyak. Apa yang patut ia lakukan?', 'Menawarkan bantuan setelah memastikan tugasnya sendiri sudah beres',['Meninggalkan semua pekerjaan begitu saja','Mengambil alih sambil memarahi adik','Mengacak tugas orang lain'],'Menawarkan bantuan setelah tanggung jawab sendiri selesai menjaga kerja sama.'),
('Adik salah memahami aturan permainan dan teman-teman mulai kesal. Apa yang bisa dilakukan kakak?', 'Menjelaskan aturan dengan sabar lalu mengulang permainan bersama',['Mengeluarkan adik tanpa penjelasan','Mengubah aturan diam-diam agar kakak menang','Menertawakan adik di depan keluarga'],'Penjelasan sabar membantu adik memahami aturan dan kembali ikut bermain.'),
('Ibu sedang membawa minuman panas. Anak ingin membantu membuka pintu. Apa bantuan yang aman?', 'Membukakan pintu sambil memberi jalan tanpa menyentuh minuman panas',['Mengambil gelas panas dari tangan ibu','Berlari di depan ibu','Menutup pintu dengan keras'],'Anak dapat membantu membuka jalan; minuman panas tetap dipegang orang dewasa.'),
('Pada akhir hari, mainan bersama berserakan. Satu anak lelah dan satu anak masih kuat. Apa rencana yang adil?', 'Mulai merapikan bersama sesuai kemampuan, lalu minta bantuan bila perlu',['Memaksa yang lelah mengerjakan semuanya','Meninggalkan mainan agar orang lain tersandung','Menyembunyikan mainan milik bersama'],'Setiap anggota berkontribusi sesuai kemampuan dan menjaga rumah tetap aman.'),
],
},
5:{
'easy':[
('Aturan dibuat untuk membantu keluarga hidup ...','Tertib dan aman',['Selalu berebut','Saling mengganggu','Tidak peduli satu sama lain'],'Aturan membantu kegiatan bersama berjalan tertib dan aman.'),
('Jika keluarga menyepakati sepatu disimpan di rak, setelah pulang anak sebaiknya ...','Meletakkan sepatu di rak',['Meninggalkannya di tengah jalan','Menyembunyikan sepatu saudara','Melempar sepatu ke dapur'],'Mengikuti kesepakatan menjaga rumah tetap rapi.'),
('Sebelum menyeberang jalan bersama keluarga, anak sebaiknya ...','Berpegangan pada orang dewasa dan mengikuti arahannya',['Berlari sendiri tanpa melihat','Mendorong saudara ke jalan','Menyeberang sambil bermain bola'],'Anak kelas 1 perlu didampingi dan mengikuti arahan orang dewasa di jalan.'),
('Di kelas, aturan mendengarkan saat teman berbicara membantu kita ...','Memahami dan menghargai teman',['Membuat semua suara lebih gaduh','Memotong semua cerita','Membuat teman takut bertanya'],'Mendengarkan membantu percakapan berlangsung baik.'),
('Setelah selesai membaca buku pinjaman kelas, tindakan yang tepat ialah ...','Mengembalikannya ke tempat yang disepakati',['Menyelipkannya di bawah meja','Membawanya pulang tanpa izin','Mencoret halamannya'],'Barang bersama perlu dijaga dan dikembalikan.'),
('Ketika bermain permainan yang memiliki aturan giliran, anak sebaiknya ...','Menunggu giliran',['Merebut semua alat','Mengubah aturan saat kalah','Melarang teman ikut bermain'],'Menunggu giliran membuat permainan berlangsung adil.'),
('Jika belum memahami aturan rumah, anak dapat ...','Bertanya kepada orang tua atau pengasuh',['Menebak lalu marah-marah','Menyuruh adik menentukan sendiri','Mengabaikan semua aturan'],'Bertanya membantu anak mengetahui aturan dengan jelas.'),
('Sebelum makan, keluarga meminta anak mencuci tangan. Tujuannya antara lain menjaga ...','Kebersihan diri',['Mainan tetap baru','Lampu tetap menyala','Sepatu tidak basah'],'Mencuci tangan merupakan kebiasaan bersih sebelum makan.'),
('Di kelas ada kesepakatan merapikan alat gambar setelah dipakai. Siapa yang ikut bertanggung jawab?', 'Anak yang memakai alat gambar',['Hanya petugas sekolah','Hanya teman yang tidak memakainya','Tidak ada yang bertanggung jawab'],'Pengguna alat ikut mengembalikan dan merapikannya.'),
('Aturan tidur yang berlaku di satu keluarga sebaiknya ...','Diketahui dan diikuti anggota keluarga itu',['Dipaksakan sama persis ke semua keluarga','Diubah diam-diam setiap malam','Dilanggar agar cepat pagi'],'Setiap keluarga dapat memiliki kesepakatan yang berbeda; anggota keluarga mengikuti kesepakatannya.'),
],
'med':[
('Keluarga Raka sepakat mainan dibereskan sebelum tidur. Raka masih ingin bermain, tetapi sudah waktunya beristirahat. Apa yang perlu ia lakukan?', 'Merapikan mainan lebih dahulu lalu bersiap tidur',['Meninggalkan mainan di lantai','Menyuruh adik merapikan semua','Menyembunyikan mainan di lemari tertutup'],'Raka mengikuti urutan aturan yang disepakati keluarganya.'),
('Kelompok kelas berbagi gunting dengan aturan satu anak memakai lalu mengembalikan. Giliran Hana selesai. Apa langkah berikutnya?', 'Mengembalikan gunting agar teman berikutnya dapat memakai',['Membawa gunting ke rumah','Menyimpan gunting di tas','Memotong kertas teman tanpa izin'],'Mengembalikan alat membuat aturan giliran berjalan.'),
('Di perpustakaan, ada aturan berbicara pelan. Damar ingin memanggil temannya di ujung ruangan. Apa cara yang sesuai?', 'Mendekat dan berbicara pelan',['Berteriak dari tempat duduk','Mengetuk rak buku keras-keras','Menyuruh semua orang diam dengan teriakan'],'Berbicara pelan menjaga kenyamanan orang yang membaca.'),
('Sebelum bermain di halaman, guru meminta murid berbaris dan menunggu arahan. Mengapa mereka tidak langsung berlari?', 'Agar kegiatan dimulai tertib dan semua tahu tempat bermain',['Karena murid tidak boleh bermain','Agar satu anak bisa bermain sendiri','Supaya barisan menghalangi pintu'],'Menunggu arahan membantu menjaga keamanan dan ketertiban.'),
('Keluarga Tia punya aturan menutup keran setelah mencuci tangan. Tia melihat keran masih mengalir. Apa tindakannya?', 'Menutup keran dan memastikan tidak ada yang kesulitan memakainya',['Membiarkan air terus mengalir','Mendorong adik mendekati keran','Membuka keran lain'],'Menutup keran mengikuti aturan dan menghemat air.'),
('Aturan kelas meminta murid mengangkat tangan jika ingin berbicara. Bima punya jawaban, sedangkan temannya sedang berbicara. Apa yang tepat?', 'Menunggu lalu mengangkat tangan',['Memotong pembicaraan teman','Berteriak lebih keras','Mengambil buku teman agar diperhatikan'],'Mengangkat tangan dan menunggu memberi giliran kepada teman.'),
('Anak melihat aturan di rumahnya berbeda dari aturan rumah temannya. Apa sikap yang baik?', 'Mengikuti aturan keluarganya dan tidak mengejek aturan teman',['Menyebut keluarga teman aneh','Meminta teman melanggar aturannya','Memaksa semua keluarga memiliki aturan yang sama'],'Kesepakatan keluarga bisa berbeda dan patut dihormati selama aman.'),
('Dalam permainan, aturan mengatakan bola digulirkan, bukan dilempar. Apa yang dilakukan saat giliran Sari?', 'Menggulirkan bola perlahan kepada teman',['Melempar bola ke wajah teman','Membawa bola tanpa bergiliran','Mengganti aturan tanpa memberi tahu'],'Sari mengikuti cara bermain yang telah disepakati.'),
('Guru meminta meja dikosongkan sebelum pulang. Ada pensil milik teman di meja Jati. Apa yang sebaiknya dilakukan?', 'Menyerahkan pensil kepada pemiliknya atau guru',['Menyimpannya untuk diri sendiri','Membuangnya ke tempat sampah','Membawanya pulang tanpa bertanya'],'Barang bukan miliknya harus dikembalikan, bukan diambil atau dibuang.'),
('Setelah memakai kran sekolah, Mira melihat lantai basah. Bagaimana ia menjalankan aturan kebersihan dan keselamatan?', 'Memberi tahu guru dan membantu mengeringkan jika aman',['Membiarkan orang terpeleset','Berlari melewati genangan','Menambah air agar semua melihat'],'Memberi tahu guru membantu lantai dibersihkan dengan aman.'),
],
'hard':[
('Aturan keluarga menyebut anak membereskan mainan sebelum tidur. Hana menemukan satu keping kecil di dekat adik yang sedang merangkak. Apa urutan paling aman?', 'Jauhkan keping dari adik, lalu lanjutkan merapikan mainan',['Biarkan keping agar cepat tidur','Minta adik memungutnya sendiri','Melempar keping ke bawah lemari'],'Menjauhkan benda kecil dari adik lebih dulu menjaga keselamatan sambil tetap menjalankan aturan.'),
('Satu kelompok harus mengembalikan buku dan menyusun kursi sebelum pulang. Waktu tinggal sedikit dan teman masih membaca buku pinjaman. Apa rencana yang tepat?', 'Minta teman menyelesaikan dan mengembalikan bukunya, sementara yang lain menyusun kursi',['Merebut buku dari tangan teman','Meninggalkan semua kursi berantakan','Menyembunyikan buku agar pekerjaan cepat selesai'],'Membagi tugas dengan tetap menghormati teman menyelesaikan dua tanggung jawab.'),
('Di rumah, aturan menyimpan sepatu di rak. Rak penuh oleh sepatu keluarga. Apa yang sebaiknya dilakukan anak?', 'Bertanya kepada orang tua tempat sementara yang aman',['Menyusun sepatu di tangga','Menyelipkannya di tempat yang membuat orang tersandung','Melempar sepatu keluar rumah'],'Jika aturan belum dapat dilakukan karena rak penuh, tanyakan solusi yang aman.'),
('Permainan kelompok memiliki aturan menunggu giliran. Seorang teman belum memahami aturan dan mengambil bola. Bagaimana menyikapinya?', 'Jelaskan aturan dengan ramah lalu mulai giliran secara jelas',['Mengusirnya tanpa penjelasan','Merebut bola sambil mendorong','Membiarkannya bermain sendirian selamanya'],'Penjelasan ramah membantu teman ikut bermain sesuai kesepakatan.'),
('Guru meminta murid antre di pintu, tetapi ada teman yang terjatuh dekat barisan. Apa yang paling baik dilakukan?', 'Berhenti dengan aman dan memberi tahu guru agar teman ditolong',['Tetap mendorong antrean maju','Melangkahi teman agar cepat keluar','Menertawakan teman yang jatuh'],'Keselamatan teman lebih dulu; guru dapat membantu tanpa membuat dorongan.'),
('Di rumah ada aturan mencuci tangan sebelum makan, tetapi air keran sedang mati. Apa tindakan yang bertanggung jawab?', 'Beri tahu orang dewasa dan gunakan cara bersih yang disediakan',['Makan dengan tangan kotor tanpa bicara','Membuka pipa sendiri','Memarahi anggota keluarga'],'Anak sebaiknya memberi tahu orang dewasa dan mengikuti solusi kebersihan yang aman.'),
('Ruang kelas punya kesepakatan: alat dibagi rata dan dikembalikan. Satu kelompok kekurangan pensil karena jumlah anak lebih banyak. Apa solusi yang sesuai?', 'Berbagi pemakaian bergiliran dan mengembalikan setiap pensil',['Satu anak menyimpan semua pensil','Mematahkan pensil agar jumlahnya bertambah','Mengambil alat dari kelas lain tanpa izin'],'Bergiliran menggunakan alat menjaga aturan dan memberi semua anak kesempatan.'),
('Damar diminta menutup pintu kelas setelah semua orang keluar. Ia melihat guru masih berada di dalam. Apa yang perlu dilakukan?', 'Menunggu dan bertanya kepada guru sebelum menutup pintu',['Mengunci guru di dalam','Menutup pintu keras-keras tanpa melihat','Meninggalkan pintu terbuka selamanya'],'Memeriksa keadaan dan bertanya mencegah tindakan yang mengganggu orang lain.'),
('Aturan membuang sampah pada tempatnya berlaku di halaman. Tempat sampah penuh, sedangkan kelas masih buka. Apa pilihan yang baik?', 'Bawa sampah ke tempat lain yang disediakan atau minta bantuan guru',['Melempar sampah ke taman','Menyelipkan di bawah bangku','Meninggalkannya di jalan'], 'Jika tempat sampah penuh, cari tempat lain atau bantuan, bukan mengotori lingkungan.'),
('Sebuah aturan kelas terasa sulit bagi sebagian murid. Apa cara yang baik jika aturan itu perlu diperbaiki?', 'Bicarakan dengan guru dan usulkan perubahan yang aman untuk semua',['Langsung melanggarnya diam-diam','Mengejek murid yang kesulitan','Menghapus aturan tanpa persetujuan'],'Aturan bersama dapat dibicarakan dan diperbaiki dengan bimbingan guru.'),
('Tia punya aturan keluarga untuk meminta izin sebelum memakai barang orang lain. Ia membutuhkan penggaris milik kakak yang sedang tidak di kamar. Apa tindakan yang tepat?', 'Tunggu atau minta izin kepada kakak/orang tua sebelum memakainya',['Mengambil diam-diam lalu menyembunyikan','Mematahkan penggaris','Meminjam semua barang kakak'], 'Meminta izin menghargai barang milik orang lain.'),
('Saat berbaris, Raka melihat temannya salah tempat karena baru datang. Bagaimana membantunya tanpa mengacaukan antrean?', 'Tunjukkan tempat yang benar dan beri tahu guru bila perlu',['Menariknya ke depan barisan','Mendorong murid lain keluar','Membiarkannya bingung sambil tertawa'],'Petunjuk sederhana menjaga aturan antre sekaligus membantu teman.'),
('Keluarga sepakat mematikan televisi pada waktu belajar. Acara kesukaan anak sedang berlangsung. Apa pilihan yang sesuai kesepakatan?', 'Matikan televisi dan lanjutkan belajar, lalu tanyakan kapan boleh menonton',['Menaikkan suara agar tetap menonton','Menyembunyikan remote','Menyuruh anggota keluarga lain belajar'], 'Mengikuti aturan belajar membantu tanggung jawabnya; waktu menonton bisa dibicarakan.'),
('Teman ingin mengubah aturan permainan setelah timnya kalah. Kelompok lain sudah setuju aturan awal. Apa yang paling adil?', 'Selesaikan permainan dengan aturan awal, lalu diskusikan perubahan untuk babak berikutnya',['Ubah diam-diam hanya untuk timnya','Hentikan permainan sambil marah','Paksa semua teman pulang'], 'Kesepakatan yang sudah dibuat dihormati; perubahan dapat dibahas untuk permainan berikutnya.'),
('Seusai melukis, meja kotor dan bel pulang hampir berbunyi. Apa tindakan terbaik?', 'Simpan alat dengan aman dan minta izin guru untuk menyelesaikan pembersihan bersama',['Tinggalkan cat terbuka untuk teman berikutnya','Sembunyikan kuas di tas','Bersihkan dengan bahan kimia tanpa izin'], 'Alat perlu diamankan; guru membantu menentukan cara membersihkan dengan aman.'),
('Adik melanggar aturan menyimpan mainan karena ia belum tahu tempatnya. Apa respons kakak yang mendidik?', 'Tunjukkan tempat mainan dan ajak menyimpannya bersama',['Memarahinya tanpa memberi tahu aturan','Menyembunyikan mainannya','Membiarkan mainan menghalangi jalan'], 'Menjelaskan dan mengajak mencoba membantu adik belajar aturan.'),
('Murid diminta bergantian berbicara dalam diskusi kelas. Rani punya banyak ide, tetapi dua teman belum mendapat giliran. Apa yang sebaiknya Rani lakukan?', 'Dengarkan dulu teman lalu sampaikan idenya pada giliran berikut',['Terus berbicara agar ide tidak hilang','Menyuruh dua teman diam','Keluar dari kelompok'], 'Bergiliran membuat setiap anak dapat berpartisipasi.'),
('Di rumah, ada aturan tidak bermain dekat kompor. Bola menggelinding ke dekat kompor ketika orang dewasa sedang memasak. Apa tindakan aman?', 'Jangan mengambilnya sendiri; beri tahu orang dewasa',['Meraih bola melewati panci panas','Meniup bola ke arah api','Memanjat kompor untuk mengambilnya'], 'Area kompor berbahaya bagi anak; orang dewasa harus mengambilkan bola.'),
('Mira mengetahui aturan baru di kelas, tetapi seorang teman tidak hadir saat aturan dijelaskan. Apa yang dapat ia lakukan?', 'Menyampaikan aturan dengan ramah dan mengajak teman bertanya kepada guru',['Menghukum teman karena belum tahu','Menyembunyikan informasi','Menyuruhnya melanggar aturan lama'], 'Berbagi informasi membantu teman memahami aturan yang berlaku.'),
('Satu kegiatan punya aturan keselamatan dan aturan merapikan alat. Anak menemukan gunting terbuka di lantai setelah kegiatan. Tindakan mana yang didahulukan?', 'Jangan menyentuh sisi tajam; panggil guru untuk mengamankannya',['Merapikan kursi dahulu dan membiarkan gunting','Menendang gunting ke bawah meja','Memberikan gunting kepada adik'], 'Bahaya tajam perlu segera dilaporkan agar guru mengamankannya.'),
],
},
})
DATA.update({
6:{
'easy':[
('Nama adalah salah satu bagian dari ...','Identitas diri',['Warna bendera','Aturan permainan','Nama sekolah saja'],'Nama membantu orang mengenali diri kita.'),
('Setiap anak boleh memiliki hobi yang ...','Berbeda-beda',['Harus sama dengan teman','Ditentukan oleh warna baju','Tidak boleh berubah'],'Hobi adalah kesukaan; pilihan tiap orang dapat berbeda.'),
('Alya suka menggambar. Bima suka berlari. Apakah mereka boleh berteman?', 'Boleh, meskipun hobinya berbeda',['Tidak boleh karena hobinya berbeda','Hanya boleh jika menggambar bersama','Harus memilih satu hobi yang sama'],'Teman tetap dapat bermain dan belajar bersama walau kesukaannya berbeda.'),
('Saat memperkenalkan diri, anak dapat menyebut ...','Nama dan hal yang disukai',['Rahasia teman','Nilai rapor semua anak','Alamat orang lain tanpa izin'],'Perkenalan dapat berisi informasi diri yang nyaman dibagikan.'),
('Jika lupa nama teman baru, kita dapat ...','Bertanya dengan sopan',['Memberinya nama ejekan','Menghindarinya selamanya','Menerka sambil menertawakan'],'Bertanya sopan membantu mengenal teman.'),
('Raka memilih bermain puzzle, sedangkan temannya memilih menggambar. Pilihan itu menunjukkan ...','Hobi mereka dapat berbeda',['Salah satu pasti keliru','Mereka tidak bisa bekerja sama','Semua anak harus memilih puzzle'],'Pilihan kegiatan dapat berbeda tanpa membuat salah satunya buruk.'),
('Sikap yang baik saat teman menceritakan hobinya adalah ...','Mendengarkan tanpa mengejek',['Menertawakan kesukaannya','Melarangnya bercerita','Mengambil alat hobinya'],'Mendengarkan dengan baik menunjukkan penghargaan.'),
('Anak laki-laki dan perempuan sama-sama dapat ...','Belajar, bermain, dan mencoba berbagai kegiatan',['Hanya melakukan satu jenis permainan','Tidak boleh bekerja dalam kelompok','Memiliki hobi yang selalu sama'],'Anak dapat belajar dan bermain sesuai minat tanpa dibatasi stereotip.'),
('Jika teman memiliki nama yang belum pernah kita dengar, kita sebaiknya ...','Menyebutnya dengan benar setelah bertanya',['Mengganti namanya sesuka hati','Menertawakan bunyinya','Memanggilnya dengan julukan yang tidak ia suka'],'Nama orang lain perlu dihormati.'),
('Bagian diri yang dapat diceritakan saat berkenalan adalah ...','Hobi yang kita sukai',['Kunci rumah orang lain','Kata sandi akun teman','Rahasia keluarga teman'],'Hobi dapat dibagi jika kita nyaman; rahasia orang lain harus dijaga.'),
],
'med':[
('Saat perkenalan, Bima gugup dan lupa apa yang ingin disampaikan. Apa yang bisa ia lakukan?', 'Menyebut nama lebih dahulu lalu menambahkan hal yang ia sukai',['Meninggalkan kelas tanpa izin','Mengejek teman yang sedang bicara','Mengarang cerita tentang teman'],'Perkenalan dapat dimulai dengan sederhana sesuai kenyamanan.'),
('Sari dan Tono sama-sama suka membaca, tetapi memilih cerita yang berbeda. Apa yang dapat mereka lakukan?', 'Saling menceritakan buku yang disukai',['Memaksa satu sama lain membaca buku yang sama','Mengejek pilihan bacaan','Berhenti berteman'], 'Mereka dapat berbagi kesukaan tanpa harus mempunyai pilihan identik.'),
('Damar ingin bertanya tentang hobi teman baru. Kalimat yang sopan adalah ...','“Kamu senang melakukan apa saat bermain?”',['“Hobimu pasti jelek, ya?”','“Aku akan memilih hobimu untukmu.”','“Kamu tidak boleh punya hobi lain.”'],'Pertanyaan ramah memberi teman kesempatan menjelaskan kesukaannya.'),
('Dalam kelompok, Niko satu-satunya yang suka menari. Apa yang baik dilakukan teman-temannya?', 'Memberinya kesempatan bercerita atau menunjukkan gerak jika ia mau',['Melarangnya ikut kelompok','Memaksanya menari di depan semua orang','Mengubah namanya menjadi “penari” tanpa izin'],'Menghargai minat berarti memberi kesempatan tanpa memaksa.'),
('Hana tidak nyaman menceritakan alamat rumah saat perkenalan. Apa yang sebaiknya ia lakukan?', 'Menceritakan hal lain yang ia nyaman bagikan',['Memaksa dirinya menyebut alamat lengkap','Meminta alamat semua teman','Pergi sambil menyalahkan guru'],'Anak boleh memilih informasi yang aman dan nyaman untuk dibagikan.'),
('Teman salah mengucapkan nama Kirana. Bagaimana Kirana dapat membantunya?', 'Menyebutkan pengucapan yang benar dengan ramah',['Membalas dengan mengejek namanya','Tidak mau berbicara lagi selamanya','Menyuruh teman lain menertawakannya'],'Koreksi ramah membantu teman belajar menyebut nama dengan benar.'),
('Kelompok memilih permainan, tetapi tidak semua anak tahu cara bermain. Apa yang dapat dilakukan?', 'Pilih permainan yang disukai bersama atau jelaskan aturan agar semua ikut',['Memilih permainan yang hanya diketahui ketua','Menyuruh anak yang belum tahu duduk saja','Mengubah aturan tanpa memberi tahu'], 'Kesepakatan dan penjelasan aturan membuat lebih banyak anak dapat ikut.'),
('Baju teman berbeda dari baju yang biasa dipakai Rani. Apa yang dapat ia simpulkan?', 'Pakaian teman bisa berbeda; ia tetap perlu dihormati',['Teman pasti tidak boleh bermain','Rani harus meniru bajunya','Pakaian menunjukkan semua sifat seseorang'],'Perbedaan pakaian bukan alasan untuk menilai atau menjauhkan teman.'),
('Saat membuat kartu nama, Bima ingin menulis julukan teman yang tidak disukainya. Apa yang lebih baik?', 'Tanyakan nama panggilan yang disukai temannya',['Tulis julukan itu besar-besar','Minta semua anak ikut mengejek','Buang kartu nama temannya'],'Memakai nama yang disukai teman menunjukkan penghargaan.'),
('Alya dan Mira memiliki hobi berbeda dan ingin membuat karya bersama. Apa cara yang baik?', 'Gabungkan ide mereka atau bergiliran memilih kegiatan',['Salah satu harus berhenti menyukai hobinya','Bertengkar sampai ada yang menyerah','Membuat dua karya lalu saling merusak'], 'Kerja bersama dapat memadukan atau menggilirkan minat yang berbeda.'),
],
'hard':[
('Kelompok membuat pertunjukan. Raka suka menggambar latar, Sari senang bercerita, dan Bima ingin membantu menata kursi. Bagaimana mereka dapat memanfaatkan minat masing-masing?', 'Bagi tugas sesuai kesukaan dan kemampuan mereka',['Semua harus bertugas menggambar','Larangkan Bima ikut karena tidak bercerita','Pilih tugas untuk satu anak saja'], 'Tugas berbeda dapat saling melengkapi untuk membuat kegiatan bersama.'),
('Teman meminta Hana menyebutkan hal tentang dirinya, tetapi ia tidak ingin membicarakan keluarganya. Apa jawaban yang baik?', 'Pilih cerita lain tentang dirinya, misalnya hobi atau kegiatan yang disukai',['Ceritakan rahasia teman sebagai ganti','Paksa diri menceritakan hal pribadi','Marahi semua teman yang bertanya'], 'Anak dapat memperkenalkan diri dengan informasi yang nyaman dibagikan.'),
('Niko baru pindah dan belum dikenal. Saat bermain, beberapa anak sudah punya kelompok. Apa yang dapat mereka lakukan agar Niko merasa diterima?', 'Sapa, tanyakan namanya, lalu jelaskan permainan yang sedang berlangsung',['Membiarkannya berdiri tanpa penjelasan','Mengubah namanya agar mudah diingat','Menyuruhnya menonton saja'], 'Sapaan dan penjelasan sederhana membantu teman baru ikut bermain.'),
('Dua anak memiliki hobi yang sama, tetapi satu anak ingin bermain di luar dan yang lain ingin di dalam. Apa kesepakatan yang paling adil?', 'Bergiliran memilih tempat atau mencari kegiatan yang bisa dilakukan di keduanya',['Memaksa satu anak selalu mengalah','Membatalkan semua pertemanan','Menyembunyikan alat permainan'], 'Mereka dapat berbagi keputusan meskipun memiliki cara bermain berbeda.'),
('Teman salah menyebut nama Bima dua kali. Bima kesal, tetapi tetap ingin berteman. Apa langkah yang membantu?', 'Katakan nama yang benar dengan tenang dan beri kesempatan teman mengingatnya',['Mengejek nama teman lebih keras','Mengubah nama sendiri tanpa mau menjelaskan','Mendorong teman menjauh'], 'Penjelasan tenang dapat menyelesaikan salah sebut tanpa menyakiti teman.'),
('Dalam kelompok ada anak yang bergerak lebih lambat. Permainan tetap dapat dilakukan bersama jika kelompok ...', 'Menyesuaikan giliran dan memberi waktu yang cukup',['Meminta anak itu selalu duduk','Menentukan semua anak harus cepat','Mengejeknya agar berlari'], 'Memberi waktu dan menyesuaikan giliran membuat semua anak dapat berpartisipasi.'),
('Alya memakai tangan kiri saat menggambar. Temannya bertanya apakah itu salah. Apa jawaban yang menghargai perbedaan?', 'Tidak salah; cara yang nyaman dapat berbeda pada tiap orang',['Semua anak harus memakai tangan yang sama','Alya tidak boleh menggambar','Teman harus menertawakan caranya'], 'Kebiasaan tubuh yang berbeda tidak membuat anak menjadi salah.'),
('Raka ingin mengajak teman bermain bola, tetapi temannya sedang membuat gambar. Apa cara yang menghargai pilihan teman?', 'Tanyakan apakah ia ingin bergabung nanti dan beri waktu menyelesaikan gambar',['Robek gambarnya agar ia bermain','Paksa ia meninggalkan alatnya','Katakan hobinya tidak penting'], 'Mengajak boleh, tetapi teman juga berhak menyelesaikan kegiatan yang dipilih.'),
('Saat berkenalan, seseorang bertanya terlalu banyak tentang hal pribadi yang tidak ingin diceritakan Mira. Apa jawaban yang tepat?', 'Mira boleh berkata ia ingin bercerita tentang hal lain',['Mira wajib menjawab semuanya','Mira harus membocorkan rahasia temannya','Mira harus mengejek penanya'], 'Anak dapat menjaga privasi dengan sopan dan mengganti topik.'),
('Kelas ingin membuat pameran hobi. Ada anak yang tidak ingin tampil di panggung. Bagaimana membuatnya tetap bisa ikut?', 'Tawarkan peran lain seperti menata karya atau membantu persiapan',['Paksa ia tampil agar dianggap ikut','Coret namanya dari kelas','Tertawakan pilihannya'], 'Partisipasi bisa melalui berbagai peran sesuai kenyamanan anak.'),
('Dua teman suka kegiatan yang berlainan dan saling mengajak. Bagaimana mereka membuat keputusan tanpa menentukan bahwa satu hobi lebih baik?', 'Coba satu kegiatan sekarang dan kegiatan lain pada kesempatan berikut',['Pilih hobi yang paling ramai saja','Larangan satu anak bermain','Minta teman lain mengejek salah satu'], 'Bergiliran memberi ruang kepada kedua kesukaan.'),
('Seseorang menyebut teman pemalu “aneh” karena ia jarang bicara. Apa tanggapan yang paling baik?', 'Ingatkan bahwa orang dapat memiliki cara berbeda untuk mulai berteman',['Ikut mengulang julukan itu','Paksa teman berbicara terus','Jauhi semua anak yang pendiam'], 'Setiap anak memiliki kenyamanan berbeda; jangan memberi julukan yang menyakiti.'),
('Dalam permainan perkenalan, anak diminta memilih satu benda yang mewakili hobinya. Apa yang perlu diingat saat melihat pilihan teman?', 'Benda berbeda menceritakan kesukaan yang berbeda, bukan alasan untuk mengejek',['Semua harus membawa benda yang sama','Benda teman boleh diambil tanpa izin','Hobi seseorang pasti ditentukan benda itu saja'], 'Pilihan benda dapat menjadi petunjuk hobi, tetapi tidak membenarkan ejekan atau mengambil barang.'),
('Sari dan Damar tidak sepakat apakah akan menyusun balok atau menggambar. Mereka masih punya waktu untuk satu kegiatan. Apa cara memutuskan yang menunjukkan saling menghargai?', 'Mendengarkan alasan masing-masing lalu memilih atau mengundi bersama',['Sari menentukan sendiri karena lebih cepat','Damar merusak alat gambar','Mereka berteriak sampai guru memilih'], 'Mendengar dan menentukan bersama adalah cara yang lebih adil.'),
('Teman memakai alat bantu dengar dan tidak mendengar panggilan dari belakang. Apa cara mengajaknya yang membantu?', 'Dekati dari arah yang terlihat dan sapa dengan sopan',['Berteriak dekat telinganya','Mengejek alat bantu dengarnya','Mengira ia tidak ingin berteman'], 'Menyapa dari arah yang terlihat membantu komunikasi tanpa membuat prasangka.'),
('Rani berbicara dengan bahasa keluarga yang berbeda di rumah. Temannya ingin tahu tetapi takut menyinggung. Apa yang dapat dilakukan?', 'Bertanya dengan sopan apakah Rani ingin mengajarkan satu sapaan',['Menuntut Rani menerjemahkan semua','Menganggap bahasanya salah','Menirukan untuk mengejek'], 'Pertanyaan sopan memberi pilihan kepada teman untuk berbagi atau tidak.'),
('Dalam permainan kelompok, satu anak belum pernah memainkan permainan pilihan teman-temannya. Apa yang sebaiknya dilakukan sebelum permainan dimulai?', 'Jelaskan aturan dan tanyakan apakah ia siap ikut',['Langsung memulai lalu menyalahkannya','Mengeluarkannya dari kelompok','Mengubah aturan diam-diam'], 'Penjelasan membuat permainan lebih mudah diikuti semua anak.'),
('Bima tidak ingin fotonya dipajang di papan kelas. Apa sikap teman yang tepat?', 'Hormati pilihannya dan pajang hasil karyanya jika ia setuju',['Tempel foto diam-diam','Paksa ia berfoto lagi','Ejek karena tidak mau tampil'], 'Meminta persetujuan menghargai kenyamanan teman.'),
('Kelas punya anak dengan minat dan cara bermain berbeda. Apa yang membuat mereka tetap menjadi satu kelas?', 'Saling menghargai dan bekerja sama saat kegiatan bersama',['Semua anak harus memiliki hobi yang sama','Hanya teman dekat boleh ikut','Perbedaan membuat kelas harus dibagi'], 'Kebersamaan dapat tumbuh di antara anak-anak yang tidak sama.'),
('Seorang teman tampak sendirian saat istirahat, tetapi sedang membaca dengan tenang. Apa cara mengajaknya bermain yang menghormati pilihannya?', 'Tawarkan ajakan dengan ramah dan terima jawabannya',['Ambil bukunya agar ia ikut','Paksa tanpa bertanya','Katakan ia tidak punya teman'], 'Ajakan ramah memberi pilihan; teman boleh memilih tetap membaca.'),
],
},
7:{
'easy':[
('Semboyan negara Indonesia adalah ...','Bhinneka Tunggal Ika',['Merah Putih','Indonesia Raya','Garuda Pancasila'],'Bhinneka Tunggal Ika adalah semboyan negara Indonesia.'),
('Makna sederhana Bhinneka Tunggal Ika adalah ...','Berbeda-beda tetapi tetap satu',['Semua harus sama','Teman berbeda tidak boleh bermain','Setiap orang bermain sendiri'], 'Semboyan itu mengingatkan kita tetap bersatu walau beragam.'),
('Teman memakai bahasa keluarga yang berbeda. Sikap baik kita adalah ...','Mendengarkan dan menghargainya',['Menertawakan bahasanya','Melarangnya berbicara','Menyebut bahasanya buruk'], 'Bahasa keluarga yang berbeda patut dihargai.'),
('Teman mempunyai hobi yang tidak sama dengan kita. Kita sebaiknya ...','Tetap berteman dan menghormati kesukaannya',['Memaksanya mengikuti hobi kita','Menghindarinya selamanya','Mengejek pilihannya'], 'Perbedaan hobi tidak menghalangi pertemanan.'),
('Keluarga teman merayakan hari besar dengan cara berbeda. Sikap yang baik adalah ...','Menghormati dan tidak mengganggu',['Mengejek perayaannya','Merusak hiasan','Memaksa mereka mengikuti cara keluarga kita'], 'Cara merayakan dapat berbeda dan perlu dihormati.'),
('Di kelas, beberapa anak menyukai makanan berbeda. Saat makan bersama, kita dapat ...','Tidak mengejek bekal teman',['Memaksa teman menukar makanan','Membuang bekal teman','Mengatakan makanan teman menjijikkan'], 'Pilihan makanan dapat berbeda; ejekan membuat teman tidak nyaman.'),
('Teman baru memiliki nama yang belum kita kenal. Apa yang baik dilakukan?', 'Bertanya dan berusaha menyebut namanya dengan benar',['Mengganti namanya dengan julukan','Memanggil dengan suara mengejek','Tidak mengajaknya bermain'], 'Nama orang lain perlu dihormati.'),
('Bhinneka Tunggal Ika mengajarkan kita untuk ...','Tetap rukun meskipun berbeda',['Membuat semua orang sama persis','Hanya berteman dengan yang serupa','Menghindari kerja kelompok'], 'Semboyan itu menekankan persatuan dalam keberagaman.'),
('Saat teman beribadah sesuai agamanya, kita sebaiknya ...','Memberi kesempatan dan tidak mengganggu',['Menertawakan cara ibadahnya','Memaksa ikut tanpa izin','Membuat suara gaduh di dekatnya'], 'Menghormati ibadah teman merupakan sikap saling menghargai.'),
('Jika tidak mengerti kebiasaan teman, kita dapat ...','Bertanya dengan sopan bila ia bersedia menjelaskan',['Langsung menyebutnya aneh','Meniru untuk mengejek','Menyuruhnya berhenti'], 'Bertanya dengan santun lebih baik daripada mengejek atau menebak.'),
],
'med':[
('Di kelompok kelas ada anak yang menggunakan sapaan daerah bersama keluarganya. Apa tanggapan teman yang baik?', 'Minta diajari jika ia mau, tanpa memaksa',['Melarang sapaan itu','Menertawakan bunyinya','Mengatakan hanya satu bahasa boleh digunakan di rumah'], 'Rasa ingin tahu dapat disampaikan dengan santun dan memberi pilihan.'),
('Dua teman membawa bekal yang berbeda. Satu anak ingin menukar, tetapi temannya tidak mau. Apa yang harus dilakukan?', 'Menghormati jawaban teman dan menikmati bekal sendiri',['Mengambil bekal tanpa izin','Mengejek pilihannya','Menyembunyikan kotak bekalnya'], 'Barang dan pilihan teman perlu dihormati.'),
('Murid baru mengikuti kebiasaan keluarga yang belum dikenal teman-teman. Apa yang membantu suasana tetap nyaman?', 'Menyambutnya dan bertanya dengan sopan jika ia ingin bercerita',['Meminta ia segera mengubah kebiasaannya','Membuat julukan dari kebiasaannya','Mengabaikannya saat bermain'], 'Sambutan ramah membuat teman baru merasa diterima.'),
('Satu anak lebih nyaman bermain tenang, sementara teman-temannya ingin berlari. Bagaimana mereka dapat bermain bersama?', 'Cari permainan yang aman dan bergiliran memilih kegiatan',['Paksa anak itu berlari','Larangkan teman-temannya bermain','Tertawakan anak yang memilih tenang'], 'Mencari jalan tengah memberi ruang bagi minat yang berbeda.'),
('Damar salah mengira bahasa teman sebagai kata-kata lucu. Apa yang patut ia lakukan setelah menyadari temannya tersinggung?', 'Minta maaf dan berhenti mengejek, lalu dengarkan penjelasannya',['Mengulangi ejekan lebih keras','Menyalahkan teman karena tersinggung','Mengajak kelas ikut menertawakan'], 'Meminta maaf dan mengubah sikap menunjukkan rasa hormat.'),
('Teman tidak ikut kegiatan tertentu karena sedang menjalankan kebiasaan keluarganya. Apa yang bisa dilakukan kelompok?', 'Tanyakan peran lain yang nyaman atau beri kesempatan ikut kegiatan berikutnya',['Menganggapnya tidak mau berteman','Memaksanya ikut','Mengeluarkannya dari kelompok'], 'Menghormati pilihan dan mencari peran lain membantu teman tetap diterima.'),
('Saat kerja kelompok, dua anak mengusulkan permainan daerah yang berbeda. Apa cara yang baik?', 'Dengarkan kedua usul lalu pilih bersama atau bergiliran',['Tolak usul yang terdengar asing','Pilih berdasarkan asal teman','Minta keduanya berhenti bicara'], 'Usul yang berbeda dapat dibicarakan dengan adil.'),
('Seorang teman memakai pakaian yang berbeda saat acara sekolah. Apa yang tidak boleh disimpulkan hanya dari pakaian itu?', 'Kita tidak bisa memastikan semua hal tentang dirinya dari pakaiannya',['Ia pasti menyukai permainan tertentu','Ia tetap teman kelas','Pakaiannya boleh dihina'], 'Penampilan tidak cukup untuk menebak seluruh identitas atau kesukaan seseorang.'),
('Anak-anak menyusun poster Bhinneka Tunggal Ika. Gambar yang paling sesuai adalah ...','Teman berbeda-beda bekerja bersama dengan rukun',['Anak-anak seragam yang saling berebut','Satu anak melarang yang lain masuk','Kelompok yang membuang karya teman'], 'Poster sebaiknya menunjukkan persatuan dan sikap menghargai perbedaan.'),
('Teman menceritakan kepercayaan keluarganya dengan sukarela. Apa yang sebaiknya dilakukan pendengar?', 'Mendengarkan dengan hormat tanpa membandingkan secara mengejek',['Memaksa teman menjawab semua pertanyaan','Menertawakan ceritanya','Menyebarkan ceritanya sebagai bahan candaan'], 'Mendengarkan dengan hormat menjaga kepercayaan dan kenyamanan teman.'),
],
'hard':[
('Kelompok memilih permainan. Dua anak belum pernah memainkan permainan pilihan teman-temannya. Apa yang membuat keputusan itu adil?', 'Jelaskan aturan, dengarkan usul lain, lalu sepakati permainan yang dapat diikuti bersama',['Langsung bermain dan menyalahkan yang belum tahu','Pilih permainan hanya untuk anak yang paling cepat','Larangkan dua anak ikut'], 'Penjelasan dan kesepakatan membantu semua anak berpartisipasi.'),
('Mira ingin bertanya tentang bahasa teman, tetapi teman itu tampak tidak ingin bercerita saat ini. Apa tindakan terbaik?', 'Hormati suasana hatinya dan tanyakan lagi pada waktu yang tepat jika ia berkenan',['Terus mendesak sampai ia menjawab','Mengejek karena tidak mau menjelaskan','Menyimpulkan bahasanya tidak penting'], 'Menghargai perbedaan juga berarti menghargai pilihan untuk tidak bercerita.'),
('Satu anak ditertawakan karena bekalnya berbeda. Apa langkah yang paling membantu korban dan kelas?', 'Hentikan ejekan dengan sopan dan ajak semua menghargai pilihan bekal',['Ikut tertawa agar dianggap teman','Merebut bekal anak itu','Meminta korban tidak makan'], 'Mencegah ejekan dan menegaskan penghargaan membantu menciptakan kelas aman.'),
('Saat bermain, anak-anak memilih dua cara berbeda untuk membentuk tim. Tidak ada cara yang berbahaya. Bagaimana mereka dapat menentukan pilihan?', 'Bicarakan cara yang disepakati, atau coba satu cara lalu berganti pada permainan berikutnya',['Memaksa satu kelompok selalu menang','Berhenti berteman karena beda usul','Menyembunyikan alat permainan'], 'Kesepakatan atau pergiliran membantu menerima perbedaan pendapat.'),
('Seorang murid menirukan cara bicara teman untuk membuat kelas tertawa. Apa yang patut dilakukan teman lain?', 'Ingatkan bahwa cara bicara tidak boleh dijadikan ejekan, lalu ajak berbicara baik-baik',['Menirukan lebih keras','Membuat video untuk ditertawakan','Menyuruh teman yang diejek pindah sekolah'], 'Menghentikan ejekan dengan tenang membantu menjaga martabat teman.'),
('Kelas ingin mengadakan acara. Ada teman yang tidak dapat hadir pada waktu yang diusulkan. Apa sikap yang menunjukkan kebersamaan?', 'Tanyakan waktunya dan pertimbangkan pilihan yang memungkinkan lebih banyak teman ikut',['Tetap memilih waktu tanpa mendengar','Salahkan teman yang tidak bisa','Batalkan pertemanannya'], 'Mempertimbangkan keadaan teman membuat kegiatan lebih inklusif.'),
('Raka melihat simbol keagamaan di rumah temannya dan tidak tahu artinya. Apa cara yang tepat untuk belajar?', 'Bertanya dengan sopan kepada teman atau orang dewasa jika situasinya sesuai',['Menyentuh atau memindahkannya tanpa izin','Menyebutnya benda aneh','Memotretnya untuk bahan lelucon'], 'Bertanya dengan hormat dan menjaga benda orang lain adalah sikap yang baik.'),
('Dua anak menyukai lagu yang berbeda. Mereka harus memilih satu lagu untuk dinyanyikan bersama kelas. Apa cara yang adil?', 'Mendengar usul, memilih bersama, dan memberi kesempatan lagu lain pada kesempatan berikutnya',['Mengatakan lagu satu anak buruk','Memaksa kelas hanya mendukung satu anak selamanya','Menutup telinga saat teman bicara'], 'Pemilihan bersama dan pergiliran memberi tempat bagi selera yang beragam.'),
('Seorang teman menyebut kelompok lain “tidak cocok” karena kesukaan mereka berbeda. Bagaimana menjelaskan semboyan Bhinneka Tunggal Ika secara sederhana?', 'Kita dapat berbeda kesukaan tetapi tetap belajar dan bermain bersama',['Semua harus menyukai hal yang sama','Teman berbeda harus dipisahkan','Hanya kelompok sendiri yang boleh bekerja sama'], 'Makna sederhananya adalah beragam namun tetap satu.'),
('Dalam kelompok ada teman yang belum lancar membaca. Ia ingin membantu membuat poster. Apa pembagian peran yang menghargai kemampuannya?', 'Tawarkan tugas menggambar, memilih warna, atau menyampaikan ide bersama',['Jangan beri tugas apa pun','Paksa membaca tulisan panjang di depan kelas','Tertawakan jika ia lambat'], 'Peran dapat disesuaikan agar setiap anak ikut menyumbang.'),
('Satu anak tidak ikut menyentuh makanan tertentu karena kebiasaan keluarganya. Bagaimana teman sebaiknya menyikapi?', 'Jangan memaksa; tawarkan pilihan lain yang sesuai bila ada',['Memaksanya mencicipi','Mengatakan kebiasaannya salah','Menyembunyikan makanannya'], 'Pilihan makanan terkait kebiasaan pribadi perlu dihormati.'),
('Anak-anak menyusun kelompok berdasarkan hobi, tetapi seorang anak menyukai banyak kegiatan. Bagaimana memastikan ia tetap dilibatkan?', 'Biarkan ia memilih kelompok atau bergabung dalam dua kegiatan secara bergiliran',['Paksa memilih sesuai dugaan teman','Keluarkan karena tidak punya satu hobi saja','Pilihkan berdasarkan pakaiannya'], 'Anak boleh memiliki lebih dari satu minat dan ikut sesuai pilihannya.'),
('Teman baru memiliki nama yang belum bisa diucapkan sebagian anak. Apa langkah yang tepat?', 'Tanyakan pengucapan yang benar dan berlatih menyebutnya dengan hormat',['Buat nama pengganti tanpa izin','Hindari memanggilnya sama sekali','Tertawa setiap kali salah'], 'Berusaha mengucapkan nama dengan benar adalah bentuk penghargaan.'),
('Ketika kegiatan kelas berlangsung, seorang anak meminta ruang tenang. Temannya ingin bermain ramai. Apa kesepakatan yang memungkinkan keduanya nyaman?', 'Atur area dan waktu berbeda dengan persetujuan guru',['Paksa anak yang butuh tenang keluar','Larangkan semua anak bermain','Membuat suara lebih keras'], 'Mengatur ruang dan waktu dapat menampung kebutuhan yang berbeda.'),
('Sebuah cerita menyebut teman memakai bahasa daerah. Apa yang dapat diketahui dengan pasti dari informasi itu?', 'Ia menggunakan bahasa tersebut dalam konteks tertentu; kita tidak tahu semua identitasnya',['Kita tahu semua sifatnya','Ia pasti tidak bisa bahasa lain','Ia tidak boleh bermain dengan teman'], 'Satu kebiasaan tidak cukup untuk menyimpulkan seluruh identitas seseorang.'),
('Seorang anak tidak ingin menjelaskan upacara keluarga. Bagaimana teman dapat tetap menunjukkan rasa ingin tahu yang santun?', 'Katakan ia boleh bercerita jika nyaman, lalu lanjutkan kegiatan bersama',['Mengikuti keluarganya tanpa izin','Mengorek cerita sampai ia marah','Membuat cerita sendiri tentang keluarganya'], 'Memberi pilihan menjaga privasi dan tetap membuka hubungan baik.'),
('Kelompok sedang memilih ketua permainan. Satu anak mengusulkan diri dan anak lain juga ingin mencoba. Apa cara yang adil?', 'Sepakati cara memilih dan beri kesempatan tiap anak berperan pada giliran berikut',['Pilih teman dekat tanpa memberi tahu','Mengejek anak yang mengusulkan diri','Menghapus semua peran dari permainan'], 'Kesepakatan yang jelas dan pergiliran memberi kesempatan yang adil.'),
('Mira punya gaya rambut yang berbeda dan teman bertanya dengan nada mengejek. Apa tanggapan yang membantu?', 'Ingatkan untuk bertanya dengan sopan dan tidak menilai penampilan teman',['Menertawakan rambutnya bersama','Menyentuh rambut tanpa izin','Meminta Mira mengubah penampilannya'], 'Penampilan yang berbeda bukan bahan ejekan; pertanyaan perlu disampaikan dengan santun.'),
('Guru meminta anak menggambar kelas yang rukun. Mana ciri yang paling sesuai dengan Bhinneka Tunggal Ika?', 'Murid yang berbeda minat saling membantu menyelesaikan karya',['Semua murid berebut alat','Satu anak melarang teman masuk','Murid menghapus karya yang berbeda'], 'Kerukunan terlihat saat anak yang beragam dapat bekerja bersama.'),
('Dua teman berbeda pendapat tentang aturan permainan dan sama-sama ingin didengar. Apa langkah awal yang baik?', 'Dengarkan penjelasan keduanya sebelum membuat kesepakatan',['Potong pembicaraan teman','Pilih yang bicara paling keras','Batalkan permainan tanpa alasan'], 'Mendengarkan kedua pihak menjadi awal kesepakatan yang adil.'),
],
},
8:{
'easy':[
('Menjaga lingkungan sekolah dapat dimulai dengan ...','Membuang sampah pada tempatnya',['Melempar sampah ke halaman','Mencoret dinding','Merusak tanaman'],'Membuang sampah pada tempatnya menjaga lingkungan tetap bersih.'),
('Jika melihat sampah di lantai dan aman untuk diambil, kita dapat ...','Memungut dan membuangnya pada tempat yang benar',['Menendangnya ke bawah meja','Membiarkannya di jalan','Menyembunyikannya di pot tanaman'],'Memungut sampah membantu menjaga kebersihan.'),
('Tanaman di halaman perlu ...','Dirawat dan tidak dirusak',['Dicabut untuk bermain','Diinjak setiap hari','Ditutup dengan sampah'],'Merawat tanaman menjaga lingkungan sekolah.'),
('Gotong royong berarti ...','Bekerja bersama untuk tujuan baik',['Bekerja sendiri sambil mengganggu','Berebut tugas','Menyuruh satu anak bekerja semuanya'],'Gotong royong adalah bekerja bersama.'),
('Setelah bermain di taman, alat permainan sebaiknya ...','Dikembalikan ke tempatnya',['Ditinggalkan di jalan','Dilempar ke tanaman','Dibawa pulang tanpa izin'],'Merapikan alat menjaga tempat bersama.'),
('Di lingkungan rumah, daun kering menumpuk di halaman. Keluarga dapat ...','Membersihkannya bersama sesuai kemampuan',['Mendorong daun ke jalan','Membakar sendiri tanpa bantuan orang dewasa','Membiarkan jalan tertutup'], 'Kerja bersama membantu membersihkan lingkungan; kegiatan berbahaya perlu pendampingan.'),
('Kelas yang bersih dan nyaman merupakan tanggung jawab ...','Semua warga kelas sesuai tugasnya',['Hanya satu murid yang tidak bermain','Hanya petugas kebersihan','Tidak ada seorang pun'], 'Setiap orang dapat ikut menjaga ruang bersama sesuai kemampuannya.'),
('Jika teman sedang menyiram tanaman, bantuan yang sesuai adalah ...','Membantu membawa air jika aman dan diminta',['Menginjak tanaman','Membuka keran sampai meluap','Menumpahkan air ke teman'], 'Bantuan aman mendukung perawatan tanaman.'),
('Di lingkungan tempat tinggal ada rumah, jalan, dan tempat bermain. Semuanya perlu ...','Dijaga agar nyaman digunakan bersama',['Dicoret agar berbeda','Dikotori saat ramai','Dibiarkan rusak'], 'Lingkungan bersama perlu dijaga oleh orang yang menggunakannya.'),
('Apa contoh kerja sama di kelas?', 'Menyusun buku bersama setelah dipakai',['Menyebarkan buku ke lantai','Menyembunyikan alat teman','Membiarkan satu teman bekerja sendiri'], 'Menyusun buku bersama adalah kerja sama menjaga kelas.'),
],
'med':[
('Setelah kegiatan seni, kertas bekas berserakan di kelas. Kelompok mana yang membantu menyelesaikannya?', 'Anak-anak mengumpulkan kertas dan memilah sesuai arahan guru',['Mendorong kertas ke bawah lemari','Meninggalkan kelas tanpa memberi tahu','Melemparnya ke halaman'], 'Mengumpulkan dan memilah sampah menjaga kelas serta mengikuti arahan.'),
('Tanaman kelas terlihat layu, tetapi tanahnya masih basah. Apa yang sebaiknya dilakukan sebelum menyiram lagi?', 'Tanyakan kepada guru cara merawatnya agar tidak terlalu banyak air',['Tuang banyak air tanpa memeriksa','Cabut tanamannya','Letakkan tanaman di tempat tertutup gelap selamanya'], 'Memeriksa dan meminta arahan membantu merawat tanaman dengan tepat.'),
('Warga sekitar akan membersihkan taman. Anak-anak ingin ikut. Apa bentuk bantuan yang sesuai?', 'Mengumpulkan sampah ringan bersama orang dewasa',['Memotong dahan dengan pisau sendiri','Membakar sampah tanpa pendamping','Bermain di tengah pekerjaan'], 'Anak dapat mengambil tugas ringan dan aman dengan pendampingan.'),
('Dua teman berebut sapu saat jadwal piket. Apa cara kerja sama yang baik?', 'Bagi tugas, misalnya satu menyapu dan satu merapikan kursi',['Tarik sapu sampai patah','Biarkan semua tugas tidak dikerjakan','Menyuruh satu teman melakukan semuanya'], 'Membagi tugas mengurangi rebutan dan membantu pekerjaan selesai.'),
('Air minum tumpah di lantai kelas. Apa yang harus dilakukan agar tidak ada yang terpeleset?', 'Beri tahu guru dan keringkan dengan alat yang sesuai',['Berlari melewati genangan','Menutupinya dengan buku','Menambah air sambil bermain'], 'Lantai basah dapat membuat orang terpeleset; guru membantu penanganan aman.'),
('Pohon di dekat jalan kecil menghalangi pandangan. Anak melihat ranting rendah. Apa tindakan yang tepat?', 'Beri tahu orang dewasa agar mereka memeriksa dan menangani pohon',['Memanjat dan memotong sendiri','Menarik ranting sampai patah','Mengikat ranting ke kabel'], 'Pohon dekat jalan perlu ditangani orang dewasa demi keselamatan.'),
('Saat kerja bakti, seorang anak belum tahu tugasnya. Apa yang dapat ia lakukan?', 'Bertanya kepada guru atau ketua kelompok lalu memilih tugas yang aman',['Mengambil alat tajam sendiri','Mengganggu teman yang bekerja','Pulang tanpa memberi tahu'], 'Bertanya membantu anak berkontribusi secara aman.'),
('Sampah plastik ringan tertiup ke taman bunga. Bagaimana membantu tanpa merusak tanaman?', 'Ambil sampah dengan hati-hati dari jalur yang aman',['Injak bunga untuk menjangkaunya','Gali seluruh taman','Dorong sampah ke selokan'], 'Sampah dapat diambil tanpa menginjak atau merusak tanaman.'),
('Kelas ingin menjaga air. Kebiasaan mana yang dapat dilakukan setelah mencuci tangan?', 'Menutup keran sampai air berhenti mengalir',['Membiarkan keran terbuka','Bermain air sepanjang istirahat','Membuka keran lain'], 'Menutup keran mencegah air terbuang.'),
('Tetangga sedang membersihkan jalan bersama. Raka tidak boleh memakai alat berat. Bagaimana ia tetap dapat membantu?', 'Mengumpulkan daun ringan ke wadah dengan izin orang dewasa',['Membawa alat berat sendirian','Menghalangi jalan yang dibersihkan','Menyebarkan kembali daun yang terkumpul'], 'Tugas ringan sesuai kemampuan tetap memberi sumbangan.'),
],
'hard':[
('Kelompok piket punya tiga tugas: menyapu, merapikan buku, dan menyiram tanaman. Ada anak yang alergi debu. Bagaimana membagi pekerjaan?', 'Anak itu merapikan buku atau menyiram; teman lain menyapu',['Paksa anak itu menyapu','Batalkan semua piket','Suruh satu anak mengerjakan semuanya'], 'Pembagian tugas dapat mempertimbangkan kebutuhan kesehatan tanpa menghilangkan partisipasi.'),
('Setelah hujan, jalan menuju kelas licin dan ada daun menutup selokan. Apa urutan tindakan yang aman?', 'Beri tahu guru, gunakan jalur aman, dan biarkan orang dewasa menangani selokan',['Masuk berlari sambil membersihkan selokan dengan tangan','Mendorong teman melewati genangan','Menutup selokan dengan sampah'], 'Guru perlu mengetahui bahaya; selokan licin sebaiknya ditangani orang dewasa.'),
('Dua anak mengumpulkan sampah, tetapi tempat sampah penuh. Apa keputusan paling bertanggung jawab?', 'Tanyakan tempat pembuangan lain kepada guru dan simpan sampah sementara dengan aman',['Tumpuk sampah di depan pintu','Lempar ke taman','Masukkan ke selokan'], 'Mencari tempat yang benar mencegah sampah kembali mengotori lingkungan.'),
('Kelompok ingin menanam bunga, tetapi halaman yang dipilih sering dilewati orang. Apa yang perlu dipikirkan sebelum menanam?', 'Pilih tempat yang aman dan minta persetujuan guru atau orang dewasa',['Tanam tepat di tengah jalan','Gali tanpa izin dekat pipa','Pilih tempat yang membuat orang tersandung'], 'Tempat tanaman perlu aman, sesuai, dan disepakati pengelola lingkungan.'),
('Saat kerja bakti, Niko melihat temannya mengangkat benda berat sendirian. Apa tindakan terbaik?', 'Minta ia berhenti sejenak dan panggil orang dewasa untuk membantu',['Ikut menarik dari sisi berlawanan tanpa arahan','Tertawakan karena lambat','Dorong benda itu ke tangga'], 'Benda berat perlu bantuan orang dewasa agar tidak mencederai anak.'),
('Kertas bersih masih dapat dipakai untuk menggambar, sedangkan kertas basah kotor tidak layak dipakai. Bagaimana kelompok mengelolanya?', 'Pisahkan kertas yang dapat digunakan kembali dan buang sisanya sesuai arahan',['Campur semua lalu buang ke taman','Simpan kertas basah di tas teman','Bakar kertas tanpa pengawasan'], 'Memilah sesuai kondisi mengurangi pemborosan dan menjaga kebersihan.'),
('Sekolah ingin membuat kebun kecil. Sebagian anak menyiram, sebagian mengumpulkan daun. Apa yang membuat kegiatan itu gotong royong?', 'Tugas berbeda saling membantu mencapai kebun yang terawat',['Semua harus melakukan tugas yang sama','Satu anak bekerja sementara lainnya mengganggu','Anak memilih tugas untuk mengejek teman'], 'Kerja sama dapat terdiri atas tugas berbeda yang mendukung tujuan bersama.'),
('Teman ingin mencabut tanaman liar, tetapi tidak tahu mana tanaman yang ditanam sekolah. Apa yang harus dilakukan?', 'Tanyakan kepada guru sebelum mencabut tanaman apa pun',['Cabut semua tanaman kecil','Minta teman menebak lalu mencabut','Injak tanaman agar terlihat jelas'], 'Memastikan lebih dulu mencegah tanaman yang dirawat ikut rusak.'),
('Sampah menyumbat selokan setelah kegiatan kelas. Anak ingin segera membersihkannya dengan tangan. Apa langkah paling baik?', 'Laporkan kepada guru dan tunggu alat serta bantuan yang aman',['Masukkan tangan ke selokan','Gunakan ranting tajam tanpa izin','Ajak teman bermain di dalam selokan'], 'Selokan dapat berbahaya dan kotor; orang dewasa menyiapkan cara aman.'),
('Kelompok merencanakan kerja bakti, tetapi seorang anak perlu pulang lebih cepat. Bagaimana ia tetap berkontribusi?', 'Mengerjakan tugas ringan lebih awal atau membantu menyiapkan alat dengan izin',['Menyembunyikan alat sebelum pergi','Memaksa tetap tinggal tanpa memberi tahu keluarga','Mengatakan kegiatan tidak penting'], 'Tugas dapat dibagi menurut waktu dan kemampuan tiap anggota.'),
('Ada genangan dekat pintu kelas, dan murid lain akan segera keluar. Apa tindakan paling tepat?', 'Beri tahu guru dan minta jalur itu dijaga sampai dibersihkan',['Berlari melewati genangan sambil membawa barang','Dorong teman berjalan cepat','Tutup genangan dengan kertas licin'], 'Peringatan dan bantuan guru mencegah teman terpeleset.'),
('Saat membersihkan taman, kelompok menemukan pecahan kaca. Bagaimana mereka menjaga diri dan lingkungan?', 'Jangan menyentuhnya; beri tahu guru agar dibersihkan dengan alat aman',['Pungut dengan tangan kosong','Tendang ke jalan','Sembunyikan di bawah tanah'], 'Pecahan kaca dapat melukai; orang dewasa harus menangani dengan alat.'),
('Taman sekolah tampak bersih, tetapi tempat sampah dekatnya meluap. Apa tindakan bersama yang paling masuk akal?', 'Hentikan menambah sampah di sana dan minta petugas atau guru mengosongkannya',['Dorong sampah ke tanah','Pindahkan ke selokan','Injak agar muat lebih banyak'], 'Tempat penuh perlu dikosongkan dengan bantuan pengelola, bukan dipadatkan sembarangan.'),
('Seorang anak menyiram tanaman, tetapi air mengalir ke lantai dan membuat jalur licin. Apa yang sebaiknya dilakukan?', 'Berhenti menyiram, beri tahu guru, dan keringkan jalur dengan bantuan aman',['Terus menyiram lebih banyak','Ajak teman meluncur di lantai','Tinggalkan tanpa memberi tahu'], 'Menghentikan bahaya dan melapor menjaga keselamatan semua orang.'),
('Warga ingin membersihkan area bermain, tetapi anak-anak tidak tahu batas halaman yang aman. Apa yang perlu dilakukan?', 'Minta orang dewasa menunjukkan area tugas sebelum mulai',['Berjalan sendiri jauh mencari sampah','Masuk ke tempat konstruksi','Memanjat pagar untuk melihat'], 'Arahan orang dewasa membantu menjaga anak tetap di area aman.'),
('Teman bekerja lebih lambat karena menggunakan alat yang lebih kecil. Bagaimana kelompok dapat menyelesaikan tugas tanpa mengejeknya?', 'Sesuaikan pembagian dan tetap bekerja bersama sampai cukup bersih',['Ambil alatnya sambil menyalahkan','Tinggalkan dia sendirian','Buat tugas tambahan sebagai hukuman'], 'Kerja sama memperhitungkan kemampuan tiap anak dan tetap menghargai semua.'),
('Anak-anak ingin membersihkan pantai saat kunjungan keluarga. Mereka melihat benda tajam dan ombak cukup tinggi. Apa keputusan yang tepat?', 'Menjauh dari benda tajam dan ombak, lalu laporkan kepada orang dewasa',['Ambil semua benda tajam sendiri','Masuk ke air untuk mengejar sampah','Saling dorong agar cepat selesai'], 'Keselamatan anak didahulukan; orang dewasa menentukan cara membersihkan.'),
('Pohon kecil di halaman perlu disiram, sedangkan keran jauh. Dua anak membawa wadah kecil dan berjalan di jalur aman. Sikap apa yang ditunjukkan?', 'Bekerja sama merawat lingkungan dengan tugas yang sesuai kemampuan',['Bersaing menumpahkan air','Menginjak tanaman saat berjalan','Membiarkan wadah terbuka di jalan'], 'Mereka berbagi pekerjaan untuk merawat tanaman tanpa membahayakan orang.'),
('Setelah kegiatan, alat kebersihan harus disimpan dan lantai perlu diperiksa. Bagaimana kelompok menuntaskan pekerjaan?', 'Simpan alat pada tempatnya, lalu periksa bersama apakah ada bahaya tersisa',['Tinggalkan alat di tengah jalan','Sembunyikan alat agar kelompok lain mencari','Keluar sebelum lantai diperiksa'], 'Merapikan alat dan memeriksa area memastikan lingkungan siap dipakai lagi.'),
('Hujan membuat halaman kotor, tetapi bel masuk sudah berbunyi. Apa yang paling baik dilakukan murid?', 'Masuk dengan hati-hati, beri tahu guru tentang bagian kotor atau licin, lalu bersihkan saat aman',['Berlari-lari bermain lumpur','Menyuruh adik membersihkan sendirian','Mendorong tanah ke pintu kelas'], 'Belajar tetap aman; guru dapat mengatur waktu dan bantuan untuk membersihkan.'),
],
},
})

def replace_name(text, name):
    for old in NAMES:
        if old in text:
            return text.replace(old,name)
    return text

def make_image(topic, number, folder):
    titles=['Bendera Merah Putih','Lagu Indonesia Raya','Garuda dan simbol Pancasila','Sikap baik di keluarga','Aturan bersama','Aku dan temanku','Berbeda tetap bersama','Merawat lingkungan']
    subtitles=['Merah di atas, putih di bawah','Lagu kebangsaan Indonesia','Simbol-simbol sila pada perisai','Saling membantu dan menghargai','Kesepakatan membantu kita','Setiap anak punya cerita','Rukun dalam keberagaman','Lingkungan dijaga bersama']
    im=Image.new('RGB',(1000,590),'#fffdf7'); d=ImageDraw.Draw(im)
    d.rounded_rectangle((18,18,982,572),radius=28,fill='#fffdf7',outline='#31556b',width=5)
    d.text((52,42),titles[topic-1],font=ImageFont.truetype(BOLD,36),fill='#173b53')
    d.text((54,97),subtitles[topic-1],font=ImageFont.truetype(FONT,23),fill='#526777')
    ink='#254252'; blue='#dceefa'; yellow='#ffe49a'; green='#bce5c3'; red='#ea7180'; white='#fff'
    if topic==1:
        # Original teaching diagram, not a reproduction of a government emblem.
        x=180+(number%3)*18; y=230
        d.rectangle((x,y,x+600,y+132),fill=red,outline=ink,width=4)
        d.rectangle((x,y+132,x+600,y+132+132),fill=white,outline=ink,width=4)
        d.line((x-15,y-8,x-15,y+275),fill=ink,width=9); d.ellipse((x-23,y-24,x-7,y-8),fill=yellow,outline=ink,width=2)
        d.text((x+190,y+40),'MERAH',font=ImageFont.truetype(BOLD,30),fill='#57232b')
        d.text((x+215,y+173),'PUTIH',font=ImageFont.truetype(BOLD,30),fill=ink)
    elif topic==2:
        d.rounded_rectangle((130,220,345,440),radius=28,fill=blue,outline=ink,width=5)
        d.polygon([(345,265),(455,220),(455,440),(345,395)],fill='#b5d4e7',outline=ink)
        for j in range(4):
            d.arc((445-j*12,245-j*14,610+j*12,415+j*14),-55,55,fill='#4580a2',width=5)
        for j in range(3):
            xx=650+j*95; col=['#e99591','#8bb8db','#e8c95f'][(j+number)%3]
            d.ellipse((xx,273,xx+58,331),fill='#efc7a6',outline=ink,width=3)
            d.rounded_rectangle((xx-18,334,xx+76,462),radius=18,fill=col,outline=ink,width=3)
            d.line((xx+28,462,xx+20,510),fill=ink,width=5);d.line((xx+38,462,xx+48,510),fill=ink,width=5)
    elif topic==3:
        d.polygon([(500,205),(790,275),(740,465),(500,520),(260,465),(210,275)],fill='#df6d6d',outline=ink)
        # Hand-drawn study icons avoid missing-glyph symbols in image viewers.
        centers=[(340,305),(645,305),(500,340),(370,420),(630,420)]
        for x,y in centers:d.ellipse((x-42,y-35,x+42,y+42),fill='#fff8dc',outline=ink,width=3)
        import math
        star=[]
        for j in range(10):
            radius=29 if j%2==0 else 13; angle=-math.pi/2+j*math.pi/5
            star.append((340+math.cos(angle)*radius,305+math.sin(angle)*radius))
        d.polygon(star,fill='#e4b94c',outline=ink)
        for j in range(3):
            yy=288+j*18; d.ellipse((618,yy,652,yy+22),outline=ink,width=4);d.ellipse((638,yy+8,672,yy+30),outline=ink,width=4)
        d.rectangle((492,349,508,389),fill='#8a583c',outline=ink,width=2)
        for cx,cy,rx,ry in [(483,328,25,21),(507,321,27,24),(492,307,23,21),(470,338,19,18),(519,342,19,17)]:d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),fill='#63a86d',outline=ink,width=2)
        d.ellipse((353,405,387,439),fill='#f1d4ae',outline=ink,width=2);d.polygon([(354,416),(332,398),(335,412),(351,423)],fill='#f1d4ae',outline=ink);d.polygon([(386,416),(408,398),(405,412),(389,423)],fill='#f1d4ae',outline=ink);d.ellipse((364,417,370,423),fill=ink);d.ellipse((378,417,384,423),fill=ink)
        d.line((617,444,643,394),fill='#a87539',width=4);d.line((643,444,626,399),fill='#4e9258',width=4)
        for k in range(4):d.ellipse((610+k*7,406-k*8,624+k*7,420-k*8),fill='#e2bd54',outline=ink,width=1)
        for k in range(3):d.ellipse((640+k*4,407+k*9,656+k*4,423+k*9),fill='#fff',outline='#7892a0',width=2)
        d.text((400,475),'SIMBOL SILA PANCASILA',font=ImageFont.truetype(BOLD,17),fill=white)
    elif topic==4:
        # Four family members sharing a table and helping one another.
        for j in range(4):
            xx=210+j*190; col=['#e99591','#8bb8db','#81bd8b','#e8c95f'][(j+number)%4]
            d.ellipse((xx,225,xx+64,289),fill='#efc7a6',outline=ink,width=3)
            d.rounded_rectangle((xx-15,293,xx+79,405),radius=18,fill=col,outline=ink,width=3)
            d.line((xx+28,405,xx+17,456),fill=ink,width=5);d.line((xx+41,405,xx+52,456),fill=ink,width=5)
        d.rounded_rectangle((150,440,850,470),radius=10,fill='#b78158',outline=ink,width=3)
        d.text((420,495),'BERSAMA',font=ImageFont.truetype(BOLD,25),fill='#31556b')
    elif topic==5:
        for j,txt in enumerate(['DENGARKAN','BERGILIRAN','RAPIKAN']):
            yy=220+j*100; d.rounded_rectangle((220,yy,780,yy+72),radius=18,fill=[blue,green,yellow][j],outline=ink,width=3)
            d.rectangle((250,yy+17,288,yy+55),fill=white,outline=ink,width=3)
            d.line((258,yy+36,269,yy+47),fill='#31865c',width=5);d.line((269,yy+47,283,yy+25),fill='#31865c',width=5)
            d.text((315,yy+18),txt,font=ImageFont.truetype(BOLD,24),fill=ink)
    elif topic==6:
        hobbies=['GAMBAR','BOLA','BUKU','MUSIK']; cols=['#f2a1b3','#84b9dc','#f2d477','#9ccf9a']
        for j,label in enumerate(hobbies):
            x=95+j*215; d.rounded_rectangle((x,230,x+180,450),radius=20,fill=cols[(j+number)%4],outline=ink,width=3)
            d.ellipse((x+61,255,x+119,313),fill='#efc7a6',outline=ink,width=2)
            d.rounded_rectangle((x+42,318,x+138,380),radius=18,fill='#fffdf7',outline=ink,width=2)
            d.text((x+28,395),label,font=ImageFont.truetype(BOLD,20),fill=ink)
    elif topic==7:
        colors=['#ed8a82','#69a9d0','#89bd84','#d49ad0'];
        for j in range(4):
            xx=140+j*200; col=colors[(j+number)%4]
            d.ellipse((xx+38,235,xx+105,302),fill='#efc7a6',outline=ink,width=3)
            d.rounded_rectangle((xx+18,307,xx+125,450),radius=25,fill=col,outline=ink,width=3)
            d.ellipse((xx+15,198,xx+130,230),fill=white,outline=ink,width=2)
            d.text((xx+34,202),['HAI','TEMAN','AYO','RUKUN'][(j+number)%4],font=ImageFont.truetype(BOLD,14),fill=ink)
        d.text((393,488),'BERSAMA',font=ImageFont.truetype(BOLD,26),fill='#31556b')
    else:
        d.rectangle((110,340,890,455),fill='#e8d6ba',outline=ink,width=3)
        d.polygon([(100,340),(500,205),(900,340)],fill='#e98577',outline=ink)
        for j in range(3):
            xx=210+j*260; d.rectangle((xx,380,xx+95,455),fill=blue,outline=ink,width=3)
            d.rectangle((xx+29,405,xx+63,455),fill='#b78158',outline=ink,width=2)
        for j in range(3):
            xx=135+j*360; d.rectangle((xx,255,xx+25,355),fill='#85543c');d.ellipse((xx-55,205,xx+80,320),fill=green,outline=ink,width=3)
        d.rounded_rectangle((800,445,875,515),radius=10,fill='#80b9d9',outline=ink,width=3)
        d.text((804,464),'SAMPAH',font=ImageFont.truetype(BOLD,11),fill=ink)
    # Tiny index makes illustrations distinct while keeping them meaningful and legible.
    d.text((850,535),f'KELAS 1 · {number:02d}',font=ImageFont.truetype(FONT,14),fill='#647987')
    folder.mkdir(parents=True,exist_ok=True)
    name=f'{topic:02d}-{number:03d}.png'; im.save(folder/name,'PNG',optimize=True)
    return name

def generate():
    if len(DATA)!=8: raise ValueError('Semua delapan topik harus tersedia.')
    for topic in range(1,9):
        block=DATA[topic]
        for group,expected in [('easy',10),('med',10),('hard',20)]:
            if len(block[group])!=expected: raise ValueError(f'Topik {topic}: {group} needs {expected}, got {len(block[group])}')
        folder=OUT/TOPICS[topic-1][0]/'gambar'
        image_numbers=[2,7,13,19,25,34,42,50] if topic<=4 else [3,10,18,27,36,46,56]
        for n in range(1,101):
            if n<=30:
                ix=(n-1)%10; v=(n-1)//10; base=block['easy'][ix]
                name=NAMES[(topic*5+n*3+v)%len(NAMES)]
                frames=[base[0],f'{name} membawa pulang kartu belajar untuk dibahas bersama keluarga. Pertanyaannya: {base[0]}',f'Sebelum kegiatan kelas dimulai, guru mengajak {name} mengingat kembali: {base[0]}']
                prompt=frames[v]
            elif n<=60:
                ix=(n-31)%10;v=(n-31)//10;base=block['med'][ix]
                name=NAMES[(topic*7+n*2+v)%len(NAMES)]
                # Change the scenario's child when it has a name, preserving its answer and reasoning.
                prompt=replace_name(base[0],name)
                if v==1: prompt='Saat kegiatan berlangsung, '+prompt[0].lower()+prompt[1:]
                elif v==2: prompt='Teman-teman ingin menyelesaikan keadaan itu dengan baik. '+prompt
            else:
                ix=(n-61)%20;v=(n-61)//20;base=block['hard'][ix]
                name=NAMES[(topic*9+n+v)%len(NAMES)]
                prompt=replace_name(base[0],name)
                if v==1: prompt='Sesudah mempertimbangkan semua petunjuk, '+prompt[0].lower()+prompt[1:]
            q(topic,n,prompt,base[1],base[2],base[3])
            if n in image_numbers:
                image=make_image(topic,n,folder)
                items[-1]['prompt']='[GAMBAR: '+image+']\n'+items[-1]['prompt']
                items[-1]['image']=image
    if len(items)!=800: raise ValueError(f'Expected 800 questions, got {len(items)}')
    headers=['mapel','kelas','tingkat','soal','a','b','c','d','kunci','bahasan','gambar','kesulitan']
    by_topic={i:[] for i in range(1,9)}
    for item in items: by_topic[item['topic']].append(item)
    for topic,rows in by_topic.items():
        folder=OUT/TOPICS[topic-1][0];folder.mkdir(parents=True,exist_ok=True)
        with (folder/'impor.csv').open('w',encoding='utf-8-sig',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=headers,quoting=csv.QUOTE_MINIMAL);writer.writeheader()
            for x in rows:
                writer.writerow({'mapel':'ppkn','kelas':'sd_1','tingkat':'basic','soal':x['prompt'],'a':x['a'],'b':x['b'],'c':x['c'],'d':x['d'],'kunci':x['key'],'bahasan':x['why'],'gambar':x['image'],'kesulitan':x['band']})
        normalized=[re.sub(r'\W+',' ',x['prompt'].lower()).strip() for x in rows]
        counts={k:sum(x['band']==k for x in rows) for k in ('mudah','sedang','susah')}
        refs=sorted({x['image'] for x in rows if x['image']})
        audit={'topic':TOPICS[topic-1][1],'semester':TOPICS[topic-1][2],'question_count':len(rows),'difficulty_counts':counts,'image_count':len(refs),'image_files':refs,'unique_prompts':len(set(normalized)),'all_options_distinct':all(len({x[k].casefold().strip() for k in ('a','b','c','d')})==4 for x in rows),'all_keys_valid':all(x['key'] in 'ABCD' for x in rows),'all_explanations_present':all(len(x['why'])>=18 for x in rows),'references_found':all((folder/'gambar'/x).is_file() for x in refs)}
        (folder/'audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        readme=f'''# {TOPICS[topic-1][1]} — Pendidikan Pancasila kelas 1 SD

Semester {TOPICS[topic-1][2]}. Berkas `impor.csv` berisi 100 soal pilihan ganda: 30 mudah, 30 sedang, dan 40 sulit. Tingkat sulit menggunakan situasi dengan beberapa petunjuk dan menuntut alasan/pilihan yang cermat dalam cakupan kelas 1; tidak mengandalkan istilah hukum atau hafalan abstrak.

## Isi folder

1. `impor.csv` — soal, empat pilihan, kunci, pembahasan, tingkat, dan nama gambar.
2. `gambar/` — ilustrasi asli yang dirujuk penanda `[GAMBAR: nama.png]`.
3. `audit.json` — jumlah dan pemeriksaan struktur otomatis.

## Cakupan

Materi diambil dari capaian Fase A dengan bahasa, situasi, dan penalaran yang dibuat konkret untuk kelas 1. Pertanyaan nilai sosial memakai konteks yang cukup agar hanya satu pilihan menjadi tindakan paling tepat; pilihan identitas/kebiasaan tidak menyimpulkan sifat anak dari penampilan atau asalnya.

## Rujukan kurikulum

1. [Capaian Pembelajaran Pendidikan Pancasila, Keputusan BSKAP 046/H/KR/2025](https://kurikulum.kemendikdasmen.go.id/file/1753929861_manage_file.pdf).
2. [Panduan Mata Pelajaran Pendidikan Pancasila Fase A–F, BSKAP 2025](https://kurikulum.kemendikdasmen.go.id/file/panduan/dokumen/2.%20Final%20Panduan%20Mata%20Pelajaran%20Pendidikan%20Pancasila_12_09_2025_Revisi%203.pdf).
3. [Pendidikan Pancasila untuk SD/MI Kelas I, Buku Siswa 2023](https://buku.kemendikdasmen.go.id/katalog/pendidikan-pancasila-untuk-sdmi-kelas-i).
4. [Panduan Guru Pendidikan Pancasila untuk SD/MI Kelas I, Buku Guru 2023](https://static-sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/Pendidikan-Pancasila-BG-KLS-I.pdf).
'''
        (folder/'README.md').write_text(readme,encoding='utf-8')
    (OUT/'README.md').write_text('''# Bank soal Pendidikan Pancasila — Kelas 1 SD\n\nDelapan materi untuk dua semester; masing-masing 100 soal (30 mudah, 30 sedang, 40 sulit), dengan pembahasan dan ilustrasi asli.\n\nBerkas hanya disiapkan untuk ditinjau. Belum diimpor ke aplikasi. Baca `README.md` pada setiap folder materi dan periksa `audit.json`. Acuan resmi dan batas cakupan dijelaskan pada setiap README.\n\n## Materi\n\n'''+''.join(f'{i}. [{name}](./{slug}/README.md) — semester {semester}; 100 soal.\n' for i,(slug,name,semester) in enumerate(TOPICS,1))+f'\nGenerator: [`generate_pancasila_sd1_bank.py`](../../../../../scripts/generate_pancasila_sd1_bank.py).\n',encoding='utf-8')
    print(json.dumps({'topics':8,'questions':len(items),'difficulty_each_topic':{'mudah':30,'sedang':30,'susah':40},'images':sum(len(set(x['image'] for x in rows if x['image'])) for rows in by_topic.values()),'output':str(OUT)},ensure_ascii=False))

if __name__=='__main__': generate()
