"""Write stage2 documentation without replacing stage1 catalogs or thread changes."""
from pathlib import Path
import csv,json
from package import destination,ROOT
HERE=Path(__file__).resolve().parent;BASE=ROOT/'docs/kurikulum/kelas-07-smp/bank-soal'
report=json.loads((BASE/'AUDIT-TAHAP-2.json').read_text());assert report['status']=='complete'
progress=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
names={'bahasa-inggris':'Bahasa Inggris','pendidikan-pancasila':'Pendidikan Pancasila','ips':'IPS'}
for s,title in names.items():
 entries=[x for x in report['materials']if x['subject']==s]
 readme=[f'# {title} — bank soal kelas 7 SMP','','1. Delapan materi untuk satu tahun ajaran; materi 1–4 semester 1, materi 5–8 semester 2.','2. Seluruh 800 soal aktif dan cocok saat baca balik database; tiap materi 30 mudah, 30 sedang, 40 sulit.',f"3. Komposisi: {sum(x['new']for x in entries)} soal baru dan {sum(x['shared']for x in entries)} soal prasyarat terkurasi dengan ID bersama. Seluruh 320 sulit adalah soal baru.",'4. Soal dasar bersama tetap menggunakan ID, isi, dan versi sumber. Label sulit adalah penilaian editorial dan belum dikalibrasi pada peserta olimpiade.','5. Bab mengikuti rancangan tahunan aplikasi serta CP Fase D, bukan urutan bab wajib nasional.','','## Materi','']
 for e in entries:
  p=ROOT/e['folder'];row=next(x for x in progress if x['folder']==e['folder']);auth=json.loads((p/'AUTHORING.json').read_text());shared=[q for q in auth if'existing'in q];align=list(dict.fromkeys(q['source']['alignment']for q in shared));review=json.loads((p/'review.json').read_text())
  text=[f"# {row['materi']} — kelas 7 SMP",'',f"1. Mata pelajaran: {title}; semester {row['semester']}; materi {row['nomor_materi']}.",'2. Status: **aktif**, 100 soal cocok dengan isi database setelah impor.','3. Kesulitan: 30 mudah, 30 sedang, 40 sulit.',f"4. Asal: {e['new']} baru, {e['shared']} prasyarat ber-ID bersama; seluruh 40 sulit baru. ID dan versi sumber tidak diubah.",'5. Beberapa soal memakai satu bacaan atau kasus bersama. Jumlah butir tidak sama dengan jumlah konteks independen.','6. Label kesulitan belum dikalibrasi peserta. Pilihan ganda tidak menggantikan praktik bahasa, partisipasi, presentasi, atau penyelidikan lapangan.','7. Berkas terbit dibekukan; revisi memerlukan pemeriksaan versi, asal butir, serta dampak pada ID bersama.','','## Berkas pemeriksaan','','1. [Soal, pilihan, kunci, pembahasan, dan gambar](SOAL-DAN-PEMBAHASAN.md).','2. [CSV impor](impor.csv) dan [checksum](impor.csv.sha256).','3. [Asal setiap butir](ASAL-BUTIR.json) dan [naskah terstruktur](AUTHORING.json).','4. [Catatan kurasi](KURASI.json) dan [manifest review](review.json).','5. [Bukti impor dan ID tersimpan](import-receipt.json).']
  if align:text+=['','## Pemetaan prasyarat','']+[f'{i}. {a}'for i,a in enumerate(align,1)]
  text+=['','## Gambar','']+[f'{i}. [{name}](gambar/{name}).'for i,name in enumerate(review['sha256_images'],1)]
  text+=['','[Kembali ke mata pelajaran](../README.md).',''];(p/'README.md').write_text('\n'.join(text))
  readme.append(f"{e['number']}. [{row['materi']}]({p.name}/README.md) — semester {row['semester']}; 100 aktif; {e['new']} baru/{e['shared']} prasyarat bersama.")
 readme+=['','1. [Riset dan batas sumber](../RESEARCH-TAHAP-2.md).','2. [Audit impor](../AUDIT-TAHAP-2.json).','3. [Katalog kelas 7](../README.md).',''];(BASE/s/'README.md').write_text('\n'.join(readme))
research='''# Riset kelas 7 — Bahasa Inggris, Pendidikan Pancasila, IPS

1. Pemeriksaan 29 November 2026. CP Fase D mencakup kelas 7–9. Pembagian delapan bab per mapel, empat per semester, mengikuti rancangan satu tahun aplikasi pada folder kelas 7. Tidak diklaim sebagai urutan bab tunggal yang diwajibkan pemerintah.
2. [Panduan Bahasa Inggris 2025](https://repositori.kemendikdasmen.go.id/33628/): bagian capaian Fase D, interaksi, teks pendek, tujuan komunikasi, informasi tersurat/tersirat, dan presentasi. PDF resmi dari cache diperiksa secara lokal karena repositori sempat tidak stabil. Soal baru menilai fungsi ujaran, rujukan, konteks, syarat, kronologi, perbedaan kebiasaan dan rencana, serta revisi laporan. Percakapan dan bacaan merupakan karya latihan.
3. [Panduan Pendidikan Pancasila 2025](https://repositori.kemendikdasmen.go.id/33626/): CP Fase D dan materi esensial empat elemen. Pemetaan meliputi sejarah perumusan, norma, hak/kewajiban, kebhinnekaan, musyawarah, NKRI, kesetaraan, dan partisipasi sekolah. Enam puluh dasar pada bab 4 menguatkan prasyarat kerja sama/persatuan; empat puluh baru menilai kebhinnekaan secara khusus.
4. [Panduan IPS 2025](https://repositori.kemendikdasmen.go.id/33629/): CP Fase D dan bagian ruang, sejarah, kegiatan ekonomi, hubungan sosial, serta keterampilan penyelidikan. PDF berhasil diunduh dari [mirror resmi kurikulum](https://kurikulum.kemendikdasmen.go.id/file/panduan/dokumen/12.%20Final%20Panduan%20Mata%20Pelajaran%20IPS_12_09_2025_Revisi%203.pdf). Bagian relevan dibaca melalui hasil ekstraksi; tidak mengklaim membaca setiap halaman.
5. [Penjelasan Setneg tentang rangkaian perumusan Pancasila](https://www.setneg.go.id/baca/index/siaran_pers_merayakan_hari_lahir_pancasila_1_juni_2017_dengan_upacara_bendera_dan_pekan_pancasila) serta [katalog naskah sumber BPIP/ANRI](https://bpip.go.id/public/buku/naskah-sumber-arsip-dasar-negara-i/): membedakan gagasan 1 Juni, Piagam Jakarta 22 Juni, dan pengesahan 18 Agustus 1945. Katalog dan ringkasan dibaca; bukan seluruh buku arsip 320 halaman. Sumber rekaan pada latihan diberi penanda, tidak diperlakukan sebagai kutipan tokoh asli.
6. [UUD 1945 pascaamendemen dari MK](https://www.mkri.id/public/content/profil/kedudukan/UUD_1945_Perubahan%204.pdf) dan [naskah pada JDIH DPR](https://jdih.dpr.go.id/setjen/index/id/UUD-1945-BAGIAN-PERTIMBANGAN-DAN-DOKUMENTASI-INFORMASI-HUKUM) dipakai untuk memeriksa konsep negara kesatuan/kepulauan, kesetaraan, hak, dan pendidikan. Temuan penting: berkas bernama UUD1945.pdf pada peraturan.go.id berisi naskah asli sebelum amendemen, sehingga tidak dipakai sebagai naskah konsolidasi terkini. Kedua hash dibedakan dalam catatan riset.
7. [Modul praaksara Puskur 2022 Fase D](https://static.perangkat-ajar.belajar.id/Modul%20Ajar%20Ilmu%20Pengetahuan%20Sosial%20%28IPS%29%20-%20Kehidupan%20Masyarakat%20Masa%20Praaksara%20-%20Fase%20D.pdf): tujuan dan bagian pengantar/periodisasi dipakai sebagai rujukan topik. Dokumen lama ini tidak menggantikan CP 2025. Latihan membedakan artefak/fosil, posisi temuan, urutan relatif/tanggal pasti, serta kemungkinan teknologi dan cara memperoleh pangan yang bertumpang tindih. Tidak memakai periodisasi sebagai peringkat martabat manusia.
8. Peta dan wilayah model, kasus keluarga, rapat, layanan, serta angka ekonomi merupakan data latihan; tidak mengklaim menggambarkan batas negara aktual, kondisi layanan nyata, atau aturan nasional semua rapat. Ambang enam hadir dan lebih dari separuh suara adalah aturan simulasi yang dinyatakan di bacaan.
9. Pemilihan prasyarat diperketat: sumber uang sederhana untuk IPS kebutuhan, RT/RW untuk wawasan Nusantara, fakta benda budaya untuk anti diskriminasi, dan keragaman budaya untuk lembaga sosial tidak dipaksakan. Bab yang kurang cocok ditulis baru seluruhnya. Fondasi terpilih diperiksa pemetaannya dan diikat dengan versi aktif/ID; tidak diklaim seluruh 960 dibaca manual ulang satu demi satu pada tahap ini.
10. Ada 1.440 soal baru pada 208 bacaan/kasus baru; 960 prasyarat bersama dari paket yang telah terkurasi. Seluruh 960 sulit baru. Beberapa pertanyaan satu kasus menilai kompetensi berbeda, sehingga bukan 2.400 cerita independen. Tidak menyalin latihan buku. Pilihan ganda tidak menggantikan praktik, musyawarah, atau penelitian langsung.
11. Kurasi mencakup pemeriksaan bahasa, syarat, cakupan simpulan, kunci, penjelasan, dan opsi. Ada 192 peringkasan rumusan kunci, enam perbaikan lanjutan, tujuh perbaikan tata bahasa, serta 58 penggantian kelompok pengecoh sulit dengan alternatif yang masih sesuai kasus. Kekeliruan draf tentang pengungkapan pribadi, label sebab produksi, dan publikasi identitas diperbaiki sebelum terbit. Sebanyak 84 pemeriksaan perhitungan/ketentuan dan pengikatan jawaban tercatat terpisah; angka ini bukan jumlah soal yang terbukti secara matematis.
12. Seluruh 24 gambar baru dan tiga gambar sumber berbeda diperiksa pada lembar kontak. Ada 27 gambar berbeda pada 35 referensi; hash dan piksel yang tersimpan cocok. Seluruh 24 preflight native lulus sebelum impor, lalu 2.400 isi diperiksa dengan baca balik. Seluruh 54.261 soal lama, opsi, versi, metadata, serta cakupan awal tetap persis. Hanya 960 cakupan baru ditambahkan ke ID prasyarat yang dinyatakan.
13. Label sulit adalah keputusan editorial, belum hasil uji peserta atau kalibrasi olimpiade tertentu. Bahasa dan kewargaan mengutamakan analisis sesuai tingkat SMP, tidak memaksakan hitungan yang tidak relevan. Pemeriksaan mengurangi risiko kesalahan, bukan jaminan tanpa kesalahan pada seluruh tafsir atau pengalaman antarmuka.
14. Bukti: [URL dan hash riset](../../../../scripts/smp7_stage2/RESEARCH.json), [84 pemeriksaan penalaran terpilih](../../../../scripts/smp7_stage2/REASONING-VERIFICATION.json), [audit database](AUDIT-TAHAP-2.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-2.json), dan [verifikasi berkas](VERIFIKASI-BERKAS-TAHAP-2.json).
'''
(BASE/'RESEARCH-TAHAP-2.md').write_text(research)
marker='smp7-stage2-20261129'
def append_once(p,text):
 current=p.read_text();assert marker not in current,p
 p.write_text(current+f'\n<!-- {marker} -->\n\n'+text+f'\n<!-- /{marker} -->\n')
append_once(BASE/'README.md','''## Tahap 2 selesai — Bahasa Inggris, Pendidikan Pancasila, IPS

1. Tambahan 24 materi/2.400 aktif, seluruh delapan materi per mapel. Tiap materi 30 mudah, 30 sedang, 40 sulit, dengan kunci serta pembahasan.
2. Komposisi 1.440 baru/960 prasyarat terkurasi ber-ID bersama. Seluruh 960 sulit baru. Dasar tetap menggunakan ID dan versi sumber; beberapa soal berbagi bacaan atau kasus. Kesulitan belum dikalibrasi peserta olimpiade.
3. Semua 2.400 cocok saat baca balik; 27 gambar berbeda pada 35 referensi cocok hash dan piksel. Seluruh 54.261 soal lama beserta opsi, versi, metadata, dan cakupannya tetap utuh.
4. Kumulatif kelas 7 kini **6 mapel/48 materi/4.800 soal aktif**. Tahap 1 di atas dipertahankan sebagai riwayat; rekomendasi tiga mapelnya telah diselesaikan tahap ini.
5. [Bahasa Inggris — 8 materi/800 aktif](bahasa-inggris/README.md).
6. [Pendidikan Pancasila — 8 materi/800 aktif](pendidikan-pancasila/README.md).
7. [IPS — 8 materi/800 aktif](ips/README.md).
8. [Riset dan kurasi tahap 2](RESEARCH-TAHAP-2.md), [audit database](AUDIT-TAHAP-2.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-2.json), [verifikasi berkas](VERIFIKASI-BERKAS-TAHAP-2.json).
9. Berikutnya disarankan **PJOK, Informatika, serta Koding dan Kecerdasan Artifisial**. Mapel seni/prakarya dan pengayaan lain masih menunggu. Teater, agama/kepercayaan, serta muatan lokal tetap dilewati sesuai instruksi.''')
append_once(ROOT/'docs/kurikulum/bank-soal-progres.md','''## Kelas 7 tahap 2 — tiga mapel berikutnya selesai

1. 29 November 2026: Bahasa Inggris, Pendidikan Pancasila, IPS, masing-masing delapan materi; total tambahan 24 materi/2.400 aktif.
2. Setiap materi 100 soal dengan 30 mudah/30 sedang/40 sulit. Komposisi 1.440 baru/960 prasyarat ber-ID bersama; seluruh 960 sulit baru. Label kesulitan belum dikalibrasi peserta.
3. Semua isi cocok saat baca balik database. Seluruh 54.261 soal lama, opsi, versi dan cakupan awal tetap utuh. Ada 27 gambar berbeda pada 35 referensi yang cocok hash/piksel.
4. Kumulatif kelas 7: enam mapel, 48 materi, 4.800 aktif. Belum seluruh kelas 7 selesai. Berikutnya PJOK, Informatika, Koding dan Kecerdasan Artifisial.
5. [Katalog kelas 7](kelas-07-smp/bank-soal/README.md), [riset](kelas-07-smp/bank-soal/RESEARCH-TAHAP-2.md), [audit](kelas-07-smp/bank-soal/AUDIT-TAHAP-2.json).''')
append_once(ROOT/'docs/kurikulum/README.md','''Bank soal kelas 7 tahap 2 selesai: Bahasa Inggris, Pendidikan Pancasila, IPS, tambahan 24 materi/2.400 aktif. Kumulatif kini [enam mapel/48 materi/4.800 aktif](kelas-07-smp/bank-soal/README.md). Soal prasyarat bersama ditandai terbuka dan isi lama tetap utuh.''')
(HERE/'WORK.md').write_text('''# Kelas 7 tahap 2 — selesai

1. 29 November 2026: Bahasa Inggris, Pendidikan Pancasila, IPS, delapan materi per mapel,24 materi/2.400 aktif;100 tiap materi dengan30mudah/30sedang/40sulit.
2. Komposisi1.440baru/960prasyarat terkurasi ber-ID bersama;semua960sulitbaru. Inggris380/420, Pancasila500/300, IPS560/240. Ada208bacaan/kasusbaru; bukan2.400konteksindependen. Label belum dikalibrasi peserta.
3. Riset resmi CP FaseD2025, Setneg/BPIP/ANRI, UUDMKpascaamendemen, modul praaksaraPuskur. Naskah UUDperaturan.go.id ditemukan masih asli; tidak dipakai untuk pasal hak pascaamendemen. Batas pembacaan RESEARCH-TAHAP-2.md.
4. Kurasi192rumusan kunci,enamperbaikan lanjutan,tujuhperbaikan tata bahasa,58setpengecoh sulit. Sumberraw diikat hash,24gambarbaru dan3sumber ditinjau;27gambarberbeda/35referensi cocokpiksel.
5. 84pemeriksaan hitungan/ketentuan terpilih beserta pengikatan jawaban. Semua24preflightnative lulus sebelumapply;semua2.400prompt/opsi/kunci/pembahasan/difficulty/mapel/kelas/status/media cocokbacakembali.
6. Snapshotprivat /root/backups/smp7-stage2-20261129/before.json dan after.json. Semua54.261soallama,opsi,versi,metadata,cakupanawalpersistetap. Tambah1.440IDbaru dan960cakupankelas7 padaIDprasyarat;stage1tetaputuh. Kumulatifkelas7enammapel/48materi/4.800aktif.
7. Hanya24barisprogresCSVdiubah. Katalog/progresMDditambahmarker smp7-stage2-20261129;riwayatstage1dipertahankan. Alatimporstage1tidakdiubah;stage2terbatasgrade7tiga mapel. Tidakadaagenbaru,commit,ataudeploy.
8. Paket terbit dibekukan. Jangan jalankan build.py,curate.py,curate_choices.py,refine_distractors.py atau penulis ulang sumber. Revisi harus memeriksa versi dan dampak IDbersama. publish.pyapplybolehresumehanyajikadigestcocok.
9. Katalog docs/kurikulum/kelas-07-smp/bank-soal/README.md. Berikutnya PJOK,Informatika,KodingdanKecerdasanArtifisial. Langkahterakhir verifikasi berkas dan lapor ringkas.
''')
print('Wrote 24 material guides, 3 subject indexes, research and bounded progress/catalog additions.')
