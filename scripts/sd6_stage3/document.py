"""Catalog only this stage; guard concurrent root catalog and preserve prior report files."""
from build import *
import csv
BASE=ROOT/'docs/kurikulum/kelas-06-sd/bank-soal'
assert not(BASE/'VERIFIKASI-TAHAP-3.json').exists(),'Published catalog frozen; use bounded edits.'
A=json.loads((BASE/'AUDIT-TAHAP-3.json').read_text());assert A['status']=='complete'and A['exact_database_content_matches']==2400
NAMES={'seni-musik':'Seni Musik','seni-rupa':'Seni Rupa','seni-tari':'Seni Tari'}
rows=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
for s in SUBJECTS:
 ms=[m for m in A['materials']if m['subject']==s]
 summary=[f'# {NAMES[s]} — bank soal kelas 6 SD','',f'1. **Delapan materi, 800 soal sudah diimpor dan aktif.** Tiap materi 100 butir: 30 mudah, 30 sedang, 40 sulit.',f'2. Komposisi {sum(m["new"]for m in ms)} soal baru dan {sum(m["shared"]for m in ms)} dasar terkurasi dengan ID bersama. Isi, versi dan urutan opsi sumber dipertahankan.',f'3. [Kurikulum](../../{s}.md), [riset tahap 3](../RESEARCH-TAHAP-3.md), [audit bank](../AUDIT-TAHAP-3.json), [katalog kelas 6](../README.md).','', '## Materi','']
 for n in range(1,9):
  p=destination(s,n);r=next(r for r in rows if r['folder']==str(p.relative_to(ROOT)));m=next(m for m in ms if m['number']==n)
  summary.append(f'{n}. [Semester {r["semester"]}: {r["materi"]}]({p.name}/README.md) — 100 aktif; {m["new"]} baru/{m["shared"]} dasar bersama.')
  text=[f'# {r["materi"]} — {NAMES[s]}, kelas 6 SD','',f'1. **Semester {r["semester"]}; status aktif.** 100 soal: 30 mudah, 30 sedang, 40 sulit. Seluruh 100 isi cocok pada baca balik setelah impor.',f'2. **Komposisi:** {m["new"]} baru dan {m["shared"]} dasar terkurasi memakai ID bersama. Semua 40 sulit baru dalam delapan konteks; lima pertanyaan per konteks, bukan 40 cerita terpisah.',f'3. **Cakupan:** {ALIGNMENT[s][n]}','4. [Naskah soal, kunci dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [CSV impor](impor.csv), [gambar](gambar/), [asal butir](ASAL-BUTIR.json).','5. [Catatan kurasi](KURASI.json), [hasil impor](import-receipt.json), [status pemeriksaan](review.json), [checksum CSV](impor.csv.sha256).',f'6. [Kurikulum](../../../{s}.md), [riset](../../RESEARCH-TAHAP-3.md), [ringkasan tahap](../../TAHAP-3.md), [katalog mapel](../README.md).','7. Tingkat sulit adalah penilaian editorial yang belum dikalibrasi pada peserta atau seleksi tertentu. Soal tertulis melengkapi praktik serta penilaian guru.','']
  (p/'README.md').write_text('\n'.join(text))
 (BASE/s/'README.md').write_text('\n'.join(summary)+'\n')
notes=json.loads((HERE/'RESEARCH-NOTES.json').read_text())
read={
'musik':'CP Fase C pada teks splitlines667–699; materi nada/irama/melodi1805–1834 serta notasi1996–2013. Beberapa contoh kontekstual juga dibaca; bukan seluruh panduan.',
'rupa':'CP Fase C splitlines573–605; unsur/prinsip1738–1771 serta bagian eksplorasi bahan, kolase, model dan pameran. Tidak mengadopsi seluruh daftar aktivitas sebagai kewajiban kelas6.',
 'tari':'CP Fase C splitlines725–759; kajian bentuk penyajian1478–1518 dan bagian desain kelompok. Pembedaan hadap/lintasan, waktu/tenaga serta susunan kelompok mengikuti pengembangan aplikasi.'}
for k,v in notes['official_guides'].items():v['reviewed']=read[k]
notes['sources_read']=[
{'url':'https://asia-archive.si.edu/essays/article-hynson/','used':'Smithsonian, bagian Indonesian Angklung paragraf35–46: tabung/bingkai bambu, cara goyang, ragam penyetelan serta permainan pergiliran. Tidak mengklaim semua angklung hanya satu tinggi; pembagian satu nada dinyatakan khusus perangkat latihan.'},
{'url':'https://asia.si.edu/education/educator-resources/teaching-china-with-the-smithsonian/lesson-plans/batik-textile-connections-from-china-to-today/','used':'Smithsonian, Background/Vocabulary tentang prinsip perintang tekstil Tiongkok serta contoh krayon-kertas. Halaman berlabel middle/high school; hanya fakta teknik diambil dan disesuaikan, bukan seluruh kegiatan dianggap standar SD. Tidak meminta murid memakai malam panas.'},
{'url':'https://www.indonesia.travel/id/id/destination/sumatra/aceh/saman-dance','used':'Halaman resmi pariwisata, bagian asal Gayo/Aceh serta hubungan tepuk, tubuh dan syair. Tidak menyalin klaim pencipta tunggal, tanggal atau jumlah penari sebagai aturan semua penyajian.'}]
notes['access_notes']=['Tiga panduan resmi berhasil diunduh dan diekstrak; hash dicatat. Bagian yang disebut dibaca, bukan seluruh panduan.','Python splitlines memperlakukan form-feed sebagai batas baris; rentang pembacaan CP diperiksa dengan cara itu agar tidak salah mengambil bagian Fase D.','Halaman UNESCO angklung, batik dan Saman serta variasi tautannya meminta JavaScript/verifikasi. Tidak mengklaim membaca isi penuh; sumber konsep yang benar-benar terbuka dicatat terpisah.','Kelas/semester mengikuti rancangan tahunan Project Pintar yang mengembangkan Fase C kelas5–6, bukan bab nasional baku.','Notasi, legenda dan acuan arah khusus dijelaskan dalam soal; motif serta diagram baru dibuat untuk latihan ini, bukan salinan lagu atau karya visual dari sumber.']
notes['scope']={'materials':24,'questions':2400,'new':1110,'shared':1290,'new_hard_cases':192,'new_hard_questions':960,'date':'2026-11-23'}
(HERE/'RESEARCH-NOTES.json').write_text(json.dumps(notes,ensure_ascii=False,indent=2)+'\n');(BASE/'RESEARCH-NOTES-TAHAP-3.json').write_text(json.dumps(notes,ensure_ascii=False,indent=2)+'\n')
text=['# Riset kelas 6 SD — Seni Musik, Seni Rupa, Seni Tari','', '1. Riset dimulai sebelum penulisan dan diperiksa 23 November 2026. Tiga mapel seni masing-masing mengikuti delapan materi pada kurikulum kelas 6, empat materi per semester.', '2. **Acuan:** CP Fase C mencakup kelas 5–6. Urutan topik dan semester merupakan rancangan Project Pintar. Seni berada dalam kelompok pilihan; dokumen ini tidak menyatakan semua cabang seni wajib diambil bersamaan.', '3. **Musik:** analisis durasi, diam dan kontur; tempo versus dinamika; keragaman bunyi serta konteks; latihan teknik; aransemen, peran ansambel, pentas dan evaluasi berbukti. Soal tertulis tidak menguji pendengaran nyata atau menggantikan latihan vokal/instrumen.', '4. **Rupa:** hubungan unsur/prinsip, kedalaman dan sudut pandang, teknik lintas budaya, hierarki poster, eksperimen media, struktur tiga dimensi, portofolio serta kurasi pameran. Pemilihan bahan dihubungkan dengan efek visual, bukan sekadar definisi atau hitungan.', '5. **Tari:** bentuk dan konteks tradisi; ruang, waktu, tenaga dan ekspresi; iringan; koreografi; kolaborasi, revisi, pentas dan refleksi. Dibedakan lintasan dari hadap, tempo dari tenaga, dan serempak dari giliran terencana. Tidak menilai kemampuan motorik murid hanya dengan jawaban tertulis.', '6. **Penggunaan dasar bersama:** 1.290 butir relevan dipilih dari paket kelas 5 yang terkurasi. ID, versi, isi, kunci dan urutan opsi dipertahankan; tidak digandakan identitasnya. Total soal baru 1.110, termasuk 960 sulit baru dalam 192 konteks. Tidak dihitung sebagai 2.400 soal baru.', '7. **Pemetaan khusus:** musik analisis mengambil dasar notasi/frasa, variasi tempo mengambil dasar unsur/ekspresi. Rupa eksperimen media serta tari kolaborasi masing-masing 100 baru; rupa portofolio memiliki 70 baru dan 30 dasar kritik. Materi dasar lain digunakan sebagai prasyarat yang dinyatakan, bukan pengganti seluruh kompetensi baru.','', '## Panduan resmi','']
for i,(k,v)in enumerate(notes['official_guides'].items(),1):text.append(f'{i}. [Panduan Seni {k.title()} 2025]({v["url"]}). {v["reviewed"]}')
text+=['','## Sumber konsep dan budaya','']
for i,item in enumerate(notes['sources_read'],1):text.append(f'{i}. [{item["url"].split("/")[2]} — sumber yang dibaca]({item["url"]}). {item["used"]}')
text+=['','## Kurasi dan batas pemeriksaan','', '1. Draf dibaca ulang melalui konteks, soal-kunci serta pembahasan; makna pilihan diperiksa lagi setelah peringkasan dan pengacakan. 192 pemeriksaan makna kasus serta 41 model/pemeriksaan terarah melengkapi pembacaan. Tidak mengklaim pembacaan manual baru seluruh 1.290 dasar.', '2. Ditemukan dominasi jawaban benar yang lebih panjang; pilihan benar diringkas tanpa mengubah maksud. Sebaran panjang diperiksa sesudahnya. Empat puluh pertanyaan penutup diubah menjadi pertanyaan yang menyebut konteksnya.', '3. Ulangan kedua kelompok pada kanon dijelaskan eksplisit. Permukaan datar untuk tiang dan lebar tetap pada jalan perspektif diperjelas. Kalimat umpan balik dinamika serta spasi angka diperbaiki secara terbatas.', '4. Semua 32 gambar berbeda dibuka bersama konteks: 24 baru dan 8 dasar, digunakan pada 38 butir. Nomor hitungan tari diperjelas menjadi 1–8, tumpuan sempit digambar konsisten dan label panggung dijauhkan dari tanda posisi. Poster draf sengaja memuat hierarki buruk sebagai bahan soal.', '5. Label sulit merupakan penilaian editorial analisis kasus dengan prasyarat Fase C, belum kalibrasi peserta atau standar seleksi olimpiade tertentu. Rujukan nasional tidak menetapkan bab tahunan baku untuk setiap kelas.', '6. Pilihan ganda melengkapi mendengar, praktik musik, penciptaan rupa dan peragaan tari. Pemeriksaan struktur serta baca balik tidak membuktikan bebas kesalahan mutlak atau seluruh antarmuka telah diuji.', '7. [Catatan sumber dan hash](RESEARCH-NOTES-TAHAP-3.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-3.json), [audit impor](AUDIT-TAHAP-3.json), [preflight](PREFLIGHT-TAHAP-3.json), [verifikasi berkas](VERIFIKASI-TAHAP-3.json).','']
(BASE/'RESEARCH-TAHAP-3.md').write_text('\n'.join(text))
(BASE/'TAHAP-3.md').write_text('''# Kelas 6 tahap 3 — tiga cabang seni

1. Selesai 23 November 2026: Seni Musik, Seni Rupa dan Seni Tari; delapan materi/800 soal per mapel. Total 24 materi dan 2.400 soal diimpor serta aktif. Tiap materi berisi 30 mudah, 30 sedang dan 40 sulit.
2. Musik 320 baru/480 dasar bersama; Rupa 410 baru/390 dasar; Tari 380 baru/420 dasar. Total 1.110 baru dan 1.290 dasar terkurasi memakai ID bersama. Seluruh 960 sulit baru dalam 192 konteks, lima pertanyaan per konteks.
3. Kurasi merapikan panjang pilihan agar tidak membocorkan kunci, mengganti 40 pertanyaan penutup yang terlalu seragam, memperjelas ulangan kanon, acuan ruang perspektif serta beberapa kalimat. Pemeriksaan makna 192 kasus dan 41 model/cek terarah melengkapi pembacaan.
4. Semua 32 gambar berbeda diperiksa bersama soal: 24 baru dan 8 dasar pada 38 butir. Perbaikan ilustrasi mencakup hitungan 1–8, tumpuan sempit serta posisi label. Hash berkas dan piksel sumber/tersimpan cocok setelah impor.
5. Seluruh 24 paket lolos pemeriksaan format serta preflight sebelum publikasi. Baca balik 2.400 isi cocok: prompt, empat opsi berurutan, kunci, pembahasan, kelas/mapel, status, tingkat, media, serta ID dan versi dasar.
6. Isi 4.800 soal kelas 6 tahap 1–2 dan 11.200 cakupan kelas 3, 11.200 kelas 4 serta 12.322 kelas 5 tetap utuh pada bidang yang diperiksa. Kelas 6 kini 7.200 ID unik aktif pada sembilan mapel/72 materi.
7. Paket tahap 1–2 dan laporannya dipertahankan. Hanya 24 baris progres materi tahap 3 diaktifkan; tidak diperlukan perubahan aplikasi/importer.
8. [Katalog kelas](README.md), [riset](RESEARCH-TAHAP-3.md), [audit bank](AUDIT-TAHAP-3.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-3.json), [verifikasi berkas](VERIFIKASI-TAHAP-3.json), [preflight](PREFLIGHT-TAHAP-3.json).
9. Berikutnya Koding dan Kecerdasan Artifisial kelas 6 pada jalur inti aplikasi, lalu lima mapel pengayaan yang masih kosong. Kelas 6 belum seluruh jalur. Agama/kepercayaan, muatan lokal dan teater tetap dilewati.
10. Tingkat sulit belum dikalibrasi pada peserta atau seleksi tertentu. Soal tertulis melengkapi praktik serta penilaian guru; laporan tidak menyatakan bebas kesalahan mutlak.
''')
p=BASE/'README.md';assert p.read_bytes()==(BACKUP/'README.md').read_bytes(),'Concurrent catalog change; reconcile before replacing.'
p.write_text('''# Bank soal kelas 6 SD

1. **Tiga tahap selesai: sembilan mapel, 72 materi, 7.200 soal diimpor dan aktif.** Tiap mapel 800 soal; tiap materi 100 butir dengan 30 mudah, 30 sedang dan 40 sulit. Kelas 6 belum seluruh mata pelajaran/jalur aplikasi.
2. **Komposisi kumulatif:** 3.590 baru dan 3.610 dasar terkurasi memakai ID bersama. Tidak dihitung sebagai 7.200 soal baru. Semua ID kelas 6 unik; isi serta versi dasar dipertahankan.
3. **Tahap 1:** Matematika, Bahasa Indonesia, IPAS; 2.400 aktif (1.280 baru/1.120 dasar). [Ringkasan](TAHAP-1.md), [riset](RESEARCH.md), [audit](AUDIT-TAHAP-1.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-1.json), [verifikasi berkas](VERIFIKASI-TAHAP-1.json).
4. **Tahap 2:** Bahasa Inggris, Pendidikan Pancasila, PJOK; 2.400 aktif (1.200 baru/1.200 dasar). [Ringkasan](TAHAP-2.md), [riset](RESEARCH-TAHAP-2.md), [audit](AUDIT-TAHAP-2.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-2.json), [verifikasi berkas](VERIFIKASI-TAHAP-2.json).
5. **Tahap 3:** Seni Musik, Seni Rupa, Seni Tari; 2.400 aktif (1.110 baru/1.290 dasar). [Ringkasan](TAHAP-3.md), [riset](RESEARCH-TAHAP-3.md), [audit](AUDIT-TAHAP-3.json), [verifikasi isi](VERIFIKASI-ISI-TAHAP-3.json), [verifikasi berkas](VERIFIKASI-TAHAP-3.json).
6. CSV impor, naskah baca, kunci, pembahasan, gambar, kurasi serta bukti impor tersedia per materi. Tahap 1: 33 gambar berbeda/34 referensi; tahap 2: 27/33; tahap 3: 32/38. Jumlah itu per tahap, bukan jumlah unik lintas tahap.
7. Kesulitan editorial belum menjadi kalibrasi peserta atau standar seleksi tertentu. Urutan tahunan aplikasi mengembangkan Fase C dan melengkapi praktik. [Pedoman mutu](../../PEDOMAN-MUTU-BANK-SOAL.md).

## Mata pelajaran

1. [Matematika](matematika/README.md): 8 materi, 800 aktif; 460 baru/340 dasar bersama.
2. [Bahasa Indonesia](bahasa-indonesia/README.md): 8 materi, 800 aktif; 380 baru/420 dasar bersama.
3. [IPAS](ipas/README.md): 8 materi, 800 aktif; 440 baru/360 dasar bersama.
4. [Bahasa Inggris](bahasa-inggris/README.md): 8 materi, 800 aktif; 410 baru/390 dasar bersama.
5. [Pendidikan Pancasila](pendidikan-pancasila/README.md): 8 materi, 800 aktif; 350 baru/450 dasar bersama.
6. [PJOK](pjok/README.md): 8 materi, 800 aktif; 440 baru/360 dasar bersama.
7. [Seni Musik](seni-musik/README.md): 8 materi, 800 aktif; 320 baru/480 dasar bersama.
8. [Seni Rupa](seni-rupa/README.md): 8 materi, 800 aktif; 410 baru/390 dasar bersama.
9. [Seni Tari](seni-tari/README.md): 8 materi, 800 aktif; 380 baru/420 dasar bersama.

## Urutan berikutnya

1. Koding dan Kecerdasan Artifisial kelas 6, delapan materi pada jalur inti aplikasi. Kedudukan mapel mengikuti dokumen kurikulumnya; daftar aplikasi tidak berarti semua pilihan wajib diambil.
2. Lanjutkan lima pengayaan kelas 6 yang masih kosong, dengan riset serta pemetaan yang sesuai. Pendidikan agama/kepercayaan, muatan lokal dan teater tetap dilewati.
3. Periksa [progres bank](../../bank-soal-progres.md) sebelum memulai tahap berikutnya.
''')
p=ROOT/'docs/kurikulum/bank-soal-progres.md';before=p.read_bytes();assert b'sd6-stage3-three-20261123'not in before
addition='''

<!-- sd6-stage3-three-20261123 -->

## Kelas 6 tahap 3 — Seni Musik, Seni Rupa, Seni Tari

1. Selesai 23 November 2026: **24 materi/2.400 soal diimpor dan aktif**, delapan materi/800 soal tiap mapel. Setiap materi 30 mudah, 30 sedang, 40 sulit.
2. **1.110 baru dan 1.290 dasar terkurasi memakai ID bersama**; seluruh 960 sulit baru dalam 192 konteks. Isi serta versi sumber tetap; tidak dihitung sebagai 2.400 baru.
3. Seluruh 2.400 isi cocok pada baca balik. Semua 32 gambar berbeda pada 38 butir diperiksa bersama konteks; piksel sumber/tersimpan cocok. Isi 4.800 soal kelas 6 sebelumnya dan cakupan kelas 3/4/5 tetap utuh pada bidang yang diperiksa.
4. Kelas 6 kini **sembilan mapel/72 materi/7.200 ID unik aktif**; komposisi kumulatif 3.590 baru/3.610 dasar bersama. [Katalog](kelas-06-sd/bank-soal/README.md), [ringkasan](kelas-06-sd/bank-soal/TAHAP-3.md), [riset](kelas-06-sd/bank-soal/RESEARCH-TAHAP-3.md), [audit](kelas-06-sd/bank-soal/AUDIT-TAHAP-3.json), [verifikasi isi](kelas-06-sd/bank-soal/VERIFIKASI-ISI-TAHAP-3.json), [verifikasi berkas](kelas-06-sd/bank-soal/VERIFIKASI-TAHAP-3.json).
5. Berikutnya Koding dan Kecerdasan Artifisial kelas 6, lalu lima pengayaan yang masih kosong. Agama/kepercayaan, muatan lokal serta teater tetap dilewati. Label sulit belum dikalibrasi pada peserta atau seleksi tertentu; praktik tetap diperlukan.

<!-- /sd6-stage3-three-20261123 -->
'''
assert p.read_bytes()==before;p.write_bytes(before.rstrip()+addition.encode())
print('Stage3 catalogs, research and bounded progress section written.')
