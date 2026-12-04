# Peta kurikulum tahunan Project Pintar

Dokumen ini memetakan **kelas 1 SD sampai kelas 3 SMA (kelas 12)**. Setiap folder berisi satu berkas Markdown untuk satu mata pelajaran atau pilihan. Setiap berkas membagi rancangan topik menjadi semester 1 dan 2 dengan daftar bernomor, tanpa tabel.

Nama folder memakai nomor kelas nasional: `kelas-07-smp` berarti kelas 1 SMP, dan `kelas-10-sma` berarti kelas 1 SMA.

## Dasar dan batas penggunaan

1. Acuan struktur mata pelajaran ialah Permendikdasmen Nomor 13 Tahun 2025, sedangkan ruang lingkup kompetensi ialah CP Keputusan BSKAP Nomor 046/H/KR/2025 Lampiran II.
2. CP nasional ditetapkan per **fase**, bukan daftar bab per kelas. Pembagian kelas dan semester di sini adalah rancangan editorial Project Pintar untuk satu tahun ajaran, bukan kutipan urutan wajib dari pemerintah.
3. Fase A = kelas 1–2 SD; B = 3–4 SD; C = 5–6 SD; D = 7–9 SMP; E = 10 SMA; F = 11–12 SMA.
4. Pendidikan agama diikuti sesuai agama peserta didik. Enam berkas agama adalah alternatif, bukan enam mapel yang harus diambil setiap siswa. Naskah ajar dan soal agama perlu telaah pendidik dari tradisi terkait.
5. Seni adalah pilihan cabang. SMP dan kelas 10 SMA memilih satu cabang Seni atau Prakarya yang disediakan sekolah. Kelas 11–12 SMA memilih satu cabang Seni; Prakarya dan Kewirausahaan merupakan pilihan tersendiri.
6. Koding dan Kecerdasan Artifisial adalah pilihan mulai kelas 5 SD. Informatika kelas 11–12 SMA adalah pilihan. Bahasa Inggris kelas 1–2 SD di sini adalah pengayaan; struktur nasional mencantumkan Bahasa Inggris sebagai wajib mulai kelas 3 SD.
7. Kelas 10 SMA memuat IPA (Fisika, Kimia, Biologi) dan IPS (Sosiologi, Ekonomi, Sejarah, Geografi). Sekolah dapat mengatur muatan secara terpadu, blok, atau paralel; dokumen Sejarah kelas 10 adalah peta komponen IPS untuk kursus Project Pintar.
8. Kelas 11–12 SMA tidak mengharuskan seorang siswa mengambil seluruh pilihan. Sekolah membuka paling sedikit tujuh pilihan; siswa memilih empat sampai lima sesuai aturan dan ketersediaan.
9. Muatan lokal tidak mempunyai satu daftar topik nasional. Berkasnya adalah kerangka yang harus diisi sesuai keputusan daerah/sekolah. Layanan pendidikan kepercayaan mengikuti ketentuan tersendiri; berkasnya bukan naskah ajar doktrinal. Sekolah juga dapat membuka pilihan SMA lain sesuai sumber daya yang tersedia.
10. Struktur memakai asumsi 36 minggu per tahun pada kelas 1–5 SD, 7–8 SMP, 10–11 SMA; 32 minggu pada kelas 6 SD, 9 SMP, dan 12 SMA.
11. Berkas ini adalah **peta isi**, belum menjadi modul ajar lengkap, soal, atau pembahasan. Pemeriksaan sumber dan kelayakan pedagogis tetap diperlukan sebelum publikasi materi.
12. Peta ini dihasilkan dari `scripts/generate_curriculum_docs.py`; perubahan urutan dan topik sebaiknya dilakukan di sumber tersebut lalu digenerasi ulang agar seluruh kelas tetap konsisten.

## Jalur pengayaan

Peta tambahan disimpan terpisah agar tidak tertukar dengan mata pelajaran inti: [pengayaan SD](pengayaan-sd/README.md), [pengayaan SMP](pengayaan-smp/README.md), dan [pengayaan SMA](pengayaan-sma/README.md). Daftar materi bank soal untuk kelas 2–12, termasuk pengayaan, tercatat di [progres bank soal](bank-soal-progres.md).

## Kelas dan berkas

### Kelas 1 SD

17 berkas:

1. [Bahasa Indonesia](kelas-01-sd/bahasa-indonesia.md) — Wajib.
2. [Bahasa Inggris](kelas-01-sd/bahasa-inggris.md) — Pengayaan/opsional menurut kesiapan sekolah.
3. [Matematika](kelas-01-sd/matematika.md) — Wajib.
4. [Muatan Lokal](kelas-01-sd/muatan-lokal.md) — Jika diselenggarakan.
5. [PJOK](kelas-01-sd/pjok.md) — Wajib.
6. [Pendidikan Agama Buddha dan Budi Pekerti](kelas-01-sd/pendidikan-agama-buddha-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
7. [Pendidikan Agama Hindu dan Budi Pekerti](kelas-01-sd/pendidikan-agama-hindu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
8. [Pendidikan Agama Islam dan Budi Pekerti](kelas-01-sd/pendidikan-agama-islam-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
9. [Pendidikan Agama Katolik dan Budi Pekerti](kelas-01-sd/pendidikan-agama-katolik-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
10. [Pendidikan Agama Khonghucu dan Budi Pekerti](kelas-01-sd/pendidikan-agama-khonghucu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
11. [Pendidikan Agama Kristen dan Budi Pekerti](kelas-01-sd/pendidikan-agama-kristen-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
12. [Pendidikan Kepercayaan terhadap Tuhan Yang Maha Esa](kelas-01-sd/pendidikan-kepercayaan-terhadap-tuhan-yang-maha-esa.md) — Layanan sesuai ketentuan tersendiri.
13. [Pendidikan Pancasila](kelas-01-sd/pendidikan-pancasila.md) — Wajib.
14. [Seni Musik](kelas-01-sd/seni-musik.md) — Pilihan dalam kelompok Seni dan Budaya.
15. [Seni Rupa](kelas-01-sd/seni-rupa.md) — Pilihan dalam kelompok Seni dan Budaya.
16. [Seni Tari](kelas-01-sd/seni-tari.md) — Pilihan dalam kelompok Seni dan Budaya.
17. [Seni Teater](kelas-01-sd/seni-teater.md) — Pilihan dalam kelompok Seni dan Budaya.

### Kelas 2 SD

17 berkas:

1. [Bahasa Indonesia](kelas-02-sd/bahasa-indonesia.md) — Wajib.
2. [Bahasa Inggris](kelas-02-sd/bahasa-inggris.md) — Pengayaan/opsional menurut kesiapan sekolah.
3. [Matematika](kelas-02-sd/matematika.md) — Wajib.
4. [Muatan Lokal](kelas-02-sd/muatan-lokal.md) — Jika diselenggarakan.
5. [PJOK](kelas-02-sd/pjok.md) — Wajib.
6. [Pendidikan Agama Buddha dan Budi Pekerti](kelas-02-sd/pendidikan-agama-buddha-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
7. [Pendidikan Agama Hindu dan Budi Pekerti](kelas-02-sd/pendidikan-agama-hindu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
8. [Pendidikan Agama Islam dan Budi Pekerti](kelas-02-sd/pendidikan-agama-islam-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
9. [Pendidikan Agama Katolik dan Budi Pekerti](kelas-02-sd/pendidikan-agama-katolik-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
10. [Pendidikan Agama Khonghucu dan Budi Pekerti](kelas-02-sd/pendidikan-agama-khonghucu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
11. [Pendidikan Agama Kristen dan Budi Pekerti](kelas-02-sd/pendidikan-agama-kristen-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
12. [Pendidikan Kepercayaan terhadap Tuhan Yang Maha Esa](kelas-02-sd/pendidikan-kepercayaan-terhadap-tuhan-yang-maha-esa.md) — Layanan sesuai ketentuan tersendiri.
13. [Pendidikan Pancasila](kelas-02-sd/pendidikan-pancasila.md) — Wajib.
14. [Seni Musik](kelas-02-sd/seni-musik.md) — Pilihan dalam kelompok Seni dan Budaya.
15. [Seni Rupa](kelas-02-sd/seni-rupa.md) — Pilihan dalam kelompok Seni dan Budaya.
16. [Seni Tari](kelas-02-sd/seni-tari.md) — Pilihan dalam kelompok Seni dan Budaya.
17. [Seni Teater](kelas-02-sd/seni-teater.md) — Pilihan dalam kelompok Seni dan Budaya.

### Kelas 3 SD

18 berkas:

1. [Bahasa Indonesia](kelas-03-sd/bahasa-indonesia.md) — Wajib.
2. [Bahasa Inggris](kelas-03-sd/bahasa-inggris.md) — Wajib.
3. [IPAS](kelas-03-sd/ipas.md) — Wajib.
4. [Matematika](kelas-03-sd/matematika.md) — Wajib.
5. [Muatan Lokal](kelas-03-sd/muatan-lokal.md) — Jika diselenggarakan.
6. [PJOK](kelas-03-sd/pjok.md) — Wajib.
7. [Pendidikan Agama Buddha dan Budi Pekerti](kelas-03-sd/pendidikan-agama-buddha-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
8. [Pendidikan Agama Hindu dan Budi Pekerti](kelas-03-sd/pendidikan-agama-hindu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
9. [Pendidikan Agama Islam dan Budi Pekerti](kelas-03-sd/pendidikan-agama-islam-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
10. [Pendidikan Agama Katolik dan Budi Pekerti](kelas-03-sd/pendidikan-agama-katolik-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
11. [Pendidikan Agama Khonghucu dan Budi Pekerti](kelas-03-sd/pendidikan-agama-khonghucu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
12. [Pendidikan Agama Kristen dan Budi Pekerti](kelas-03-sd/pendidikan-agama-kristen-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
13. [Pendidikan Kepercayaan terhadap Tuhan Yang Maha Esa](kelas-03-sd/pendidikan-kepercayaan-terhadap-tuhan-yang-maha-esa.md) — Layanan sesuai ketentuan tersendiri.
14. [Pendidikan Pancasila](kelas-03-sd/pendidikan-pancasila.md) — Wajib.
15. [Seni Musik](kelas-03-sd/seni-musik.md) — Pilihan dalam kelompok Seni dan Budaya.
16. [Seni Rupa](kelas-03-sd/seni-rupa.md) — Pilihan dalam kelompok Seni dan Budaya.
17. [Seni Tari](kelas-03-sd/seni-tari.md) — Pilihan dalam kelompok Seni dan Budaya.
18. [Seni Teater](kelas-03-sd/seni-teater.md) — Pilihan dalam kelompok Seni dan Budaya.

### Kelas 4 SD

18 berkas:

1. [Bahasa Indonesia](kelas-04-sd/bahasa-indonesia.md) — Wajib.
2. [Bahasa Inggris](kelas-04-sd/bahasa-inggris.md) — Wajib.
3. [IPAS](kelas-04-sd/ipas.md) — Wajib.
4. [Matematika](kelas-04-sd/matematika.md) — Wajib.
5. [Muatan Lokal](kelas-04-sd/muatan-lokal.md) — Jika diselenggarakan.
6. [PJOK](kelas-04-sd/pjok.md) — Wajib.
7. [Pendidikan Agama Buddha dan Budi Pekerti](kelas-04-sd/pendidikan-agama-buddha-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
8. [Pendidikan Agama Hindu dan Budi Pekerti](kelas-04-sd/pendidikan-agama-hindu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
9. [Pendidikan Agama Islam dan Budi Pekerti](kelas-04-sd/pendidikan-agama-islam-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
10. [Pendidikan Agama Katolik dan Budi Pekerti](kelas-04-sd/pendidikan-agama-katolik-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
11. [Pendidikan Agama Khonghucu dan Budi Pekerti](kelas-04-sd/pendidikan-agama-khonghucu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
12. [Pendidikan Agama Kristen dan Budi Pekerti](kelas-04-sd/pendidikan-agama-kristen-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
13. [Pendidikan Kepercayaan terhadap Tuhan Yang Maha Esa](kelas-04-sd/pendidikan-kepercayaan-terhadap-tuhan-yang-maha-esa.md) — Layanan sesuai ketentuan tersendiri.
14. [Pendidikan Pancasila](kelas-04-sd/pendidikan-pancasila.md) — Wajib.
15. [Seni Musik](kelas-04-sd/seni-musik.md) — Pilihan dalam kelompok Seni dan Budaya.
16. [Seni Rupa](kelas-04-sd/seni-rupa.md) — Pilihan dalam kelompok Seni dan Budaya.
17. [Seni Tari](kelas-04-sd/seni-tari.md) — Pilihan dalam kelompok Seni dan Budaya.
18. [Seni Teater](kelas-04-sd/seni-teater.md) — Pilihan dalam kelompok Seni dan Budaya.

### Kelas 5 SD

19 berkas:

1. [Bahasa Indonesia](kelas-05-sd/bahasa-indonesia.md) — Wajib.
2. [Bahasa Inggris](kelas-05-sd/bahasa-inggris.md) — Wajib.
3. [IPAS](kelas-05-sd/ipas.md) — Wajib.
4. [Koding dan Kecerdasan Artifisial](kelas-05-sd/koding-dan-kecerdasan-artifisial.md) — Pilihan.
5. [Matematika](kelas-05-sd/matematika.md) — Wajib.
6. [Muatan Lokal](kelas-05-sd/muatan-lokal.md) — Jika diselenggarakan.
7. [PJOK](kelas-05-sd/pjok.md) — Wajib.
8. [Pendidikan Agama Buddha dan Budi Pekerti](kelas-05-sd/pendidikan-agama-buddha-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
9. [Pendidikan Agama Hindu dan Budi Pekerti](kelas-05-sd/pendidikan-agama-hindu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
10. [Pendidikan Agama Islam dan Budi Pekerti](kelas-05-sd/pendidikan-agama-islam-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
11. [Pendidikan Agama Katolik dan Budi Pekerti](kelas-05-sd/pendidikan-agama-katolik-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
12. [Pendidikan Agama Khonghucu dan Budi Pekerti](kelas-05-sd/pendidikan-agama-khonghucu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
13. [Pendidikan Agama Kristen dan Budi Pekerti](kelas-05-sd/pendidikan-agama-kristen-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
14. [Pendidikan Kepercayaan terhadap Tuhan Yang Maha Esa](kelas-05-sd/pendidikan-kepercayaan-terhadap-tuhan-yang-maha-esa.md) — Layanan sesuai ketentuan tersendiri.
15. [Pendidikan Pancasila](kelas-05-sd/pendidikan-pancasila.md) — Wajib.
16. [Seni Musik](kelas-05-sd/seni-musik.md) — Pilihan dalam kelompok Seni dan Budaya.
17. [Seni Rupa](kelas-05-sd/seni-rupa.md) — Pilihan dalam kelompok Seni dan Budaya.
18. [Seni Tari](kelas-05-sd/seni-tari.md) — Pilihan dalam kelompok Seni dan Budaya.
19. [Seni Teater](kelas-05-sd/seni-teater.md) — Pilihan dalam kelompok Seni dan Budaya.

### Kelas 6 SD

19 berkas:

1. [Bahasa Indonesia](kelas-06-sd/bahasa-indonesia.md) — Wajib.
2. [Bahasa Inggris](kelas-06-sd/bahasa-inggris.md) — Wajib.
3. [IPAS](kelas-06-sd/ipas.md) — Wajib.
4. [Koding dan Kecerdasan Artifisial](kelas-06-sd/koding-dan-kecerdasan-artifisial.md) — Pilihan.
5. [Matematika](kelas-06-sd/matematika.md) — Wajib.
6. [Muatan Lokal](kelas-06-sd/muatan-lokal.md) — Jika diselenggarakan.
7. [PJOK](kelas-06-sd/pjok.md) — Wajib.
8. [Pendidikan Agama Buddha dan Budi Pekerti](kelas-06-sd/pendidikan-agama-buddha-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
9. [Pendidikan Agama Hindu dan Budi Pekerti](kelas-06-sd/pendidikan-agama-hindu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
10. [Pendidikan Agama Islam dan Budi Pekerti](kelas-06-sd/pendidikan-agama-islam-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
11. [Pendidikan Agama Katolik dan Budi Pekerti](kelas-06-sd/pendidikan-agama-katolik-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
12. [Pendidikan Agama Khonghucu dan Budi Pekerti](kelas-06-sd/pendidikan-agama-khonghucu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
13. [Pendidikan Agama Kristen dan Budi Pekerti](kelas-06-sd/pendidikan-agama-kristen-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
14. [Pendidikan Kepercayaan terhadap Tuhan Yang Maha Esa](kelas-06-sd/pendidikan-kepercayaan-terhadap-tuhan-yang-maha-esa.md) — Layanan sesuai ketentuan tersendiri.
15. [Pendidikan Pancasila](kelas-06-sd/pendidikan-pancasila.md) — Wajib.
16. [Seni Musik](kelas-06-sd/seni-musik.md) — Pilihan dalam kelompok Seni dan Budaya.
17. [Seni Rupa](kelas-06-sd/seni-rupa.md) — Pilihan dalam kelompok Seni dan Budaya.
18. [Seni Tari](kelas-06-sd/seni-tari.md) — Pilihan dalam kelompok Seni dan Budaya.
19. [Seni Teater](kelas-06-sd/seni-teater.md) — Pilihan dalam kelompok Seni dan Budaya.

### Kelas 1 SMP

25 berkas:

1. [Bahasa Indonesia](kelas-07-smp/bahasa-indonesia.md) — Wajib.
2. [Bahasa Inggris](kelas-07-smp/bahasa-inggris.md) — Wajib.
3. [IPA](kelas-07-smp/ipa.md) — Wajib.
4. [IPS](kelas-07-smp/ips.md) — Wajib.
5. [Informatika](kelas-07-smp/informatika.md) — Wajib.
6. [Koding dan Kecerdasan Artifisial](kelas-07-smp/koding-dan-kecerdasan-artifisial.md) — Pilihan.
7. [Matematika](kelas-07-smp/matematika.md) — Wajib.
8. [Muatan Lokal](kelas-07-smp/muatan-lokal.md) — Jika diselenggarakan.
9. [PJOK](kelas-07-smp/pjok.md) — Wajib.
10. [Pendidikan Agama Buddha dan Budi Pekerti](kelas-07-smp/pendidikan-agama-buddha-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
11. [Pendidikan Agama Hindu dan Budi Pekerti](kelas-07-smp/pendidikan-agama-hindu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
12. [Pendidikan Agama Islam dan Budi Pekerti](kelas-07-smp/pendidikan-agama-islam-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
13. [Pendidikan Agama Katolik dan Budi Pekerti](kelas-07-smp/pendidikan-agama-katolik-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
14. [Pendidikan Agama Khonghucu dan Budi Pekerti](kelas-07-smp/pendidikan-agama-khonghucu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
15. [Pendidikan Agama Kristen dan Budi Pekerti](kelas-07-smp/pendidikan-agama-kristen-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
16. [Pendidikan Kepercayaan terhadap Tuhan Yang Maha Esa](kelas-07-smp/pendidikan-kepercayaan-terhadap-tuhan-yang-maha-esa.md) — Layanan sesuai ketentuan tersendiri.
17. [Pendidikan Pancasila](kelas-07-smp/pendidikan-pancasila.md) — Wajib.
18. [Prakarya Budi Daya](kelas-07-smp/prakarya-budi-daya.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
19. [Prakarya Kerajinan](kelas-07-smp/prakarya-kerajinan.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
20. [Prakarya Pengolahan](kelas-07-smp/prakarya-pengolahan.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
21. [Prakarya Rekayasa](kelas-07-smp/prakarya-rekayasa.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
22. [Seni Musik](kelas-07-smp/seni-musik.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
23. [Seni Rupa](kelas-07-smp/seni-rupa.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
24. [Seni Tari](kelas-07-smp/seni-tari.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
25. [Seni Teater](kelas-07-smp/seni-teater.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.

### Kelas 2 SMP

25 berkas:

1. [Bahasa Indonesia](kelas-08-smp/bahasa-indonesia.md) — Wajib.
2. [Bahasa Inggris](kelas-08-smp/bahasa-inggris.md) — Wajib.
3. [IPA](kelas-08-smp/ipa.md) — Wajib.
4. [IPS](kelas-08-smp/ips.md) — Wajib.
5. [Informatika](kelas-08-smp/informatika.md) — Wajib.
6. [Koding dan Kecerdasan Artifisial](kelas-08-smp/koding-dan-kecerdasan-artifisial.md) — Pilihan.
7. [Matematika](kelas-08-smp/matematika.md) — Wajib.
8. [Muatan Lokal](kelas-08-smp/muatan-lokal.md) — Jika diselenggarakan.
9. [PJOK](kelas-08-smp/pjok.md) — Wajib.
10. [Pendidikan Agama Buddha dan Budi Pekerti](kelas-08-smp/pendidikan-agama-buddha-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
11. [Pendidikan Agama Hindu dan Budi Pekerti](kelas-08-smp/pendidikan-agama-hindu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
12. [Pendidikan Agama Islam dan Budi Pekerti](kelas-08-smp/pendidikan-agama-islam-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
13. [Pendidikan Agama Katolik dan Budi Pekerti](kelas-08-smp/pendidikan-agama-katolik-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
14. [Pendidikan Agama Khonghucu dan Budi Pekerti](kelas-08-smp/pendidikan-agama-khonghucu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
15. [Pendidikan Agama Kristen dan Budi Pekerti](kelas-08-smp/pendidikan-agama-kristen-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
16. [Pendidikan Kepercayaan terhadap Tuhan Yang Maha Esa](kelas-08-smp/pendidikan-kepercayaan-terhadap-tuhan-yang-maha-esa.md) — Layanan sesuai ketentuan tersendiri.
17. [Pendidikan Pancasila](kelas-08-smp/pendidikan-pancasila.md) — Wajib.
18. [Prakarya Budi Daya](kelas-08-smp/prakarya-budi-daya.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
19. [Prakarya Kerajinan](kelas-08-smp/prakarya-kerajinan.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
20. [Prakarya Pengolahan](kelas-08-smp/prakarya-pengolahan.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
21. [Prakarya Rekayasa](kelas-08-smp/prakarya-rekayasa.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
22. [Seni Musik](kelas-08-smp/seni-musik.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
23. [Seni Rupa](kelas-08-smp/seni-rupa.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
24. [Seni Tari](kelas-08-smp/seni-tari.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
25. [Seni Teater](kelas-08-smp/seni-teater.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.

### Kelas 3 SMP

25 berkas:

1. [Bahasa Indonesia](kelas-09-smp/bahasa-indonesia.md) — Wajib.
2. [Bahasa Inggris](kelas-09-smp/bahasa-inggris.md) — Wajib.
3. [IPA](kelas-09-smp/ipa.md) — Wajib.
4. [IPS](kelas-09-smp/ips.md) — Wajib.
5. [Informatika](kelas-09-smp/informatika.md) — Wajib.
6. [Koding dan Kecerdasan Artifisial](kelas-09-smp/koding-dan-kecerdasan-artifisial.md) — Pilihan.
7. [Matematika](kelas-09-smp/matematika.md) — Wajib.
8. [Muatan Lokal](kelas-09-smp/muatan-lokal.md) — Jika diselenggarakan.
9. [PJOK](kelas-09-smp/pjok.md) — Wajib.
10. [Pendidikan Agama Buddha dan Budi Pekerti](kelas-09-smp/pendidikan-agama-buddha-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
11. [Pendidikan Agama Hindu dan Budi Pekerti](kelas-09-smp/pendidikan-agama-hindu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
12. [Pendidikan Agama Islam dan Budi Pekerti](kelas-09-smp/pendidikan-agama-islam-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
13. [Pendidikan Agama Katolik dan Budi Pekerti](kelas-09-smp/pendidikan-agama-katolik-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
14. [Pendidikan Agama Khonghucu dan Budi Pekerti](kelas-09-smp/pendidikan-agama-khonghucu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
15. [Pendidikan Agama Kristen dan Budi Pekerti](kelas-09-smp/pendidikan-agama-kristen-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
16. [Pendidikan Kepercayaan terhadap Tuhan Yang Maha Esa](kelas-09-smp/pendidikan-kepercayaan-terhadap-tuhan-yang-maha-esa.md) — Layanan sesuai ketentuan tersendiri.
17. [Pendidikan Pancasila](kelas-09-smp/pendidikan-pancasila.md) — Wajib.
18. [Prakarya Budi Daya](kelas-09-smp/prakarya-budi-daya.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
19. [Prakarya Kerajinan](kelas-09-smp/prakarya-kerajinan.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
20. [Prakarya Pengolahan](kelas-09-smp/prakarya-pengolahan.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
21. [Prakarya Rekayasa](kelas-09-smp/prakarya-rekayasa.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
22. [Seni Musik](kelas-09-smp/seni-musik.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
23. [Seni Rupa](kelas-09-smp/seni-rupa.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
24. [Seni Tari](kelas-09-smp/seni-tari.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
25. [Seni Teater](kelas-09-smp/seni-teater.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.

### Kelas 1 SMA

26 berkas:

1. [Bahasa Indonesia](kelas-10-sma/bahasa-indonesia.md) — Wajib.
2. [Bahasa Inggris](kelas-10-sma/bahasa-inggris.md) — Wajib.
3. [IPA](kelas-10-sma/ipa.md) — Wajib.
4. [IPS](kelas-10-sma/ips.md) — Wajib.
5. [Informatika](kelas-10-sma/informatika.md) — Wajib.
6. [Koding dan Kecerdasan Artifisial](kelas-10-sma/koding-dan-kecerdasan-artifisial.md) — Pilihan.
7. [Matematika](kelas-10-sma/matematika.md) — Wajib.
8. [Muatan Lokal](kelas-10-sma/muatan-lokal.md) — Jika diselenggarakan.
9. [PJOK](kelas-10-sma/pjok.md) — Wajib.
10. [Pendidikan Agama Buddha dan Budi Pekerti](kelas-10-sma/pendidikan-agama-buddha-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
11. [Pendidikan Agama Hindu dan Budi Pekerti](kelas-10-sma/pendidikan-agama-hindu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
12. [Pendidikan Agama Islam dan Budi Pekerti](kelas-10-sma/pendidikan-agama-islam-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
13. [Pendidikan Agama Katolik dan Budi Pekerti](kelas-10-sma/pendidikan-agama-katolik-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
14. [Pendidikan Agama Khonghucu dan Budi Pekerti](kelas-10-sma/pendidikan-agama-khonghucu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
15. [Pendidikan Agama Kristen dan Budi Pekerti](kelas-10-sma/pendidikan-agama-kristen-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
16. [Pendidikan Kepercayaan terhadap Tuhan Yang Maha Esa](kelas-10-sma/pendidikan-kepercayaan-terhadap-tuhan-yang-maha-esa.md) — Layanan sesuai ketentuan tersendiri.
17. [Pendidikan Pancasila](kelas-10-sma/pendidikan-pancasila.md) — Wajib.
18. [Prakarya Budi Daya](kelas-10-sma/prakarya-budi-daya.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
19. [Prakarya Kerajinan](kelas-10-sma/prakarya-kerajinan.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
20. [Prakarya Pengolahan](kelas-10-sma/prakarya-pengolahan.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
21. [Prakarya Rekayasa](kelas-10-sma/prakarya-rekayasa.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
22. [Sejarah](kelas-10-sma/sejarah.md) — Komponen IPS / pengayaan terpisah.
23. [Seni Musik](kelas-10-sma/seni-musik.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
24. [Seni Rupa](kelas-10-sma/seni-rupa.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
25. [Seni Tari](kelas-10-sma/seni-tari.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.
26. [Seni Teater](kelas-10-sma/seni-teater.md) — Pilihan dalam kelompok Seni, Budaya, dan Prakarya.

### Kelas 2 SMA

41 berkas:

1. [Antropologi](kelas-11-sma/antropologi.md) — Pilihan.
2. [Bahasa Arab](kelas-11-sma/bahasa-arab.md) — Pilihan.
3. [Bahasa Indonesia](kelas-11-sma/bahasa-indonesia.md) — Wajib.
4. [Bahasa Indonesia Tingkat Lanjut](kelas-11-sma/bahasa-indonesia-tingkat-lanjut.md) — Pilihan.
5. [Bahasa Inggris](kelas-11-sma/bahasa-inggris.md) — Wajib.
6. [Bahasa Inggris Tingkat Lanjut](kelas-11-sma/bahasa-inggris-tingkat-lanjut.md) — Pilihan.
7. [Bahasa Jepang](kelas-11-sma/bahasa-jepang.md) — Pilihan.
8. [Bahasa Jerman](kelas-11-sma/bahasa-jerman.md) — Pilihan.
9. [Bahasa Korea](kelas-11-sma/bahasa-korea.md) — Pilihan.
10. [Bahasa Mandarin](kelas-11-sma/bahasa-mandarin.md) — Pilihan.
11. [Bahasa Prancis](kelas-11-sma/bahasa-prancis.md) — Pilihan.
12. [Biologi](kelas-11-sma/biologi.md) — Pilihan.
13. [Ekonomi](kelas-11-sma/ekonomi.md) — Pilihan.
14. [Fisika](kelas-11-sma/fisika.md) — Pilihan.
15. [Geografi](kelas-11-sma/geografi.md) — Pilihan.
16. [Informatika](kelas-11-sma/informatika.md) — Pilihan.
17. [Kimia](kelas-11-sma/kimia.md) — Pilihan.
18. [Koding dan Kecerdasan Artifisial](kelas-11-sma/koding-dan-kecerdasan-artifisial.md) — Pilihan.
19. [Matematika](kelas-11-sma/matematika.md) — Wajib.
20. [Matematika Tingkat Lanjut](kelas-11-sma/matematika-tingkat-lanjut.md) — Pilihan.
21. [Muatan Lokal](kelas-11-sma/muatan-lokal.md) — Jika diselenggarakan.
22. [PJOK](kelas-11-sma/pjok.md) — Wajib.
23. [Pendidikan Agama Buddha dan Budi Pekerti](kelas-11-sma/pendidikan-agama-buddha-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
24. [Pendidikan Agama Hindu dan Budi Pekerti](kelas-11-sma/pendidikan-agama-hindu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
25. [Pendidikan Agama Islam dan Budi Pekerti](kelas-11-sma/pendidikan-agama-islam-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
26. [Pendidikan Agama Katolik dan Budi Pekerti](kelas-11-sma/pendidikan-agama-katolik-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
27. [Pendidikan Agama Khonghucu dan Budi Pekerti](kelas-11-sma/pendidikan-agama-khonghucu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
28. [Pendidikan Agama Kristen dan Budi Pekerti](kelas-11-sma/pendidikan-agama-kristen-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
29. [Pendidikan Kepercayaan terhadap Tuhan Yang Maha Esa](kelas-11-sma/pendidikan-kepercayaan-terhadap-tuhan-yang-maha-esa.md) — Layanan sesuai ketentuan tersendiri.
30. [Pendidikan Pancasila](kelas-11-sma/pendidikan-pancasila.md) — Wajib.
31. [Prakarya dan Kewirausahaan Budi Daya](kelas-11-sma/prakarya-dan-kewirausahaan-budi-daya.md) — Pilihan.
32. [Prakarya dan Kewirausahaan Kerajinan](kelas-11-sma/prakarya-dan-kewirausahaan-kerajinan.md) — Pilihan.
33. [Prakarya dan Kewirausahaan Pengolahan](kelas-11-sma/prakarya-dan-kewirausahaan-pengolahan.md) — Pilihan.
34. [Prakarya dan Kewirausahaan Rekayasa](kelas-11-sma/prakarya-dan-kewirausahaan-rekayasa.md) — Pilihan.
35. [Sejarah](kelas-11-sma/sejarah.md) — Wajib.
36. [Sejarah Tingkat Lanjut](kelas-11-sma/sejarah-tingkat-lanjut.md) — Pilihan.
37. [Seni Musik](kelas-11-sma/seni-musik.md) — Pilihan dalam kelompok Seni dan Budaya.
38. [Seni Rupa](kelas-11-sma/seni-rupa.md) — Pilihan dalam kelompok Seni dan Budaya.
39. [Seni Tari](kelas-11-sma/seni-tari.md) — Pilihan dalam kelompok Seni dan Budaya.
40. [Seni Teater](kelas-11-sma/seni-teater.md) — Pilihan dalam kelompok Seni dan Budaya.
41. [Sosiologi](kelas-11-sma/sosiologi.md) — Pilihan.

### Kelas 3 SMA

41 berkas:

1. [Antropologi](kelas-12-sma/antropologi.md) — Pilihan.
2. [Bahasa Arab](kelas-12-sma/bahasa-arab.md) — Pilihan.
3. [Bahasa Indonesia](kelas-12-sma/bahasa-indonesia.md) — Wajib.
4. [Bahasa Indonesia Tingkat Lanjut](kelas-12-sma/bahasa-indonesia-tingkat-lanjut.md) — Pilihan.
5. [Bahasa Inggris](kelas-12-sma/bahasa-inggris.md) — Wajib.
6. [Bahasa Inggris Tingkat Lanjut](kelas-12-sma/bahasa-inggris-tingkat-lanjut.md) — Pilihan.
7. [Bahasa Jepang](kelas-12-sma/bahasa-jepang.md) — Pilihan.
8. [Bahasa Jerman](kelas-12-sma/bahasa-jerman.md) — Pilihan.
9. [Bahasa Korea](kelas-12-sma/bahasa-korea.md) — Pilihan.
10. [Bahasa Mandarin](kelas-12-sma/bahasa-mandarin.md) — Pilihan.
11. [Bahasa Prancis](kelas-12-sma/bahasa-prancis.md) — Pilihan.
12. [Biologi](kelas-12-sma/biologi.md) — Pilihan.
13. [Ekonomi](kelas-12-sma/ekonomi.md) — Pilihan.
14. [Fisika](kelas-12-sma/fisika.md) — Pilihan.
15. [Geografi](kelas-12-sma/geografi.md) — Pilihan.
16. [Informatika](kelas-12-sma/informatika.md) — Pilihan.
17. [Kimia](kelas-12-sma/kimia.md) — Pilihan.
18. [Koding dan Kecerdasan Artifisial](kelas-12-sma/koding-dan-kecerdasan-artifisial.md) — Pilihan.
19. [Matematika](kelas-12-sma/matematika.md) — Wajib.
20. [Matematika Tingkat Lanjut](kelas-12-sma/matematika-tingkat-lanjut.md) — Pilihan.
21. [Muatan Lokal](kelas-12-sma/muatan-lokal.md) — Jika diselenggarakan.
22. [PJOK](kelas-12-sma/pjok.md) — Wajib.
23. [Pendidikan Agama Buddha dan Budi Pekerti](kelas-12-sma/pendidikan-agama-buddha-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
24. [Pendidikan Agama Hindu dan Budi Pekerti](kelas-12-sma/pendidikan-agama-hindu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
25. [Pendidikan Agama Islam dan Budi Pekerti](kelas-12-sma/pendidikan-agama-islam-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
26. [Pendidikan Agama Katolik dan Budi Pekerti](kelas-12-sma/pendidikan-agama-katolik-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
27. [Pendidikan Agama Khonghucu dan Budi Pekerti](kelas-12-sma/pendidikan-agama-khonghucu-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
28. [Pendidikan Agama Kristen dan Budi Pekerti](kelas-12-sma/pendidikan-agama-kristen-dan-budi-pekerti.md) — Wajib sesuai agama peserta didik.
29. [Pendidikan Kepercayaan terhadap Tuhan Yang Maha Esa](kelas-12-sma/pendidikan-kepercayaan-terhadap-tuhan-yang-maha-esa.md) — Layanan sesuai ketentuan tersendiri.
30. [Pendidikan Pancasila](kelas-12-sma/pendidikan-pancasila.md) — Wajib.
31. [Prakarya dan Kewirausahaan Budi Daya](kelas-12-sma/prakarya-dan-kewirausahaan-budi-daya.md) — Pilihan.
32. [Prakarya dan Kewirausahaan Kerajinan](kelas-12-sma/prakarya-dan-kewirausahaan-kerajinan.md) — Pilihan.
33. [Prakarya dan Kewirausahaan Pengolahan](kelas-12-sma/prakarya-dan-kewirausahaan-pengolahan.md) — Pilihan.
34. [Prakarya dan Kewirausahaan Rekayasa](kelas-12-sma/prakarya-dan-kewirausahaan-rekayasa.md) — Pilihan.
35. [Sejarah](kelas-12-sma/sejarah.md) — Wajib.
36. [Sejarah Tingkat Lanjut](kelas-12-sma/sejarah-tingkat-lanjut.md) — Pilihan.
37. [Seni Musik](kelas-12-sma/seni-musik.md) — Pilihan dalam kelompok Seni dan Budaya.
38. [Seni Rupa](kelas-12-sma/seni-rupa.md) — Pilihan dalam kelompok Seni dan Budaya.
39. [Seni Tari](kelas-12-sma/seni-tari.md) — Pilihan dalam kelompok Seni dan Budaya.
40. [Seni Teater](kelas-12-sma/seni-teater.md) — Pilihan dalam kelompok Seni dan Budaya.
41. [Sosiologi](kelas-12-sma/sosiologi.md) — Pilihan.

## Sumber

1. [Permendikdasmen Nomor 13 Tahun 2025](https://kurikulum.kemendikdasmen.go.id/file/1752637369_manage_file.pdf).
2. [Keputusan BSKAP Nomor 046/H/KR/2025 Lampiran II](https://kurikulum.kemendikdasmen.go.id/file/1753929861_manage_file.pdf).
3. [Panduan mata pelajaran resmi Kemendikdasmen](https://kurikulum.kemendikdasmen.go.id/panduan-mapel).

<!-- smp7-stage1-20261129 -->

Bank soal tiga mapel prioritas kelas 7 selesai: [24 materi/2.400 aktif](kelas-07-smp/bank-soal/README.md), terdiri atas 1.860 baru dan 540 dasar dengan ID bersama. Ini belum seluruh mapel kelas 7.

<!-- /smp7-stage1-20261129 -->

<!-- smp7-stage2-20261129 -->

Bank soal kelas 7 tahap 2 selesai: Bahasa Inggris, Pendidikan Pancasila, IPS, tambahan 24 materi/2.400 aktif. Kumulatif kini [enam mapel/48 materi/4.800 aktif](kelas-07-smp/bank-soal/README.md). Soal prasyarat bersama ditandai terbuka dan isi lama tetap utuh.
<!-- /smp7-stage2-20261129 -->

<!-- smp7-stage3-20261130 -->

Bank soal kelas 7 tahap 3 selesai: PJOK, Informatika, Koding dan Kecerdasan Artifisial, tambahan 24 materi/2.400 aktif. Kumulatif [sembilan mapel/72 materi/7.200 aktif](kelas-07-smp/bank-soal/README.md); belum seluruh kelas 7 selesai. Asal prasyarat bersama dan batas kesulitan dicatat terbuka.
<!-- /smp7-stage3-20261130 -->

<!-- smp7-stage4-20261130 -->

Bank soal kelas 7 tahap 4 selesai: Seni Musik, Seni Rupa, dan Seni Tari, tambahan 24 materi/2.400 aktif. Kumulatif [12 mapel/96 materi/9.600 aktif](kelas-07-smp/bank-soal/README.md). Komposisi ID baru, prasyarat bersama, adaptasi kasus, dan batas kesulitan dicatat. Selanjutnya empat cabang Prakarya; belum seluruh kelas 7 selesai.
<!-- /smp7-stage4-20261130 -->

<!-- smp7-stage5-20261130 -->

Bank soal kelas 7 tahap 5 selesai: empat cabang Prakarya dan lima pengayaan, tambahan 72 materi/7.200 aktif. Kumulatif [168 materi/16.800 aktif](kelas-07-smp/bank-soal/README.md), dengan [katalog lima pengayaan](pengayaan-smp/kelas-07-smp/bank-soal/README.md). Cakupan kelas 7 yang disetujui selesai; teater tetap dilewati. Asal prasyarat, desain/varian dan batas kalibrasi kesulitan dicatat.
<!-- /smp7-stage5-20261130 -->

<!-- smp8-batch1-20261130 -->

Kelas 8 batchpertama selesai: [Matematika dan IPA,16materi/1.600aktif](kelas-08-smp/bank-soal/README.md). Lingkup keseluruhan 21 mapel/program belum selesai;19 mapel/program atau 152 materi masih menunggu. Asal IDbersama,desain/varian dan batas kesulitan dicatat.
<!-- /smp8-batch1-20261130 -->


<!-- smp8-remaining-20261201 -->

## Kelas 8 SMP selesai — 1 Desember 2026

1. Lingkup disetujui 21 mapel/program: 168 materi, 16.800 soal aktif; seluruh materi berkomposisi 30 mudah, 30 sedang, 40 sulit.
2. Tahap lanjutan menyelesaikan 19 program / 152 materi / 15.200 soal: 2.717 baru dan 12.483 ID prasyarat bersama. Bukan seluruhnya soal atau ide baru; varian dan asal dicatat.
3. Seluruh 15.200 isi cocok saat baca balik; 64.041 soal lama tetap utuh. Sebanyak 687 pemeriksaan hitungan baru lulus.
4. Label sulit belum dikalibrasi peserta olimpiade. Praktik dan proses kreatif tetap membutuhkan asesmen pelengkap.
5. [Katalog lengkap kelas 8](kelas-08-smp/bank-soal/README.md); [audit database](kelas-08-smp/bank-soal/AUDIT-SISA-19.json). CSV progres diperbarui hanya untuk 152 materi tahap ini.
6. Saran berikut: audit mutu dan tingkat kesulitan dengan sampel pengguna/guru sebelum melanjutkan kelas 9. Teater, agama/kepercayaan, dan muatan lokal tetap dilewati.
<!-- /smp8-remaining-20261201 -->


<!-- smp-quality-g9-20261201 -->

## Audit mutu kelas 8 dan awal kelas 9 — 1 Desember 2026

1. Kelas 8: audit struktur 16.800 soal; pendalaman tiga prioritas mengganti 770 soal. Total aktif tetap 16.800. Teks serta opsi lama disimpan, versi dan tindakan dicatat.
2. Kelas 9: tiga mapel / 24 materi / 2.400 aktif; 2.052 baru dan 348 prasyarat pakai ulang. Tiap materi 30 mudah, 30 sedang, 40 sulit.
3. Sebanyak 1.258 pemeriksaan hitungan terpilih lulus; 4.800 isi paket cocok pada baca balik. Label sulit belum dikalibrasi olimpiade.
4. [Audit dan bukti revisi](kelas-08-smp/audit-mutu-20261201/README.md); [katalog kelas 9](kelas-09-smp/bank-soal/README.md).
5. Berikutnya kelas 9 IPS, Bahasa Inggris, dan Pendidikan Pancasila; mapel lain kelas 9 belum diselesaikan tahap ini.
<!-- /smp-quality-g9-20261201 -->


<!-- smp-g9-social-20261201 -->

## Pembaruan 1 Desember 2026 — tiga mapel kelas 9

1. IPS, Bahasa Inggris, Pendidikan Pancasila selesai: masing-masing 8 materi / 800 soal baru aktif; total 24 materi / 2.400.
2. Setiap materi 30 mudah, 30 sedang, 40 sulit. Baca balik seluruh 2.400 cocok; 93 pemeriksaan angka terpilih lulus.
3. Kelas 9 kini enam mapel / 48 materi / 4.800 soal aktif. Mapel/program lain belum seluruhnya selesai.
4. [Katalog kelas 9](kelas-09-smp/bank-soal/README.md); [audit dan catatan revisi](kelas-09-smp/audit-tiga-mapel-20261201/README.md).
5. Satu redaksi pilihan Bahasa Inggris diperjelas melalui versi aplikasi; berkas awal disimpan dan progres menunjuk paket revisi aktif.
6. Berikutnya: PJOK, Informatika, Koding dan Kecerdasan Artifisial kelas 9. Label sulit tetap editorial, belum dikalibrasi peserta olimpiade.

<!-- /smp-g9-social-20261201 -->
