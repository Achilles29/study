"""One-time explicit editorial changes, before publication only."""
from pathlib import Path
import json
from build import merged
from package import destination
HERE=Path(__file__).resolve().parent
# Target numbering is after the 30/30/40 sort, as seen in the review export.
EDITS={
('ips',2,64):['panjang rute dan nama kedua ujung saja.','penyebut skala tanpa cara perjalanan.','jarak garis lurus sebagai pengganti semua kondisi jalan.'],
('ips',2,69):['kedekatan sungai saja pada peta terbaru.','jumlah seluruh banjir tanpa lokasi dan waktu.','ketinggian desa saja tanpa kondisi aliran air.'],
('ips',2,75):['panjang semua rute tanpa keterangan penutupan.','rute tercepat bagi peserta yang dapat memakai tangga saja.','daftar penutupan lama tanpa tanggal pembaruan.'],
('ips',2,79):['jenis tanaman saja untuk menetapkan profesi semua warga.','luas sawah saat ini sebagai bukti seluruh kegiatan masa lalu.','rata-rata hujan tanpa informasi kegiatan penduduk.'],
('ips',2,88):['jarak laut terpendek sebagai satu-satunya penentu akses.','frekuensi kapal tanpa waktu kedatangan dari rumah.','jarak rumah ke dermaga tanpa jadwal kapal.'],
('ips',2,93):['luas arsiran tanpa data kondisi lereng.','jumlah rumah tanpa lokasi dan keadaan tanah.','satu foto terbaru tanpa riwayat hujan atau penggunaan lahan.'],
('ips',2,100):['kepadatan rata-rata saja untuk menunjuk lokasi rumah pengguna.','total penduduk tanpa letak permukiman atau jalan.','luas wilayah tanpa kebutuhan pengguna layanan.'],
('ips',4,64):['daftar penjualan kembali keranjang jadi.','bukti pembelian keranjang siap jual saja.','catatan pengiriman dari toko ke keluarga saja.'],
('ips',4,69):['jumlah pesanan tanpa perkiraan kapan bahan siap.','jadwal semula tanpa perubahan kondisi bahan.','kapasitas maksimum tanpa kondisi produksi saat ini.'],
('ips',4,75):['waktu tiba saja tanpa biaya atau mutu penanganan.','biaya saja tanpa kecocokan jadwal pembeli.','jarak saja tanpa jangkauan layanan pengantaran.'],
('ips',4,78):['harga jual saja tanpa catatan stok atau pesanan.','stok hari ini tanpa kapasitas atau lama gangguan.','jumlah pesanan tanpa data bahan dan pemenuhan.'],
('ips',4,81):['harga layanan saja meski barang tiba lewat tenggat.','kecepatan yang diiklankan tanpa ketentuan tanggal tiba.','biaya tambahan saja tanpa rincian jadwal layanan.'],
('ips',4,83):['jumlah kendaraan tanpa jadwal untuk pesanan ini.','harga awal tanpa syarat keterlambatan layanan.','jarak kantor kurir tanpa ketentuan pengiriman.'],
('ips',4,89):['penerimaan penjualan saja dianggap sama dengan keuntungan.','jumlah botol dibuat dianggap semuanya sudah laku.','stok tersisa saja tanpa penerimaan dan biaya.'],
('ips',4,99):['pujian terhadap foto tanpa mencoba fungsi produk.','jumlah yang bersedia menerima gratis tanpa harga jual.','penampilan contoh tanpa ketahanan atau minat membeli.'],
('ips',8,68):['jumlah pengguna saja tanpa hambatan atau alternatif.','biaya pembangunan saja tanpa kebutuhan akses.','lebar jalan saja tanpa letak sekolah dan alur pengguna.'],
('ips',8,74):['dugaan ada relawan tanpa konfirmasi tugasnya.','biaya rencana lama tanpa rincian pelaksana.','jumlah alat tanpa pemeriksaan akses informasinya.'],
('ips',8,83):['jumlah pembeli saja tanpa waktu kebisingan.','jam yang direncanakan tanpa bukti pelaksanaannya.','keluhan satu pihak sebagai pengganti seluruh catatan.'],
('ips',8,96):['biaya termurah saja tanpa pemeriksaan keselamatan.','rute saja tanpa kebutuhan siswa yang belum diwawancarai.','suara daring terbanyak tanpa memeriksa cakupan responden.'],
('ips',1,62):['jumlah foto tanpa tanggal dianggap memastikan tahun pindah.','keadaan rumah sekarang dianggap menjelaskan alasan dahulu.','pendapat penonton tanpa hubungan dengan keputusan pindah.'],
('ips',1,68):['pasar pasti dipindah karena jalan utama baru dibangun.','semua pedagang pindah pada hari yang sama.','perubahan lokasi membuktikan seluruh pedagang lebih untung.'],
('ips',1,82):['jarak pada foto saja tanpa waktu tempuh.','jumlah gedung saja tanpa keterjangkauan murid.','biaya perjalanan saja tanpa keamanan dan kebutuhan pengguna.'],
('ips',1,100):['perubahan fungsi pasti disetujui seluruh warga.','seluruh manfaat perubahan sudah terbukti dari foto.','bangunan lama hilang sehingga semua hubungan sosial berakhir.'],
('ips',3,75):['harga termurah tanpa jenis pekerjaan yang termasuk.','waktu pengerjaan tanpa mutu atau bahan pengganti.','jumlah pelanggan tanpa rincian layanan yang ditawarkan.'],
('ips',3,82):['popularitas iklan tanpa kecocokan alat untuk tugas.','jumlah isi paket tanpa harga dan kebutuhan.','harga paling tinggi dianggap menjamin kegunaan terbaik.'],
('ips',5,75):['jumlah kendaraan saja tanpa jam kedatangannya.','keluhan satu pengguna tanpa alur dan waktu kejadian.','luas pasar saja tanpa jalur akses atau jadwal bongkar.'],
('ips',5,78):['pendapatan bersama saja tanpa pembagian beban.','kesepakatan awal tanpa memeriksa pelaksanaannya.','biaya total saja tanpa bagian yang ditanggung setiap kelompok.'],
('ips',5,97):['jumlah laporan masuk tanpa status penanganan.','nama petugas saja tanpa tahap atau kendala layanan.','tanggal pengiriman ulang tanpa memeriksa jalur tindak lanjut.'],
('ips',6,65):['ketajaman batu saja dianggap membuktikan buatan manusia.','bentuk mirip alat tanpa bekas pakai atau konteks.','kedekatan dengan fosil dianggap membuktikan batu dikerjakan.'],
('ips',6,71):['bentuk benda saja untuk menentukan tahun tepat.','kedalaman saja tanpa memeriksa lapisan yang terganggu.','warna tanah saja untuk menyamakan umur semua situs.'],
('ips',6,79):['jumlah wadah saja dianggap memastikan hunian permanen.','satu alat pertanian tanpa waktu dan konteks hunian.','pola rumah sekarang dianggap sama dengan pola situs lama.'],
('ips',6,85):['kemiripan bentuk saja dianggap memastikan asal yang sama.','jarak antarsitus tanpa umur atau bahan temuan.','asal bahan saja tanpa hubungan waktu antarpenemuan.'],
('ips',6,94):['banyak cangkang saja dianggap memastikan kegiatan manusia.','keadaan pantai sekarang tanpa penanggalan timbunan.','satu alat tanpa hubungan dengan lapisan cangkang.'],
('ips',7,63):['kesamaan nama motif saja dianggap memastikan pembuat pertama.','jumlah keluarga yang memakai motif tanpa urutan waktu.','pendapat terbanyak tanpa contoh karya yang dapat ditelusuri.'],
('ips',7,74):['jumlah unduhan dianggap sama dengan kemampuan mempraktikkan.','tersedianya video tanpa bukti proses belajar.','jumlah rekaman saja tanpa pemahaman peserta.'],
('ips',7,78):['jumlah wisatawan hari ini tanpa periode pembanding.','pendapatan penjual saja tanpa beban warga sekitar.','satu acara ramai dianggap mewakili semua musim kunjungan.'],
('ips',7,83):['kemiripan bunyi istilah saja dianggap bukti jalur pengaruh.','harga produk saat ini tanpa sejarah istilah dan teknik.','pendapat pemilih terbanyak tanpa sumber bertanggal.'],
('ips',7,98):['jumlah hadir pada pembukaan saja tanpa kelanjutan belajar.','tersedianya alat tanpa peserta yang mempraktikkan.','jumlah unggahan tanpa keterlibatan pelaku tradisi.'],
('pendidikan-pancasila',2,74):['jumlah pelapor saja tanpa kelengkapan informasi.','penilaian petugas terhadap cara lisan saja.','banyak formulir tercetak tanpa catatan hambatan pengguna.'],
('pendidikan-pancasila',2,76):['waktu tenggat saja tanpa kesiapan alat dikembalikan.','keluhan penerima tanpa memeriksa ketersediaan petugas.','catatan pinjam tanpa penjelasan kejadian saat pengembalian.'],
('pendidikan-pancasila',3,63):['kedekatan petugas dengan kelompok peminjam.','batas waktu saja tanpa kesiapan penerimaan.','keluhan kelompok berikut tanpa kronologi pengembalian.'],
('pendidikan-pancasila',3,83):['jumlah halaman saja tanpa menguji keterbacaan.','tanda suka poster tanpa pengalaman peserta sasaran.','besar berkas saja dianggap menjamin akses isinya.'],
('pendidikan-pancasila',4,79):['besarnya poster tanpa pengalaman pembagian peran.','jumlah daerah pada poster tanpa akses mencoba tugas.','keseragaman tugas tanpa memeriksa kebutuhan anggota.'],
('pendidikan-pancasila',5,65):['jumlah pemilih A saja tanpa jumlah hadir baru.','hasil lama ditambah satu suara A tanpa pemungutan baru.','jumlah suara sah saja tanpa aturan tentang yang hadir.'],
('pendidikan-pancasila',5,68):['biaya A saja tanpa kepastian ruang.','jumlah pendukung A saja tanpa akses tempat.','ketersediaan ruang saja tanpa akses dan biaya.'],
('pendidikan-pancasila',5,73):['total tiap usul tanpa mengetahui komponen yang termasuk.','jumlah pendukung masing-masing usul tanpa rincian biaya.','harga awal tanpa biaya pelaksanaan yang diperlukan.'],
('pendidikan-pancasila',6,72):['jumlah kapal saja tanpa keterjangkauan warga.','kelancaran pusat saja tanpa hubungan dengan pulau lain.','jadwal seragam tanpa mempertimbangkan kebutuhan wilayah.'],
('pendidikan-pancasila',6,83):['jarak lurus saja tanpa jalur yang dapat digunakan.','wilayah administrasi sama saja tanpa syarat layanan.','fasilitas terdekat di peta tanpa memeriksa keterjangkauan.'],
('pendidikan-pancasila',6,88):['kesamaan slogan tanpa pembagian tugas.','jumlah bantuan tanpa rencana penerimaan.','janji waktu lama tanpa kabar saat keadaan berubah.'],
('pendidikan-pancasila',7,62):['banyaknya pendukung panitia tanpa hasil penilaian.','contoh sukses satu daerah sebagai dasar menolak daerah lain.','nama peserta tanpa perbandingan dengan kriteria tugas.'],
('pendidikan-pancasila',7,68):['menyediakan notula saja tanpa ruang memberi tanggapan.','menambah undangan tanpa mengatasi hambatan jadwal.','membuka rapat daring saja tanpa menilai akses pesertanya.'],
('pendidikan-pancasila',7,70):['asal daerah penutur saja dianggap menjelaskan seluruh kejadian.','jumlah teman pelaku dianggap membuktikan ejekan diterima.','logat dianggap tidak dipahami meski isi sudah dimengerti.'],
('pendidikan-pancasila',7,90):['jumlah karya sama tanpa memeriksa akses mencoba.','jumlah jabatan saja tanpa dasar pembagian peran.','keberhasilan anggota lama saja tanpa dukungan bagi pemula.'],
('pendidikan-pancasila',8,61):['jumlah buku dikembalikan saja tanpa alur antrean.','ukuran kotak saja tanpa waktu kehadiran petugas.','keluhan satu hari dianggap mewakili semua hari layanan.'],
('pendidikan-pancasila',8,63):['kurangnya kotak dianggap satu-satunya penyebab.','banyaknya peminjam dianggap pasti dapat dikurangi.','buku tebal dianggap penyebab utama tanpa pengamatan.'],
('pendidikan-pancasila',8,66):['foto taman saja tanpa pembagian kerja.','jumlah jam kerja saja tanpa hasil atau kesempatan ikut.','jumlah anggota saja tanpa catatan pelaksanaan tugas.'],
('pendidikan-pancasila',8,79):['persetujuan penulis saja tanpa uji pembaca.','jumlah kalimat lebih sedikit dianggap pasti lebih jelas.','tampilan baru saja tanpa pemeriksaan pemahaman.'],
('pendidikan-pancasila',8,92):['jumlah bahan siap dianggap sama dengan izin pemasangan.','usul ketua dianggap sama dengan persetujuan pengelola.','rak selesai dibuat dianggap membuktikan lokasi sudah disetujui.'],
}
records=[]
for (s,n,no),wrong in EDITS.items():
 assert not (destination(s,n)/'import-receipt.json').exists()
 q=merged(s,n)[no-1]
 assert 'existing'not in q and q['difficulty']=='sulit',(s,n,no)
 p=HERE/f'{s}-{n:02}.txt';lines=p.read_text().splitlines();i=q['source']['line']-1;a=lines[i].split('|')
 assert len(a)==7 and a[2]==q['answer'] and len(set([a[2],*wrong]))==4
 records.append({'subject':s,'material':n,'number':no,'question':a[1],'before':a[3:6],'after':wrong})
 a[3:6]=wrong;lines[i]='|'.join(a);p.write_text('\n'.join(lines)+'\n')
(HERE/'DISTRACTOR-EDITS.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
print('Replaced distractors for',len(records),'hard questions; inspect binding before export.')
