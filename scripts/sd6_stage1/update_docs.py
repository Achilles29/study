"""Readable numbered catalogs and the research actually used; no changes to earlier catalogs."""
from pathlib import Path
import json,csv,hashlib,os,re
from build import *
BASE=ROOT/'docs/kurikulum/kelas-06-sd/bank-soal';audit=json.loads((BASE/'AUDIT-TAHAP-1.json').read_text());assert audit['status']=='complete'
labels={'matematika':'Matematika','bahasa-indonesia':'Bahasa Indonesia','ipas':'IPAS'}
progress=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
selected=[r for r in progress if r['kelas']=='kelas-06-sd'and r['mapel']in SUBJECTS];assert len(selected)==24 and all(r['status']=='aktif'for r in selected)
notes=json.loads((HERE/'RESEARCH-NOTES.json').read_text())
notes['access_notes']=['Penampil web timeout untuk tiga panduan; unduhan langsung dan ekstraksi teks berhasil. Bagian yang disebut dibaca, bukan seluruh panduan.','Kemenkes lembar pubertas dan video kebersihan503. UNICEF AKSI BERGIZI berhasil diunduh langsung dan diekstrak; sesi3/18/19 dibaca.','NASA moon/phases404; tautan yang benar moon/moon-phases dibuka dan bagian fase dibaca.','Sumber kurikulum nasional menetapkan Fase C untuk kelas5–6; pembagian bab dan semester mengikuti rancangan Project Pintar.']
extra=[
('https://www.unicef.org/indonesia/media/2806/file/aksi-bergizi-siswa-2019.pdf','Sesi3 variasi pubertas,18 kebersihan,19 menstruasi serta dukungan fasilitas; bukan seluruh buku. Kalimat tabel tentang keluarnya sel telur dari rahim tidak dipakai.'),
('https://www.unicef.org/indonesia/id/dokumen/buku-cerita-rahasia-dua-dunia','Ringkasan halaman tentang informasi pubertas untuk kedua jenis kelamin dan pengurangan stigma; bukan isi lengkap buku cerita.'),
('https://www.nhs.uk/conditions/periods/','Overview menstruasi dan variasi waktu mulai; tidak mengadopsi rentang usia sebagai diagnosis dalam soal.'),
('https://www.niddk.nih.gov/health-information/digestive-diseases/digestive-system-how-it-works','Bagian small intestine: penyerapan banyak zat gizi, dibedakan dari fungsi jantung.'),
('https://www.eia.gov/energyexplained/electricity/magnets-and-electricity.php','Kutub magnet serta generator yang mengubah masukan mekanik menjadi listrik.'),
('https://www.eia.gov/kids/energy-sources/Electricity/','Listrik sebagai pembawa energi sekunder; sumber pembangkit dapat terbarukan atau tidak.'),
('https://science.nasa.gov/moon/moon-phases/','Cahaya pantulan, sekitar separuh tersinari, geometri fase dan keterlihatan pada siang; bukan tabel ramalan tahun berjalan.'),
('https://science.nasa.gov/moon/eclipses/','Geometri gerhana, orbit miring dan alasan tidak setiap purnama/Bulan baru mengalami gerhana.'),
('https://science.nasa.gov/solar-system/comets/facts/','Arah ekor dipengaruhi cahaya dan angin Matahari; bukan selalu jejak di belakang gerak.'),
('https://science.nasa.gov/jupiter/jupiter-facts/','Pengantar Jupiter terbesar serta bagian cincin; jumlah satelit terkini tidak dipakai.'),
('https://anri.go.id/page/pameran-arsip-virtual-hut-75','Bagian menyongsong/meraih/mempertahankan kemerdekaan: perumusan di rumah Maeda berbeda dari pembacaan di Pegangsaan Timur. Isi tentang pejabat saat halaman2020 ditulis tidak dipakai sebagai keadaan2026.'),
('https://www.setneg.go.id/baca/index/membuka_catatan_sejarah_detik_detik_proklamasi_17_agustus_1945','Bagian Rengasdengklok16Agustus, perumusan/pengetikan/penandatanganan, pembacaan di Pegangsaan Timur56 dan bendera jahitan Fatmawati. Dialog dan detail jam tidak disalin.'),
('https://www.kemendikdasmen.go.id/pengumuman/16428-pedoman-peringatan-hari-pahlawan-tahun-2026','Paragraf kaitan peringatan10November dengan Pertempuran Surabaya1945; bukan seluruh lampiran pedoman.')]
seen={s['url']for s in notes['sources_read']}
notes['sources_read']+=[{'url':u,'used':t}for u,t in extra if u not in seen]
health=Path('/tmp/sd6-research-health.pdf')
if health.exists():notes['health_download_sha256']=hashlib.sha256(health.read_bytes()).hexdigest()
(HERE/'RESEARCH-NOTES.json').write_text(json.dumps(notes,ensure_ascii=False,indent=2)+'\n')
research='''# Riset dan batas cakupan — kelas 6 tahap 1

1. Diperiksa pada 23 November 2026 untuk Matematika, Bahasa Indonesia dan IPAS. Paket mengikuti delapan materi per mapel pada rancangan tahunan Project Pintar, materi1–4 semester1 dan5–8 semester2. CP nasional memberi capaian per fase; tidak menetapkan satu urutan bab atau semester baku untuk semua sekolah.
2. Ketiga panduan resmi2025 diperoleh lewat unduhan langsung setelah penampil web timeout. Bagian CP Fase C dibaca; IPAS juga bagian pembelajaran tata surya dan sejarah. Seluruh dokumen tidak diklaim telah dibaca. Hash unduhan dan catatan akses ada pada [catatan riset](RESEARCH-NOTES.json).
3. Paket berisi2.400 butir:1.280 baru dan1.120 prasyarat terkurasi dengan ID bersama. Dasar bersama diambil dari kelas4/5 bila kompetensinya relevan; naskah, kunci, opsi, pembahasan, gambar dan versi sumber dipertahankan. Paket lama tidak disalin menjadi soal baru. [Asal setiap butir](README.md) dapat ditelusuri dari folder materi.
4. Seluruh960 sulit baru disusun dalam192kasus, masing-masing lima pertanyaan dengan aspek berbeda. Label sulit adalah tingkat editorial untuk pendalaman; belum ada kalibrasi peserta atau klaim kisi-kisi seleksi olimpiade tertentu. Beberapa pengembangan mengikuti rancangan aplikasi dan perlu pendampingan guru berdasarkan kesiapan murid.

## Matematika

1. [Panduan Matematika2025](https://repositori.kemendikdasmen.go.id/33608/1/5.%20Final%20Panduan%20Mata%20Pelajaran%20Matematika_12_09_2025_Revisi%203.pdf), bagian Fase C: bilangan, KPK/FPB, pecahan, proporsi, pola, pengukuran, bangun, petak, data dan perbandingan kemungkinan. Pembagian tahunan mengikuti [kurikulum aplikasi](../matematika.md).
2. Kasus baru mengembangkan syarat bilangan, jadwal dengan awal berbeda, pilihan paket utuh, perubahan pecahan bertahap, skala, luas tumpang tindih, volume, tampak ruang, data berbobot dan peluang. Rata-rata, volume formal, pergeseran/refleksi yang aturannya diberikan serta peluang berurutan diperlakukan sebagai pendalaman rancangan aplikasi; bukan klaim semuanya wajib tercantum sebagai bab nasional kelas6.
3. Pemeriksaan terpisah memakai pecahan eksak, enumerasi bilangan/paket, penelusuran pola, gabungan petak dan tepi, bidang kubus3D, pelipatan jaring, pencarian rute serta semua hasil dadu/bola. Sebanyak285 kunci numerik sulit,25hasil teks model dan93 kunci numerik dasar cocok. Sepuluh soal konsep sulit dibaca kembali; pemeriksaan model tidak menggantikan penilaian bahasa dan relevansi.

## Bahasa Indonesia

1. [Panduan Bahasa Indonesia2025](https://repositori.kemendikdasmen.go.id/33598/1/4.%20Panduan%20Mata%20Pelajaran%20Bahasa%20Indonesia_16_09_2025_Revisi%203.pdf), bagian Fase C: analisis informasi dan fiksi, tanggapan, presentasi santun, penulisan dan makna. Urutan materi mengikuti [kurikulum aplikasi](../bahasa-indonesia.md).
2. Bacaan, cerita, laporan dan dialog baru merupakan karya asli untuk latihan. Angka rekaan diberi konteks; kutipan dalam cerita bukan kutipan sumber sejarah atau berita nyata. Pembacaan memeriksa pelaku, waktu, cakupan, syarat, status usulan/keputusan, fakta/penilaian dan dukungan bukti.
3. Ringkasan tidak boleh mengubah sebagian menjadi semua, dibantu menjadi mandiri, usulan menjadi keputusan, atau dugaan menjadi sebab pasti. Cerita mempertahankan sudut pandang, konflik, petunjuk dan perkembangan tokoh. Penilaian tulisan perlu menguji aspek kebahasaan/isi, bukan sekadar menghitung angka latar.
4. Soal pilihan ganda membantu analisis; keterampilan menyimak, berbicara, menyajikan dan menulis tetap memerlukan tugas praktik. Tidak ada audio yang diklaim tersedia pada paket ini.

## IPAS

1. [Panduan IPAS2025](https://kurikulum.kemendikdasmen.go.id/file/panduan/dokumen/7.%20Final%20Panduan%20Mata%20Pelajaran%20IPAS_03_10_2025_Revisi%204.pdf), bagian Fase C, contoh tata surya dan sejarah. [Kurikulum aplikasi](../ipas.md) menempatkan penyelidikan, sistem organ/pubertas, ekosistem, energi, bumi-antariksa, kemerdekaan, hubungan global serta ekonomi-lingkungan.
2. [UNICEF AKSI BERGIZI](https://www.unicef.org/indonesia/media/2806/file/aksi-bergizi-siswa-2019.pdf), sesi3/18/19, dipakai untuk variasi pubertas, kebersihan serta fasilitas dan dukungan menstruasi. [Ringkasan Rahasia Dua Dunia](https://www.unicef.org/indonesia/id/dokumen/buku-cerita-rahasia-dua-dunia) membantu pendekatan tanpa stigma untuk semua murid. [NHS periods](https://www.nhs.uk/conditions/periods/) menjadi pembanding konsep. Tidak memakai obat, dosis atau batas usia untuk diagnosis dari soal. Satu kalimat tabel UNICEF tentang sel telur tidak dipakai; soal membedakan luruhnya lapisan rahim dari urine. Lembar Kemenkes yang dicoba memberi503 sehingga tidak diklaim telah dibaca.
3. [NIDDK tentang pencernaan](https://www.niddk.nih.gov/health-information/digestive-diseases/digestive-system-how-it-works), bagian usus halus, digunakan untuk membedakan penyerapan zat gizi dari pemompaan darah. Bagan tubuh adalah hubungan fungsi sederhana, bukan gambar anatomi lengkap atau alat diagnosis. Perubahan denyut rekaan hanya latihan membaca pengamatan.
4. [EIA magnet dan listrik](https://www.eia.gov/energyexplained/electricity/magnets-and-electricity.php) mendukung konsep kutub dan generator. [Energy Kids](https://www.eia.gov/kids/energy-sources/Electricity/) membedakan listrik sebagai pembawa energi dari sumber pembangkitnya. Rangkaian memakai baterai kecil yang sesuai dan pendamping; neraca energi rekaan bukan spesifikasi panel nyata.
5. [NASA Earth facts](https://science.nasa.gov/earth/facts/) dan [What Is Earth](https://www.nasa.gov/learning-resources/for-kids-and-students/what-is-earth/) dipakai pada bagian kemiringan sumbu/musim. Penjelasan musim melibatkan kemiringan sumbu dan revolusi, bukan jarak saja. Model bola/lampu diberi batas skala dan fungsi.
6. [NASA Moon Phases](https://science.nasa.gov/moon/moon-phases/) dan [Eclipses](https://science.nasa.gov/moon/eclipses/) membedakan fase biasa dari bayangan gerhana serta menjelaskan orbit miring. [Comet facts](https://science.nasa.gov/solar-system/comets/facts/) mendukung arah ekor yang dipengaruhi Matahari. [Jupiter facts](https://science.nasa.gov/jupiter/jupiter-facts/) dipakai untuk ukuran terbesar dan cincin; tidak memakai jumlah satelit yang dapat berubah.
7. [ANRI pameran75tahun](https://anri.go.id/page/pameran-arsip-virtual-hut-75), bagian persiapan dan mempertahankan kemerdekaan, membedakan perumusan dari pembacaan. [ANRI jejak konstitusi](https://www.anri.go.id/publikasi/berita/menelusuri-jejak-konstitusi-indonesia-melalui-pameran-arsip) mendukung keputusan18Agustus1945. Isi halaman lama tentang pejabat saat itu tidak digunakan sebagai keadaan kini.
8. [Sekretariat Negara: detik-detik Proklamasi](https://www.setneg.go.id/baca/index/membuka_catatan_sejarah_detik_detik_proklamasi_17_agustus_1945), bagian Rengasdengklok, perumusan, pengetikan/penandatanganan dan pelaksanaan, mendukung pemetaan16–18Agustus serta peran Sayuti Melik dan Fatmawati. Dialog panjang tidak disalin. [Kemendikdasmen Hari Pahlawan2026](https://www.kemendikdasmen.go.id/pengumuman/16428-pedoman-peringatan-hari-pahlawan-tahun-2026), paragraf utama, mendukung kaitan10November dan Surabaya1945; seluruh lampiran tidak diklaim dibaca.
9. Contoh arsip lokal1946/1947, rantai negaraP/Q/R, festival, perdagangan, harga, neraca anggaran dan program lingkungan merupakan ilustrasi rekaan. Ketentuan penggunaan karya atau proyek adalah aturan kasus yang dijelaskan, bukan nasihat hukum atau kebijakan perdagangan nyata. Tanggal salinan sumber tidak disamakan dengan tanggal kejadian.
10. Penyelidikan memperhatikan pembanding, unit pengamatan, ulangan, kondisi awal, faktor yang berubah bersama dan batas inferensi. Kejernihan bukan bukti air layak minum; jumlah kunjungan bukan otomatis jumlah individu; sumber terbarukan tidak otomatis tanpa dampak. Praktik lingkungan memerlukan pendamping dan pihak yang sesuai.

## Pemeriksaan dan perbaikan

1. Naskah baru dibaca saat penulisan dan kembali pada kurasi. Perbaikan meliputi84 pembahasan matematika,108 set pengecoh numerik,58 set pengecoh kontekstual, batas rute yang ditutup, kesetaraan rasio dan sambungan kata/satuan. Perhitungan dipisahkan dari fungsi penulisan. Bukan klaim seluruh1.120dasar dibaca ulang manual pada tahap ini.
2. Semua2.400 ekspor diikat ke asal, kunci sesudah pengacakan, jenjang, mapel, pembahasan dan media. Ada128 pemeriksaan makna kasus Bahasa/IPAS serta18 pemeriksaan angka/cabang IPAS; rincian tercatat pada [verifikasi isi](VERIFIKASI-ISI-TAHAP-1.json).
3. Seluruh33gambar berbeda dibuka bersama konteksnya:24baru dan9dasar, dipakai pada34butir. Gambar draf pengumuman sumber memang memuat kesalahan untuk disunting; gambar bukan salah ekspor. Titik kontak sakelar utama diperjelas, lalu hasil akhirnya dibuka lagi.
4. Native preflight seluruh24paket lolos sebelum apply. Setelah impor, seluruh2.400 prompt, urutan opsi, kunci, pembahasan, status, kelas/mapel, kesulitan dan media cocok. Gambar sumber dan tersimpan cocok pikselnya; isi kelas3/4/5 dijaga. [Audit bank](AUDIT-TAHAP-1.json), [verifikasi berkas](VERIFIKASI-TAHAP-1.json).
5. Hasil pemeriksaan memperkecil risiko kesalahan; bukan jaminan mutlak bebas kesalahan atau bukti seluruh antarmuka aplikasi telah diuji. Paket terbit dibekukan; koreksi berikutnya harus menyimpan jejak revisi dan mempertimbangkan semua kelas yang memakai ID bersama. [Pedoman mutu](../../PEDOMAN-MUTU-BANK-SOAL.md).
'''
# Separate glued dates/counts in prose only; preserve paths, URLs, and identifiers.
research=re.sub(r'(?<=[A-Za-z])(?=\d)|(?<=\d)(?=[A-Za-z])',' ',research)
# The preceding rule must never alter URLs. Reconstruct link destinations directly from the original string is unnecessary:
# all destinations with embedded digits above are restored from their whitespace-free URL form.
research=re.sub(r'\]\((https?://[^)]+)\)',lambda m:']('+m[1].replace(' ','')+')',research)
(BASE/'RESEARCH.md').write_text(research)
(BASE/'RESEARCH-NOTES.json').write_text(json.dumps(notes,ensure_ascii=False,indent=2)+'\n')
for s in SUBJECTS:
 sub=BASE/s;subset=sorted([r for r in selected if r['mapel']==s],key=lambda r:int(r['nomor_materi']));nnew=sum(m['new']for m in audit['materials']if m['subject']==s)
 lines=[f'# {labels[s]} — bank soal kelas 6 SD','',f'1. **Delapan materi / 800 soal sudah diimpor dan aktif.** Setiap materi:30 mudah,30 sedang,40 sulit; empat opsi, satu kunci dan pembahasan.',f'2. **{nnew} soal baru dan {800-nnew} dasar terkurasi dengan ID bersama.** Semua320 sulit baru terdiri atas64kasus. Isi sumber bersama tetap.',f'3. [Rancangan tahunan](../../{s}.md), [riset dan batas cakupan](../RESEARCH.md), [audit bank](../AUDIT-TAHAP-1.json), [verifikasi isi](../VERIFIKASI-ISI-TAHAP-1.json), [verifikasi berkas](../VERIFIKASI-TAHAP-1.json).', '4. CSV, naskah baca, gambar, asal butir, kurasi dan bukti impor tersedia per materi. Label sulit belum dikalibrasi pada peserta atau lomba tertentu; praktik tetap diperlukan.','', '## Materi','']
 for row in subset:
  n=int(row['nomor_materi']);folder=ROOT/row['folder'];receipt=json.loads((folder/'import-receipt.json').read_text());assert receipt['status']=='published'
  lines.append(f"{n}. **{row['materi']}**, semester {row['semester']}: [100 soal aktif]({folder.name}/README.md), {receipt['new']} baru / {receipt['reused']} dasar bersama.")
  (folder/'README.md').write_text(f'''# {row['materi']} — {labels[s]} kelas 6 SD

1. Materi {n}, semester {row['semester']}; [rancangan tahunan](../../../{s}.md).
2. **100 soal aktif:**30 mudah,30 sedang,40 sulit. Setiap butir mempunyai empat pilihan, satu kunci dan pembahasan.
3. **Asal:**{receipt['new']} baru dan {receipt['reused']} dasar terkurasi memakai ID bersama. Semua40 sulit baru, lima pertanyaan pada masing-masing delapan kasus. Isi dan versi sumber lama tetap.
4. [Naskah soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [CSV impor](impor.csv), [checksum](impor.csv.sha256). Gambar tertaut pada naskah dan disertakan dalam folder gambar.
5. [Data penulisan](AUTHORING.json), [asal setiap butir](ASAL-BUTIR.json), [kurasi](KURASI.json), [review](review.json), [bukti impor aktif](import-receipt.json).
6. [Riset serta batas cakupan](../../RESEARCH.md), [verifikasi isi](../../VERIFIKASI-ISI-TAHAP-1.json), [audit bank](../../AUDIT-TAHAP-1.json), [verifikasi berkas](../../VERIFIKASI-TAHAP-1.json). Semua100butir cocok setelah dibaca kembali dari bank.
7. Paket terbit dibekukan. Label kesulitan editorial belum dikalibrasi pada peserta/seleksi tertentu; pilihan ganda melengkapi praktik. Koreksi berikutnya perlu revisi tercatat yang mempertahankan ID dan memperhatikan kelas lain pada butir bersama.
''')
 (sub/'README.md').write_text('\n'.join(lines)+'\n')
root=['# Bank soal kelas 6 SD','', '1. **Tahap 1 selesai:3 mapel,24 materi,2.400 soal aktif.** Setiap mapel800soal; tiap materi100soal dengan30mudah,30sedang,40sulit. Materi lain kelas6 masih menunggu pengerjaan.', '2. **Komposisi:**1.280baru dan1.120dasar terkurasi memakai ID bersama. Semua960 sulit baru dalam192kasus; tidak dihitung sebagai2.400soal baru.', '3. [Ringkasan tahap1](TAHAP-1.md), [riset](RESEARCH.md), [audit impor](AUDIT-TAHAP-1.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-1.json), [verifikasi berkas](VERIFIKASI-TAHAP-1.json), [preflight](PREFLIGHT-TAHAP-1.json).', '4. Naskah baca dan CSV berikut kunci serta pembahasan tersedia per materi;33gambar berbeda disertakan pada34butir. Semua2.400butir cocok dengan bank setelah impor.', '5. Label sulit editorial belum merupakan kalibrasi peserta atau standar seleksi tertentu. Rancangan tahunan aplikasi mengikuti Fase C; tidak menggantikan seluruh praktik. [Pedoman mutu](../../PEDOMAN-MUTU-BANK-SOAL.md).', '', '## Mata pelajaran','']
for i,s in enumerate(SUBJECTS,1):
 new=sum(m['new']for m in audit['materials']if m['subject']==s);root.append(f'{i}. [{labels[s]}]({s}/README.md):8materi,800soal aktif;{new}baru/{800-new}dasar bersama.')
root+=['','## Urutan berikutnya','', '1. Bahasa Inggris kelas6, Pendidikan Pancasila kelas6 dan PJOK kelas6, masing-masing mengikuti delapan materi tahunan dan kurasi sesuai karakter mapel.', '2. Sesudahnya seni serta mata pelajaran lain yang masih kosong, kemudian pengayaan. Pendidikan agama/kepercayaan, muatan lokal dan teater tetap dilewati sesuai arahan sebelumnya.', '3. Gunakan [progres bank](../../bank-soal-progres.md) untuk memastikan materi yang belum tersedia sebelum memulai tahap berikutnya.']
(BASE/'README.md').write_text('\n'.join(root)+'\n')
stage='''# Kelas 6 tahap 1 — tiga mapel

1. Selesai23November2026:Matematika, Bahasa Indonesia dan IPAS;8materi per mapel,24materi/2.400soal aktif.
2. Tiap materi100butir:30mudah,30sedang,40sulit; total720mudah,720sedang,960sulit. Semua960sulit baru dalam192kasus.
3. Matematika460baru/340dasar bersama; Bahasa Indonesia380baru/420dasar bersama; IPAS440baru/360dasar bersama. Total1.280baru/1.120dasar. Dasar dipilih menurut relevansi prasyarat, bukan menggandakan identitas.
4. Kurasi memeriksa kompetensi, bahasa, satu-satunya kunci dan pembahasan.108set opsi matematika serta58set opsi Bahasa/IPAS diperbaiki;84pembahasan matematika diperjelas. Batas rute, rasio paling sederhana dan sambungan kata juga diperbaiki.
5. Model terpisah64kasus matematika cocok:285kunci numerik sulit,25hasil teks dan93kunci numerik dasar. Ada128pemeriksaan makna kasus Bahasa/IPAS serta18model angka/cabang IPAS. Catatan konsep dan keterbatasan ada pada [verifikasi isi](VERIFIKASI-ISI-TAHAP-1.json).
6. Seluruh33gambar berbeda dibuka:24baru dan9dasar, dengan34referensi butir. Semua gambar sumber/tersimpan cocok pikselnya. Gambar draf ejaan pada sumber Bahasa Indonesia sengaja memuat salah tulis untuk disunting.
7. Preflight seluruh24paket lolos sebelum impor. Seluruh2.400isi beserta urutan pilihan, kunci, pembahasan, status, kelas/mapel, kesulitan dan media cocok pada baca balik. Isi11.200cakupan kelas3,11.200kelas4 dan12.322kelas5 tetap utuh. [Audit bank](AUDIT-TAHAP-1.json).
8. Dukungan importer ditambah hanya untuk jalur inti kelas6; daftar lama dan pemeriksaan checksum tetap. Paket terbit dibekukan. Tidak ada perubahan UI yang diperlukan untuk pekerjaan konten ini.
9. [Katalog materi](README.md), [riset](RESEARCH.md), [catatan unduhan](RESEARCH-NOTES.json), [preflight](PREFLIGHT-TAHAP-1.json), [verifikasi berkas](VERIFIKASI-TAHAP-1.json).
10. Berikutnya Bahasa Inggris, Pendidikan Pancasila dan PJOK kelas6. Kelas6belumseluruhmapel. Label sulit belum dikalibrasi pada peserta atau seleksi tertentu; praktik dan penilaian guru tetap diperlukan.
'''
(BASE/'TAHAP-1.md').write_text(stage.replace('Kelas6belumseluruhmapel.','Kelas 6 belum seluruh mapel.'))
# Put spacing into documentation prose, never links or JSON/CSV. This is restricted to text we just authored.
paths=[BASE/'README.md',BASE/'TAHAP-1.md']+[BASE/s/'README.md'for s in SUBJECTS]+[ROOT/r['folder']/'README.md'for r in selected]
for p in paths:
 text=p.read_text();chunks=re.split(r'(\]\([^)]+\))',text)
 for i in range(0,len(chunks),2):chunks[i]=re.sub(r'(?<=[A-Za-z])(?=\d)|(?<=\d)(?=[A-Za-z])',' ',chunks[i])
 p.write_text(''.join(chunks))
marker='sd6-stage1-three-20261123';progres=ROOT/'docs/kurikulum/bank-soal-progres.md';before=progres.read_bytes();text=before.decode()
block=f'''<!-- {marker} -->

## Kelas 6 tahap 1 — Matematika, Bahasa Indonesia, IPAS

1. Selesai 23 November 2026: **24 materi / 2.400 soal diimpor dan aktif**, masing-masing mapel delapan materi / 800 soal. Setiap materi 30 mudah, 30 sedang, 40 sulit.
2. **1.280 baru dan 1.120 dasar terkurasi memakai ID bersama**; seluruh 960 sulit baru dalam 192 kasus. Isi dan versi sumber tetap.
3. Seluruh 2.400 isi cocok pada baca balik bank; 33 gambar berbeda diperiksa dan disertakan pada 34 butir. Isi kelas 3/4/5 yang telah ada tetap utuh.
4. [Katalog kelas 6](kelas-06-sd/bank-soal/README.md), [ringkasan](kelas-06-sd/bank-soal/TAHAP-1.md), [riset](kelas-06-sd/bank-soal/RESEARCH.md), [audit](kelas-06-sd/bank-soal/AUDIT-TAHAP-1.json), [verifikasi isi](kelas-06-sd/bank-soal/VERIFIKASI-ISI-TAHAP-1.json), [verifikasi berkas](kelas-06-sd/bank-soal/VERIFIKASI-TAHAP-1.json).
5. Berikutnya Bahasa Inggris, Pendidikan Pancasila dan PJOK kelas 6. Kelas 6 belum seluruh mapel; agama/kepercayaan, muatan lokal dan teater tetap dilewati.

<!-- /{marker} -->'''
if f'<!-- {marker} -->'in text:text=re.sub(r'<!-- '+marker+r' -->.*?<!-- /'+marker+r' -->',block,text,flags=re.S)
else:text=text.rstrip()+'\n\n'+block+'\n'
assert progres.read_bytes()==before,'Concurrent progress document update; reread.'
tmp=progres.with_suffix('.md.sd6-stage1.tmp');tmp.write_text(text);os.replace(tmp,progres)
print(json.dumps({'catalogs_written':28,'research_sources':len(notes['sources_read'])+3,'progress_section':marker}))
