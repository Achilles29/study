"""Update the current catalog while retaining the dated stage-one evidence."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/'docs/kurikulum/kelas-05-sd/bank-soal'
audit=json.loads((BASE/'AUDIT-TAHAP-2.json').read_text())
assert audit['status']=='complete'and audit['exact_database_content_matches']==800
(BASE/'README.md').write_text("""# Bank soal kelas 5 SD

1. **Empat mapel selesai: 32 materi / 3.200 soal baru, telah diimpor dan aktif.** [Matematika](matematika/README.md), [Bahasa Indonesia](bahasa-indonesia/README.md), [IPAS](ipas/README.md), dan [Bahasa Inggris](bahasa-inggris/README.md), masing-masing delapan materi / 800 soal.
2. Setiap materi berisi **30 mudah, 30 sedang, 40 sulit**, dengan empat opsi, satu kunci dan pembahasan. Folder materi berisi naskah baca, CSV/checksum, gambar bila digunakan, data penulisan, asal butir, kurasi, review, dan bukti impor.
3. **Tahap 1:** Matematika, Bahasa Indonesia, dan IPAS — 2.400 soal baru. [Rincian](TAHAP-1.md), [acuan dan kurasi](ACUAN-DAN-KURASI.md), [audit saat terbit](AUDIT-TAHAP-1.json). Angka total pada audit tersebut merupakan posisi sebelum tahap 2.
4. **Tahap 2:** Bahasa Inggris — 800 soal baru, 80 konteks, delapan gambar. [Rincian](TAHAP-2.md), [riset dan kurasi](bahasa-inggris/RESEARCH.md), [audit akhir](AUDIT-TAHAP-2.json), [pemeriksaan berkas](VERIFIKASI-TAHAP-2.json).
5. Seluruh 800 soal tahap 2 cocok dengan bank setelah impor, termasuk opsi, kunci, pembahasan dan media. Isi 2.722 cakupan soal kelas 5 yang sudah ada sebelum tahap 2 tetap sama. Semua 3.200 butir dari kedua tahap merupakan ID baru, tanpa menggunakan ID bersama kelas lain.
6. Dengan 275 soal aktif yang sudah ada sebelumnya, total bank kelas 5 sekarang **3.475 soal unik aktif**. Sebanyak 47 draf lama tetap dipertahankan. Angka bank lama tidak dipakai sebagai bukti kelengkapan kurikulum.
7. **Berikutnya: Pendidikan Pancasila → PJOK kelas 5**, kemudian Seni Musik, Seni Rupa, Seni Tari, serta pengayaan yang diizinkan. Agama/kepercayaan, muatan lokal, dan teater tetap dilewati. Empat mapel selesai belum berarti semua mapel kelas 5 selesai.
""")
(BASE/'TAHAP-2.md').write_text("""# Kelas 5 — tahap 2 Bahasa Inggris, 20 November 2026

1. **Bahasa Inggris selesai: delapan materi / 800 soal baru, diimpor dan aktif.** Ini merupakan kelanjutan pertama setelah tiga mapel prioritas pada tahap 1.
2. Semua materi mengikuti [rancangan kelas 5](../bahasa-inggris.md): kegiatan/jadwal, deskripsi, petunjuk/arah, pengalaman lampau, rencana, teks informasi, paragraf, serta percakapan/proyek.
3. Tiap materi memuat 30 mudah, 30 sedang, 40 sulit. Delapan puluh konteks ditulis khusus untuk paket ini; setiap butir mempunyai empat opsi, satu kunci, dan pembahasan. Delapan soal memakai gambar asli.
4. Keterampilan yang dilatih mencakup pemahaman informasi rinci, urutan, rujukan, ringkasan, penggabungan syarat, revisi teks, konfirmasi dialog, serta pembatasan simpulan pada bukti. Tata bahasa tetap berangkat dari konteks sehari-hari Fase C.
5. [Riset dan catatan kurasi](bahasa-inggris/RESEARCH.md) mencatat sumber resmi serta perbaikan draf. Status transisi Bahasa Inggris pada dokumen kelas 5 diperjelas sesuai sumber kementerian: pilihan sampai 2026/2027, wajib mulai 2027/2028.
6. Pemeriksaan sumber mengikat semua 800 kunci dan pembahasan dengan ekspor sesudah pengacakan opsi. Ada 25 jangkar hitungan/penalaran tambahan. Semua gambar dibuka dan diperiksa. [Pemeriksaan](bahasa-inggris/VERIFIKASI.json).
7. [Audit hasil bank](AUDIT-TAHAP-2.json) membandingkan seluruh 800 prompt, opsi berurutan, kunci, pembahasan, tingkat, mapel, kelas, serta media. Hash dan piksel gambar cocok. Isi 2.722 cakupan soal kelas 5 yang telah ada sebelumnya dipertahankan; hitungan soal aktif kelas 1–4 tetap.
8. Progres hanya delapan materi Bahasa Inggris yang diubah menjadi aktif pada tahap ini. Total kelas 5 kini 3.475 soal unik aktif; 47 draf lama tetap ada.
9. Label kesulitan merupakan penilaian editorial, bukan hasil kalibrasi peserta atau jaminan kisi-kisi olimpiade tertentu. Pilihan ganda belum menggantikan asesmen menyimak, berbicara dan tulisan bebas.

## Urutan lanjutan

1. **Pendidikan Pancasila kelas 5**, delapan materi sesuai rancangan tahunan.
2. **PJOK kelas 5**, delapan materi; kedalaman soal diarahkan ke strategi/konsep gerak serta keputusan terkait aktivitas, bukan teka-teki umum yang hanya berlatar olahraga.
3. Setelah kedua mapel itu selesai, lanjut Seni Musik, Seni Rupa dan Seni Tari, lalu pengayaan sesuai cakupan yang diizinkan.
""")
path=ROOT/'docs/kurikulum/bank-soal-progres.md';old=path.read_text()
marker='<!-- sd5-stage2-english-20261120 -->';end='<!-- /sd5-stage2-english-20261120 -->'
section=marker+"\n## Pembaruan 20 November 2026 — Bahasa Inggris kelas 5\n\n1. **Bahasa Inggris kelas 5 selesai dan aktif:** delapan materi / 800 soal baru, tiap materi 30 mudah, 30 sedang, 40 sulit. Delapan puluh konteks dan delapan gambar disertai kunci/pembahasan.\n2. Seluruh 800 butir cocok dengan bank setelah impor; isi 2.722 cakupan soal kelas 5 sebelumnya dipertahankan. [Katalog](kelas-05-sd/bank-soal/bahasa-inggris/README.md), [riset/kurasi](kelas-05-sd/bank-soal/bahasa-inggris/RESEARCH.md), [audit](kelas-05-sd/bank-soal/AUDIT-TAHAP-2.json).\n3. Empat mapel kelas 5 telah diselesaikan pada tahap 1–2: Matematika, Bahasa Indonesia, IPAS dan Bahasa Inggris. Berikutnya **Pendidikan Pancasila, lalu PJOK**; keduanya belum dibuat pada tahap Bahasa Inggris ini.\n"+end
if marker in old:
 assert end in old;new=old[:old.index(marker)]+section+old[old.index(end)+len(end):]
else:new=old.rstrip()+'\n\n'+section+'\n'
assert path.read_text()==old,'Concurrent progress document update.'
path.write_text(new)
print('Current Grade5 catalog and English-only progress section updated.')
