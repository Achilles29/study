"""Reuse explicitly mapped, previously curated Phase B materials with current content."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sd4_bank'))
from package import ROOT,source,take,export
p='docs/kurikulum/kelas-03-sd/bank-soal/'
export('pendidikan-pancasila',3,source(p+'pendidikan-pancasila/03-hak-kewajiban-serta-tanggung-jawab'),['100 butir Fase B terkurasi pada hak belajar, kewajiban, akses, pemenuhan kebutuhan dan tanggung jawab warga sekolah.','ID dan isi terkini digunakan bersama; tidak dibuat salinan soal. Tingkat sulit berupa penalaran kontekstual, bukan klaim olimpiade Pancasila nasional.'])
export('pendidikan-pancasila',6,source(p+'pendidikan-pancasila/05-musyawarah-dalam-kelompok'),['100 butir Fase B terkurasi: kesetaraan akses usul, pembaruan informasi, syarat keputusan, penjadwalan dan tanggung jawab pelaksanaan.','Syarat suara atau pemilihan dalam kasus adalah kesepakatan rekaan yang dinyatakan dalam soal, bukan peraturan konstitusi yang berlaku universal.'])
export('bahasa-inggris',1,source(p+'bahasa-inggris/02-rutinitas-harian'),['100 butir Fase B tentang rutinitas sehari-hari, urutan, kebiasaan, tanggapan dan pemaknaan keterangan kegiatan.','Kosakata dan struktur mengikuti naskah Fase B yang sudah dikurasi; penalaran dilakukan pada konteks, bukan tata bahasa tingkat lanjut.'])
items=take(source(p+'bahasa-inggris/03-benda-serta-tempat-sekolah'),[18,18,24])+take(source(p+'bahasa-inggris/06-petunjuk-arah-sederhana'),[12,12,16])
export('bahasa-inggris',3,items,['60 butir benda/tempat sekolah dan 40 butir lokasi/arah dipetakan ke deskripsi tempat.','Fokus membaca posisi, hubungan tempat, rujukan, perubahan lokasi dan petunjuk berdasarkan konteks; tidak menggunakan lokasi dunia nyata sebagai rute perjalanan.'])
export('bahasa-inggris',7,source(p+'bahasa-inggris/08-menulis-pesan-singkat'),['100 butir pesan fungsional yang dapat dibaca dan ditanggapi: penerima, maksud, izin, perubahan rencana, kebutuhan isi, batas informasi.','Pilihan ganda menilai pemahaman serta pemilihan pesan yang sesuai; produksi tulisan bebas membutuhkan penilaian tambahan.'])
for target,folder in [(1,'01-kombinasi-gerak-dasar'),(2,'02-permainan-bola-kecil-modifikasi'),(3,'03-permainan-bola-besar-modifikasi'),(6,'05-gerak-berirama')]:
 export('pjok',target,source(p+'pjok/'+folder),['100 butir Fase B terkurasi pada kontrol, kombinasi/penyesuaian gerak, strategi dan pembacaan data hasil latihan.','Pengetahuan dan penalaran tidak menggantikan penilaian praktik gerak. Aturan permainan modifikasi ditetapkan dalam konteks soal.','Tidak memakai capaian nadi atau hasil latihan untuk diagnosis kesehatan atau penilaian menyeluruh setiap anak.'])
