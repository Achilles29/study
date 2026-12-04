"""Explicit semantic edits bound to target question and old answer; never blind line-number replacement."""
from build import merged
from pathlib import Path
import json
HERE=Path(__file__).resolve().parent
EDITS='''bahasa-indonesia;1;83;acuan arah bergeser dari jalur ke gedung.
bahasa-indonesia;2;40;Dua orang harus menekan pada saat yang sama.
bahasa-indonesia;2;52;Pertanyaan lokasi tidak dapat dijawab ya atau tidak.
bahasa-indonesia;2;62;Hambatannya syarat janji, bukan arah perjalanan.
bahasa-indonesia;2;69;aturan satu daun tidak cocok dengan adegan dua daun baru.
bahasa-indonesia;2;72;Sela akan melengkapi bacaan yang belum selesai.
bahasa-indonesia;2;82;Pemimpin berkata mereka memilih bukit karena pesan Arga.
bahasa-indonesia;2;86;Juna mengikat simpul keempat setelah tiga temannya.
bahasa-indonesia;2;94;tegaskan syarat tiga lagu berbeda secara bergiliran.
bahasa-indonesia;3;67;jelaskan posisi kedua sampul terbuka saat diukur.
bahasa-indonesia;3;95;Pastikan sebab dan kepastian tetap sesuai sumber.
bahasa-indonesia;4;67;Berapa sepeda sebelum pembukaan pada hari sebanding?
bahasa-indonesia;4;70;Tercatat 24 sepeda; bukti peningkatan belum tersedia.
bahasa-indonesia;4;73;periksa catatan waktu dan konfirmasi pihak listrik.
bahasa-indonesia;4;78;Foto itu arsip Kota M, bukan bukti Kota K hari ini.
bahasa-indonesia;4;88;Apakah lampu selesai dan jadwal sudah dikonfirmasi?
bahasa-indonesia;4;92;Tercatat 46 nama; sekitar 60 orang termasuk pendamping.
bahasa-indonesia;4;95;perkiraan total dan kategori belum cukup pasti.
bahasa-indonesia;4;98;Bagaimana hasil pada hari dan pengukuran sebanding?
bahasa-indonesia;5;62;Sampiran tidak menetapkan profesi pengarang.
bahasa-indonesia;5;76;Janji dan tindakan mendukung nasihat keselarasan.
bahasa-indonesia;5;77;Akhiran an sama, kedekatan bunyinya bervariasi.
bahasa-indonesia;5;79;Empat larik isi dibanding dua larik syarat-nasihat.
bahasa-indonesia;5;86;Larangan itu mendukung keterbukaan mencari ilmu.
bahasa-indonesia;5;90;perubahan hidup memerlukan perhatian dan kerja sama.
bahasa-indonesia;5;95;Mendengarkan tidak menghapus hak menilai.
bahasa-indonesia;5;100;Ada sampiran, nasihat, dan rima silang berpasangan.
bahasa-indonesia;6;31;berterima kasih dan bertukar kabar bacaan.
bahasa-indonesia;6;62;Mengganti terima kasih dan pertanyaan dengan daftar harga.
bahasa-indonesia;6;72;Saya menerima jadwal dan tema; mohon rincian teknisnya.
bahasa-indonesia;6;74;Lina sengaja menahan buku agar Tari tidak membaca.
bahasa-indonesia;6;80;mengubah tanggal tanpa konfirmasi pengirim.
bahasa-indonesia;6;83;menyamakan tawaran baru dengan persetujuan usul awal.
bahasa-indonesia;6;85;Ia merujuk kakak tokoh; bagian itu akan saya perjelas.
bahasa-indonesia;6;91;Laporan hanya mengamati satu meja.
bahasa-indonesia;6;93;perjelas tanggal dan lengkapi pengesahan yang diminta.
bahasa-indonesia;6;94;Diagnosis tambahan tidak bersumber pada informasi surat.
bahasa-indonesia;7;71;B memberi dasar pengamatan dan saran yang terkait.
bahasa-indonesia;7;73;Kontras nomor rendah; dari satu meter sulit terbaca.
bahasa-indonesia;7;85;Kelompok itu belum mendapat giliran seluruhnya.
bahasa-indonesia;7;87;Aturan dunia ajaib perlu tetap dapat diikuti.
bahasa-indonesia;7;88;jelaskan perubahan aturan atau libatkan dua tokoh.
bahasa-indonesia;7;97;tinjau percakapan dan kaitannya dengan konflik.
bahasa-indonesia;8;65;ringkas slide, jelaskan rincian lisan dengan rujukan.
bahasa-indonesia;8;69;Bagaimana tindakan berani kedua tokoh dibandingkan?
bahasa-indonesia;8;75;isi inti, bukti, dan waktu memenuhi rencana.
bahasa-indonesia;8;94;Jeda mana yang membangun ketegangan dalam teks?
bahasa-indonesia;8;95;Ada apresiasi, batas pemahaman, dan rekomendasi bersyarat.
bahasa-indonesia;8;98;Menurut kami, tindakannya beralasan: ia sudah memperingatkan temannya.
bahasa-indonesia;8;100;Ringkas alur, tandai penilaian sendiri, pertahankan rujukan.
ipa;1;30;Agar respons sesuai prosedur dapat dimulai segera.
ipa;1;49;timbang kembali dan catat setiap pelaksanaan.
ipa;1;52;samakan pencahayaan dan pengaturan pengamatan.
ipa;1;54;warna pada kondisi sebanding dan pemeriksaan guru.
ipa;1;57;jangan gunakan; laporkan dan ikuti arahan guru.
ipa;1;60;botol belum berlabel dan belum digunakan.
ipa;1;61;jumlah kecil belum mengatasi semua bahaya yang disebut.
ipa;1;62;hentikan rencana dan minta penilaian guru.
ipa;1;65;Kondisi saat ini tetap perlu diperiksa.
ipa;1;67;samakan tanah dan faktor lain; bedakan cahaya.
ipa;1;69;pengaruh cahaya belum terpisah dari tanah.
ipa;1;74;kenaikan suhu lebih besar di dekat lampu.
ipa;1;76;keadaan awal berbeda dan sampel tiap jenis tunggal.
ipa;1;78;Sampel tunggal diuji pada kondisi berbeda.
ipa;1;80;hasil berbeda, keunggulan jenis belum pasti.
ipa;1;81;telusuri nilai dan catat alasan keputusan.
ipa;1;84;Penyajian perlu mewakili variasi data sah.
ipa;1;86;catatan kondisi B belum cukup untuk perbandingan.
ipa;1;89;Kondisi dan mutu pengukuran perlu dievaluasi.
ipa;1;90;hasil berbeda; kondisi B belum cukup tercatat.
ipa;1;92;Izin awal hanya untuk rancangan baterai kecil.
ipa;1;97;uji pengaruh tutup secara terkontrol bersama guru.
ipa;1;98;laporkan hasil rendah dan perubahan kondisi tutup.
ipa;1;100;meninjau rancangan tanpa menyembunyikan hasil.
ipa;3;59;buat bagian kaki terlihat dengan prosedur aman.
ipa;3;69;Perlu kombinasi ciri struktur dan nutrisi lainnya.
ipa;3;74;Jamur berbeda dalam gabungan struktur dan nutrisi.
ipa;3;79;Nama lokal dapat berbeda pemakaian antardaerah.
ipa;3;82;spesies berbeda dapat satu kelompok lebih luas.
ipa;3;84;Agar kelompok luas tidak disamakan dengan spesies.
ipa;3;87;amati pemberian susu tanpa mengganggu hewan.
ipa;3;90;Warna saja belum mencukupi dasar klasifikasi.
ipa;3;93;dugaan perlu diperkuat data akar dan biji.
ipa;3;95;Nama tidak menggantikan pemeriksaan spesimen.
ipa;3;96;keragaman nyata dapat memerlukan ciri lebih rinci.
ipa;3;100;periksa bukti ketika hasil berbeda.
ipa;4;68;lebih banyak jenis terlihat pada A; upaya amati berbeda.
ipa;4;71;materi berdaur; energi mengalir dan tersebar sebagai panas.
ipa;4;75;kebun bertukar materi dengan lingkungannya.
ipa;4;77;kondisi ikan, suhu, dan kualitas air termasuk oksigen.
ipa;4;82;Tidak ada bukti P memakan Q.
ipa;4;83;ubah cahaya sambil menjaga faktor lain sebanding.
ipa;4;85;bukti keterbatasan sumber daya bersama.
ipa;4;86;Kunjungan belum menjamin penyerbukan dan buah.
ipa;4;87;penyerbukan dan buah pada bunga yang dikunjungi.
ipa;4;92;bandingkan naungan dengan kontrol pada cuaca sama.
ipa;4;93;suhu turun; pengaruh cuaca belum terpisah.
ipa;4;94;Mekanisme masuk akal, besarnya dampak perlu diuji.
ipa;4;97;Besarnya hujan juga memengaruhi limpasan.
ipa;4;100;catatan hujan, lahan, limpasan, dan habitat berkala.
ipa;5;64;distilasi untuk menampung air yang diembunkan.
ipa;5;65;Tidak; massa reaksi tertutup juga dapat tetap.
ipa;5;66;magnet, pelarutan, penyaringan, lalu pemisahan garam.
ipa;5;70;periksa kemurnian dan ulangi pemisahan bila perlu.
ipa;5;72;total semua produk sebanding dengan massa awal.
ipa;5;74;Tekanan gas memerlukan rancangan aman oleh guru.
ipa;5;75;massa awal, sisa, dan gas yang berpindah.
ipa;5;81;tetesan tersebar sementara lalu terpisah kembali.
ipa;5;87;Campuran dan pencahayaan juga memengaruhi warna.
ipa;5;89;bandingkan kelembapan dengan faktor lain sebanding.
ipa;5;91;satu sifat memberi petunjuk, bukan identitas pasti.
ipa;5;95;satu sifat sama belum memastikan identitas sama.
ipa;5;100;catat identitas belum pasti; jangan dicicipi.
ipa;8;67;Yang tampak terang bukan ukuran seluruh benda.
ipa;8;68;Fase dari posisi relatif; bayangan Bumi saat gerhana.
ipa;8;70;kondisi pengamatan dapat menghalangi keterlihatan.
ipa;8;72;Kemiringan orbit membuat Bulan melewati luar bayangan.
ipa;8;74;Gambar datar dapat mengabaikan kemiringan bidang.
ipa;8;75;belajar lewat simulasi; jangan menatap Matahari langsung.
ipa;8;81;jarak P dari Matahari lima kali jarak Bumi.
ipa;8;88;batas bayangan kurang jelas untuk pengukuran setara.
ipa;8;89;Tengah hari Matahari tidak selalu pukul 12.00 resmi.
ipa;8;95;Peresapan, ruang, tumbuhan, dan pemeliharaan berbeda.
ipa;8;96;data satu hari lokal tidak setara tren iklim global.
ipa;8;97;deret suhu multiwilayah jangka panjang yang ditinjau.
ipa;8;99;Tidak; tren rata-rata dapat naik di tengah variasi harian.
ipa;8;100;periksa skala waktu, wilayah, dan metode data.'''
changes=[];files={}
for line in EDITS.splitlines():
 s,n,no,new=line.split(';',3);q=merged(s,int(n))[int(no)-1];assert'existing'not in q
 src=q['source'];p=HERE.parents[1]/src['authoring_file'];assert p.suffix=='.txt'
 lines=files.setdefault(p,p.read_text().splitlines());i=src['line']-1;parts=lines[i].split('|');assert parts[2]==q['answer'],(s,n,no,parts,q['answer']);parts[2]=new;assert len(set(parts[2:6]))==4
 lines[i]='|'.join(parts);changes.append({'subject':s,'material':int(n),'number':int(no),'prompt':q['prompt'],'old':q['answer'],'new':new})
for p,lines in files.items():p.write_text('\n'.join(lines)+'\n')
(HERE/'CHOICE-EDITS.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n');print('Explicit key wording edits:',len(changes))
