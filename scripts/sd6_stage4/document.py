"""Document the completed stage; guarded root catalog and additive progress notes."""
from build import *
import csv
BASE=ROOT/'docs/kurikulum/kelas-06-sd/bank-soal'
assert not(BASE/'VERIFIKASI-TAHAP-4.json').exists(),'Final catalog frozen; use bounded edits.'
A=json.loads((BASE/'AUDIT-TAHAP-4.json').read_text());assert A['status']=='complete'and A['exact_database_content_matches']==800
S=SUBJECTS[0];NAME='Koding dan Kecerdasan Artifisial'
rows=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
summary=[f'# {NAME} — bank soal kelas 6 SD','',
'1. **Delapan materi, 800 soal diimpor dan aktif.** Setiap materi: 30 mudah, 30 sedang, 40 sulit. Empat materi per semester.',
'2. **Komposisi:** 380 soal baru dan 420 dasar terkurasi dengan ID bersama. ID, isi, urutan opsi, kunci dan versi sumber dipertahankan.',
'3. Mapel pilihan Fase C. Delapan materi mengikuti urutan tahunan Project Pintar; bukan penetapan semua bab wajib nasional untuk kelas 6.',
f'4. [Kurikulum](../../{S}.md), [riset](../RESEARCH-TAHAP-4.md), [audit](../AUDIT-TAHAP-4.json), [katalog kelas](../README.md).','', '## Materi','']
for n in range(1,9):
 p=destination(S,n);r=next(r for r in rows if r['folder']==str(p.relative_to(ROOT)));m=next(m for m in A['materials']if m['number']==n)
 summary.append(f'{n}. [Semester {r["semester"]}: {r["materi"]}]({p.name}/README.md) — 100 aktif; {m["new"]} baru/{m["shared"]} dasar bersama.')
 lines=[f'# {r["materi"]} — {NAME}, kelas 6 SD','',
 f'1. **Semester {r["semester"]}; aktif.** 100 soal: 30 mudah, 30 sedang, 40 sulit. Seluruh 100 isi cocok pada baca balik setelah impor.',
 f'2. **Komposisi:** {m["new"]} baru dan {m["shared"]} dasar terkurasi dengan ID bersama. Seluruh 40 sulit baru dalam delapan konteks, lima pertanyaan per konteks.',
 f'3. **Cakupan:** {ALIGNMENT[S][n]}',
 '4. [Naskah soal, kunci dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [CSV impor](impor.csv), [gambar](gambar/), [asal butir](ASAL-BUTIR.json).',
 '5. [Kurasi](KURASI.json), [bukti impor](import-receipt.json), [status pemeriksaan](review.json), [checksum](impor.csv.sha256).',
 f'6. [Kurikulum](../../../{S}.md), [riset](../../RESEARCH-TAHAP-4.md), [ringkasan tahap](../../TAHAP-4.md), [katalog mapel](../README.md).',
 '7. Kesulitan editorial belum dikalibrasi pada peserta atau seleksi olimpiade tertentu. Pilihan ganda melengkapi praktik pemrograman visual, penggunaan AI yang didampingi, dan proyek.','']
 (p/'README.md').write_text('\n'.join(lines))
(BASE/S/'README.md').write_text('\n'.join(summary)+'\n')
notes=json.loads((HERE/'RESEARCH-NOTES.json').read_text());(BASE/'RESEARCH-NOTES-TAHAP-4.json').write_text(json.dumps(notes,ensure_ascii=False,indent=2)+'\n')
research=['# Riset kelas 6 SD — Koding dan Kecerdasan Artifisial','',
'1. Diperiksa 24 November 2026. Kurikulum aplikasi dibaca sebelum penulisan; riset mendahului penyusunan soal baru. Delapan materi dibagi empat per semester.',
'2. Acuan utama CP Fase C mencakup kelas 5–6 dan empat elemen: berpikir komputasional, literasi digital, literasi/etika AI, serta penggunaan AI sederhana. Simulasi blok visual, kondisi dan data merupakan pengembangan aktivitas aplikasi; tidak mengklaim setiap elemen lintas fase menjadi elemen wajib tersendiri Fase C.',
'3. Mapel bersifat pilihan. Urutan delapan materi dan semester merupakan rancangan tahunan Project Pintar, bukan bab nasional baku. Perintah program dan perilaku model dijelaskan dalam kasus, tanpa mengandaikan perilaku platform atau produk tertentu.',
'4. Cakupan baru: dekomposisi dan ketergantungan tahap; urutan/pengulangan dan keadaan; kondisi, kejadian serta uji batas; data/label; pola semu, kesalahan dan cakupan model; evaluasi keluaran; privasi/izin/keterbukaan; integrasi dan pengujian proyek sekolah.',
'5. **380 baru dan 420 dasar terkurasi.** Seluruh 320 sulit baru dalam 64 konteks, lima pertanyaan per konteks. Mengevaluasi keluaran AI memuat 100 soal baru; tujuh materi lain masing-masing 40 baru dan 60 dasar bersama.',
'6. Dasar dipilih dari Koding/KA kelas 5, sesuai prasyarat: dekomposisi→materi 1; algoritma→2; percabangan dan program visual masing-masing 30→3; data→4; pengenalan AI→5; privasi→7; proyek interaktif→8. Materi 8 menambahkan kebutuhan pengguna, integrasi data, versi, aksesibilitas, uji penerimaan dan percobaan layanan sekolah. Dasar bukan pengganti seluruh kompetensi lanjutan.','',
'## Sumber primer yang dibaca','',
f'1. [Panduan Mata Pelajaran Koding dan Kecerdasan Artifisial 2025]({notes["official_guide"]["url"]}). PDF berhasil diunduh; hash dan ukuran dicatat. Bagian yang dibaca pada hasil Python splitlines: 701–746 (CP Fase C), 1135–1265 (matriks kelas 5/6), 1419–1484 (aktivitas kontekstual). Tidak mengklaim seluruh PDF dibaca.']
for i,r in enumerate(notes['additional_primary_sources'],2):research.append(f'{i}. [{r["url"].split("/")[2]}]({r["url"]}). {r["read_scope"]} Penggunaan: {r["applied"]}')
research+=['','## Kurasi dan batas','',
'1. Konteks, pertanyaan, kunci dan penjelasan baru diperiksa ulang; makna pilihan ditinjau setelah perbaikan dan pengacakan. Ada 64 pemeriksaan makna awal kasus dan 70 cek algoritma, logika, hitungan atau dasar terarah sebagai pelengkap, bukan pengganti pembacaan.',
'2. Diperbaiki: spasi angka/koordinat, ungkapan cabang selain itu yang ambigu, dua uji logika yang perlu laporan keputusan eksplisit, opsi membantu C yang dapat menyiratkan dua petugas, serta sejumlah pengecoh yang kurang relevan. Dua pertanyaan algoritma dikembangkan agar tidak menyalin pertanyaan dasar.',
'3. Sepuluh gambar berbeda dibuka bersama konteks: delapan baru dan dua dasar, pada sepuluh butir. Nomor kartu dipindah setelah bertumpuk dengan bentuk pada pratinjau. Diagram memuat data kasus; transkripsi teks tetap menyediakan aturan dan informasi yang diperlukan.',
'4. Seluruh prompt dan kunci 420 dasar dibaca untuk pemetaan; identitas, versi, opsi, kunci, penjelasan dan gambar diikat ke sumber. Tidak mengklaim kurasi manual penuh baru atas seluruh opsi dasar. Penggunaan ulang dinyatakan terbuka, bukan 800 soal baru.',
'5. Label sulit merupakan penilaian editorial penalaran kasus dengan prasyarat Fase C. Belum dikalibrasi pada peserta atau seleksi olimpiade tertentu. Soal tertulis tidak menggantikan praktik dan pendampingan.',
'6. Aturan izin dan batas bantuan dinyatakan dalam setiap kasus yang membutuhkannya. Tidak memberikan penetapan hukum umum tentang kepemilikan hasil AI; kondisi lisensi harus dibaca pada sumber bahan yang tepat.',
'7. [Catatan sumber/hash](RESEARCH-NOTES-TAHAP-4.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-4.json), [preflight](PREFLIGHT-TAHAP-4.json), [audit impor](AUDIT-TAHAP-4.json), [verifikasi berkas](VERIFIKASI-TAHAP-4.json).','']
(BASE/'RESEARCH-TAHAP-4.md').write_text('\n'.join(research))
(BASE/'TAHAP-4.md').write_text('''# Kelas 6 tahap 4 — Koding dan Kecerdasan Artifisial

1. Selesai 24 November 2026: **delapan materi/800 soal diimpor dan aktif** untuk mapel pilihan Koding dan Kecerdasan Artifisial. Setiap materi 100 butir: 30 mudah, 30 sedang, 40 sulit.
2. **380 baru dan 420 dasar terkurasi dengan ID bersama.** Semua 320 sulit baru dalam 64 konteks, lima pertanyaan per konteks. Materi Mengevaluasi keluaran AI berisi 100 soal baru. Isi dan versi dasar tetap.
3. Riset memakai panduan resmi Fase C serta sumber primer tentang berpikir komputasional, model klasifikasi, privasi anak dan atribusi. Kurasi memperjelas keadaan program, masukan–keputusan pada uji logika, batas petugas dan sejumlah pengecoh. Ada 64 cek makna kasus dan 70 cek algoritma/hitungan/aturan terarah.
4. Sepuluh gambar berbeda pada sepuluh butir diperiksa: delapan baru dan dua dasar. Nomor kartu diperbaiki setelah bertumpuk pada pratinjau. Hash dan piksel sumber/tersimpan cocok setelah impor.
5. Delapan paket lolos format dan preflight sebelum publikasi. Seluruh 800 isi cocok pada baca balik: prompt, empat opsi berurutan, kunci, pembahasan, mapel, kelas, tingkat, status dan media; ID serta versi dasar dipertahankan.
6. Isi 7.200 soal kelas 6 sebelumnya dan 11.200 cakupan kelas 3, 11.200 kelas 4 serta 12.322 kelas 5 tetap utuh pada bidang yang diperiksa. Kelas 6 kini 10 mapel/80 materi/8.000 ID unik aktif pada jalur inti aplikasi.
7. Komposisi kumulatif kelas 6: 3.970 baru dan 4.030 dasar bersama. Hanya delapan baris progres tahap ini diaktifkan; tidak memerlukan perubahan aplikasi atau importer. Seluruh laporan tahap 1–3 dipertahankan.
8. [Katalog mapel](koding-dan-kecerdasan-artifisial/README.md), [katalog kelas](README.md), [riset](RESEARCH-TAHAP-4.md), [audit](AUDIT-TAHAP-4.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-4.json), [verifikasi berkas](VERIFIKASI-TAHAP-4.json), [preflight](PREFLIGHT-TAHAP-4.json).
9. Berikutnya lima jalur pengayaan kelas 6. Disarankan mulai Informatika dan Literasi Digital, lalu Logika dan Berpikir Kritis, Sains Olimpiade IPA, Sosial Olimpiade IPS, serta Koding/KA pradasar dengan pemeriksaan tumpang tindih. Agama/kepercayaan, muatan lokal dan teater tetap dilewati.
10. Tingkat sulit belum dikalibrasi pada peserta atau seleksi tertentu. Daftar aplikasi bukan klaim semua mapel nasional atau seluruh CP Fase C sudah tercakup. Pemeriksaan tidak membuktikan bebas kesalahan mutlak atau seluruh antarmuka sudah diuji.
''')
p=BASE/'README.md';assert p.read_bytes()==(BACKUP/'README.md').read_bytes(),'Concurrent root catalog update: reconcile before replacing.'
t=p.read_text();t=t.replace('Tiga tahap selesai: sembilan mapel, 72 materi, 7.200 soal','Empat tahap selesai: sepuluh mapel, 80 materi, 8.000 soal').replace('3.590 baru dan 3.610','3.970 baru dan 4.030').replace('sebagai 7.200 soal baru','sebagai 8.000 soal baru')
a='6. CSV impor,';b='6. **Tahap 4:** Koding dan Kecerdasan Artifisial (pilihan); 800 aktif (380 baru/420 dasar). [Ringkasan](TAHAP-4.md), [riset](RESEARCH-TAHAP-4.md), [audit](AUDIT-TAHAP-4.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-4.json), [verifikasi berkas](VERIFIKASI-TAHAP-4.json).\n7. CSV impor,';assert a in t;t=t.replace(a,b)
t=t.replace('tahap 3: 32/38.','tahap 3: 32/38; tahap 4: 10/10.').replace('7. Kesulitan editorial','8. Kesulitan editorial')
a='9. [Seni Tari](seni-tari/README.md): 8 materi, 800 aktif; 380 baru/420 dasar bersama.';assert a in t;t=t.replace(a,a+'\n10. [Koding dan Kecerdasan Artifisial](koding-dan-kecerdasan-artifisial/README.md): 8 materi, 800 aktif; 380 baru/420 dasar bersama. Mapel pilihan.')
a='1. Koding dan Kecerdasan Artifisial kelas 6, delapan materi pada jalur inti aplikasi. Kedudukan mapel mengikuti dokumen kurikulumnya; daftar aplikasi tidak berarti semua pilihan wajib diambil.'
b='1. Informatika dan Literasi Digital kelas 6 (pengayaan), delapan materi yang masih kosong. Setelah itu Logika dan Berpikir Kritis, Sains Olimpiade IPA, Sosial Olimpiade IPS, lalu Koding/KA pradasar dengan pemeriksaan tumpang tindih.';assert a in t;t=t.replace(a,b).replace('2. Lanjutkan lima pengayaan kelas 6 yang masih kosong, dengan riset serta pemetaan yang sesuai.','2. Lima pengayaan kelas 6 / 40 materi masih belum dibuat; riset serta pemetaan perlu sesuai kelas dan jalurnya.')
p.write_text(t)
p=ROOT/'docs/kurikulum/bank-soal-progres.md';before=p.read_bytes();assert b'sd6-stage4-koding-20261124'not in before
addition='''

<!-- sd6-stage4-koding-20261124 -->

## Kelas 6 tahap 4 — Koding dan Kecerdasan Artifisial

1. Selesai 24 November 2026: **8 materi/800 soal diimpor dan aktif** untuk mapel pilihan Koding/KA. Setiap materi 30 mudah, 30 sedang, 40 sulit.
2. **380 baru dan 420 dasar terkurasi memakai ID bersama**; seluruh 320 sulit baru dalam 64 konteks. Materi Mengevaluasi keluaran AI seluruhnya baru. Isi dan versi sumber tetap.
3. Seluruh 800 isi cocok pada baca balik, termasuk opsi, kunci, penjelasan, status dan media. Sepuluh gambar berbeda pada sepuluh soal diperiksa; piksel sumber/tersimpan cocok. Isi 7.200 soal kelas 6 sebelumnya serta cakupan kelas 3/4/5 tetap utuh pada bidang yang diperiksa.
4. Kelas 6 kini **10 mapel/80 materi/8.000 ID unik aktif** pada jalur inti aplikasi; 3.970 baru/4.030 dasar bersama. [Katalog](kelas-06-sd/bank-soal/README.md), [ringkasan](kelas-06-sd/bank-soal/TAHAP-4.md), [riset](kelas-06-sd/bank-soal/RESEARCH-TAHAP-4.md), [audit](kelas-06-sd/bank-soal/AUDIT-TAHAP-4.json), [verifikasi isi](kelas-06-sd/bank-soal/VERIFIKASI-ISI-TAHAP-4.json), [verifikasi berkas](kelas-06-sd/bank-soal/VERIFIKASI-TAHAP-4.json).
5. Berikutnya Informatika dan Literasi Digital kelas 6, dilanjutkan empat pengayaan lain. Lima jalur/40 materi masih kosong. Agama/kepercayaan, muatan lokal serta teater tetap dilewati. Daftar aplikasi tidak berarti semua pilihan wajib nasional; label sulit belum dikalibrasi pada peserta atau seleksi tertentu.

<!-- /sd6-stage4-koding-20261124 -->
'''
assert p.read_bytes()==before;p.write_bytes(before.rstrip()+addition.encode())
print('Stage4 subject/material catalogs, research, summary and additive progress notes written.')
