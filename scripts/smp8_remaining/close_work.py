from core import *
from collections import Counter
BASE=ROOT/'docs/kurikulum/kelas-08-smp/bank-soal';audit=json.loads((BASE/'AUDIT-SISA-19.json').read_text());files=json.loads((HERE/'FINAL-MANIFEST.json').read_text())
# All initial197 candidate images were viewed in17 contact sheets; remaining source
# images are a subset. Four original added diagrams were inspected individually.
initial=json.loads((HERE/'FOUNDATIONS-BEFORE-ALIGNMENT.json').read_text());viewed=set()
for mats in initial.values():
 for items in mats.values():
  for q in items:
   im=json.loads(q['existing']['image_json'])if q['existing']['image_json']else None
   if im:
    for x in [im]+im.get('additional_images',[]):viewed.add(x['sha256'])
assert len(viewed)==197
for p in (HERE/'images').glob('*.png'):viewed.add(digest(p))
current=set()
for e in audit['materials']:current.update(json.loads((ROOT/e['folder']/'review.json').read_text())['sha256_images'].values())
assert len(current)==160 and current<=viewed
save(HERE/'VISUAL-REVIEW.json',dict(status='passed',current_distinct_images=len(current),current_references=207,candidate_source_images_viewed=197,source_contact_sheets_viewed=17,new_diagrams_viewed=4,final_image_hashes=sorted(current),scope='Semua gambar sumber kandidat ditinjau dalam lembar kontak; kandidat yang dibuang tidak dimasukkan. Empat diagram baru ditinjau ukuran penuh. Semua gambar akhir tercakup; bukan pengujian seluruh halaman antarmuka.'))
writeup='''# Sisa kelas 8 selesai — 1 Desember 2026

1. Seluruh 19 mapel/program telah diimpor dan aktif: 152 materi, 15.200 soal. Bersama Matematika dan IPA tahap pertama, kelas 8 mencakup 21 program, 168 materi, 16.800 soal aktif dalam lingkup yang disetujui.
2. Tiap materi 100 soal: 30 mudah, 30 sedang, 40 sulit. Tahap ini berisi 2.717 soal baru dan 12.483 ID prasyarat bersama, termasuk sumber kelas lebih rendah. Kasus/testlet dan varian dinyatakan; bukan 15.200 ide independen dan belum dikalibrasi kompetisi.
3. Sebanyak 350 kandidat diganti untuk kecocokan topik; 640 kandidat Prakarya diganti kasus yang menilai bahan, teknik, proses, keselamatan dan fungsi. Semua sumber lama dipertahankan.
4. Sebanyak 687 pemeriksaan hitungan baru lulus; 15.200 isi cocok pada baca balik setelah normalisasi standar impor (trim tepi dan penomoran marker gambar). Sebanyak 160 gambar berbeda/207 referensi cocok hash dan piksel.
5. Seluruh 64.041 soal lama beserta opsi, versi, metadata dan cakupannya tetap utuh. Penambahan cakupan kelas 8 hanya pada ID pakai ulang yang disetujui. Tidak ada perubahan UI, commit, deploy atau reset.
6. Hanya 152 baris status progres yang berubah. Verifikasi 1.823 tautan lokal dan ikatan sumber lulus; berkas impor tahap pertama tetap sama. Peninjauan semantik sumber lama memakai pemetaan dan sampel; tidak diklaim sebagai pembacaan manual ulang seluruh 12.483 butir.
7. Paket terbit dibekukan. Jangan menjalankan penulis atau memilih ulang fondasi. Jika ditemukan masalah, gunakan koreksi berbasis ID/versi dan catat audit; jangan mengubah CSV terbit diam-diam.
8. Bukti lengkap: [katalog kelas 8](../../docs/kurikulum/kelas-08-smp/bank-soal/README.md), [audit database](../../docs/kurikulum/kelas-08-smp/bank-soal/AUDIT-SISA-19.json), [verifikasi berkas](../../docs/kurikulum/kelas-08-smp/bank-soal/VERIFIKASI-BERKAS-SISA-19.json).
'''
(HERE/'WORK.md').write_text(writeup)
save(HERE/'COMPLETION.json',dict(status='complete',audit=audit,files=files))
print('Completion recorded; all19 programs active')
