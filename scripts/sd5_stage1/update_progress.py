"""Record only the agreed 24 Grade5 priority materials and preserve unrelated progress."""
from pathlib import Path
import csv,json,hashlib,os
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
BASE=ROOT/'docs/kurikulum/kelas-05-sd/bank-soal'
SUBJECTS={'matematika':'Matematika','bahasa-indonesia':'Bahasa Indonesia','ipas':'IPAS'}
audit=json.loads((BASE/'AUDIT-TAHAP-1.json').read_text());assert audit['status']=='complete'
numeric=json.loads((HERE/'NUMERIC-REVIEW.json').read_text());content=json.loads((HERE/'CONTENT-REVIEW.json').read_text())
progress=ROOT/'docs/kurikulum/bank-soal-progres.csv';before=progress.read_bytes()
with progress.open(encoding='utf-8-sig',newline='')as f:
 reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
selected=[r for r in rows if r['jalur']=='inti'and r['kelas']=='kelas-05-sd'and r['mapel']in SUBJECTS]
assert len(selected)==24
for row in selected:
 folder=ROOT/row['folder'];receipt=json.loads((folder/'import-receipt.json').read_text())
 assert receipt['status']=='published'and receipt['readback_exact_matches']==100
 assert receipt['new']==100 and receipt['reused']==0
 assert receipt['sha256_csv']==hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest()
 row['status']='aktif'
 review=json.loads((folder/'review.json').read_text());review.update(import_status='published',readback_exact_matches=100)
 (folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
 (folder/'README.md').write_text(f"""# {row['materi']} — kelas 5 SD

1. **{SUBJECTS[row['mapel']]}, semester {row['semester']}, materi {row['nomor_materi']}** pada [rancangan tahunan](../../../{row['mapel']}.md).
2. **100 soal baru, telah diimpor dan aktif:** 30 mudah, 30 sedang, 40 sulit. Setiap butir mempunyai empat opsi, satu kunci, dan pembahasan.
3. [Naskah soal, kunci dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [CSV impor](impor.csv), [checksum](impor.csv.sha256). Gambar bila dipakai ada di folder gambar dan ditampilkan pada naskah.
4. [Kurasi](KURASI.json), [review](review.json), [asal butir](ASAL-BUTIR.json), [data penulisan](AUTHORING.json), [bukti impor](import-receipt.json).
5. [Riset dan batas asesmen](../RESEARCH.md), [pemeriksaan model/fakta](../VERIFIKASI.json), [audit mapel](../AUDIT-IMPOR.json).
6. Seluruh 100 prompt, opsi, kunci, pembahasan, cakupan serta lampiran cocok dengan bank sesudah impor. Paket terbit dibekukan; koreksi dilakukan dengan revisi tercatat yang mempertahankan ID soal.
""")
tmp=progress.with_suffix('.csv.sd5-stage1.tmp')
with tmp.open('w',encoding='utf-8',newline='')as f:
 writer=csv.DictWriter(f,fieldnames=headers);writer.writeheader();writer.writerows(rows)
assert progress.read_bytes()==before,'Concurrent progress update; reread before writing.'
os.replace(tmp,progress)
for subject,title in SUBJECTS.items():
 lines=[f'# {title} — bank soal kelas 5 SD','',
  '1. **8 materi / 800 soal baru, diimpor dan aktif.** Tiap materi 30 mudah, 30 sedang, 40 sulit.',
  '2. [Rancangan tahunan](../../'+subject+'.md), [acuan dan kurasi](RESEARCH.md), [pemeriksaan](VERIFIKASI.json), [audit impor](AUDIT-IMPOR.json).','',
  '## Materi','']
 entries=[]
 for row in sorted((r for r in selected if r['mapel']==subject),key=lambda r:int(r['nomor_materi'])):
  folder=ROOT/row['folder'];r=json.loads((folder/'import-receipt.json').read_text())
  entries.append({'number':int(row['nomor_materi']),'material':row['materi'],'semester':row['semester'],'questions':100,'new':100,'reused':0,'exact_database_matches':100,'question_ids':r['question_ids'],'csv_sha256':r['sha256_csv']})
  lines.append(f"{row['nomor_materi']}. **{row['materi']}** — semester {row['semester']}; [naskah dan pembahasan]({folder.name}/SOAL-DAN-PEMBAHASAN.md), [CSV]({folder.name}/impor.csv), [rincian pemeriksaan]({folder.name}/README.md).")
 ids=[i for e in entries for i in e['question_ids']];assert len(ids)==len(set(ids))==800
 lines+=['','1. Semua butir baru, tanpa memakai ID bersama dari kelas lain.','2. Label kesulitan editorial belum dikalibrasi dari peserta. Asesmen praktik tetap diperlukan sesuai kompetensi.']
 (BASE/subject/'README.md').write_text('\n'.join(lines)+'\n')
 (BASE/subject/'AUDIT-IMPOR.json').write_text(json.dumps({'date':'2026-11-20','status':'complete','subject':subject,'active_materials':8,'questions':800,'exact_database_matches':800,'new':800,'reused':0,'errors':[],'materials':entries},ensure_ascii=False,indent=2)+'\n')
 verification={'date':'2026-11-20','status':'passed','subject':subject,
  'numeric_certificates_passed':800 if subject=='matematika'else 0,
  'numeric_materials':[e for e in numeric['materials']if '/'+subject+'/'in e['folder']],
  'targeted_checks':[c for c in content['checks']if c['subject']==subject],
  'scope_bound_items':800,'visual_review':'Seluruh 23 gambar berbeda paket tahap ini dibuka dan diperiksa; lampiran mapel dicocokkan ke data soal.',
  'limits':content['limits']}
 (BASE/subject/'VERIFIKASI.json').write_text(json.dumps(verification,ensure_ascii=False,indent=2)+'\n')
 (BASE/subject/'RESEARCH.md').write_text(f"""# Acuan {title} kelas 5

1. Ikuti [rancangan tahunan](../../{subject}.md), semester dan urutan delapan materi di katalog.
2. [Acuan resmi, sumber konsep, dan catatan kurasi](../ACUAN-DAN-KURASI.md). Catatan ini memuat batas sumber yang berhasil dibaca, koreksi draf, dan revisi tercatat sesudah impor.
3. [Pemeriksaan model dan fakta](VERIFIKASI.json), [audit hasil impor](AUDIT-IMPOR.json). Pemeriksaan struktur saja tidak diperlakukan sebagai bukti seluruh makna dan kebenaran isi.
4. Paket berisi pilihan ganda untuk pengetahuan dan penalaran; praktik menulis, pidato, atau penyelidikan langsung dinilai secara terpisah sesuai materi.
""")

(BASE/'README.md').write_text("""# Bank soal kelas 5 SD

1. **Tahap 1 selesai: 24 materi / 2.400 soal baru, telah diimpor dan aktif.** Cakupan sesuai persetujuan pengguna: [Matematika](matematika/README.md), [Bahasa Indonesia](bahasa-indonesia/README.md), dan [IPAS](ipas/README.md).
2. Masing-masing mapel delapan materi / 800 soal. Setiap materi **30 mudah, 30 sedang, 40 sulit**, dengan empat opsi, satu kunci dan pembahasan.
3. Folder materi memuat naskah baca, CSV/checksum, gambar bila digunakan, data penulisan, asal butir, kurasi, review, dan bukti impor.
4. [Acuan dan catatan kurasi](ACUAN-DAN-KURASI.md), [audit akhir](AUDIT-TAHAP-1.json), [pemeriksaan berkas](VERIFIKASI-BERKAS.json), [pemeriksaan pra-impor](PREFLIGHT.json), [rincian tahap dan rekomendasi](TAHAP-1.md).
5. **2.400/2.400 soal cocok** dengan bank sesudah impor. Seluruh ID baru; tidak berbagi ID dengan kelas lain. Sebanyak 23 gambar berbeda dipakai pada 28 soal, termasuk lima bentuk jaring-jaring berbeda.
6. Kelas 5 sebelumnya memiliki 275 soal aktif dan 47 draf. Seluruhnya dipertahankan; total bank kelas 5 kini 2.675 soal unik aktif. Angka bank lama tidak dianggap bukti kelengkapan kurikulum.
7. Tahap ini **belum mencakup semua mapel kelas 5**. Lanjutkan Bahasa Inggris, Pendidikan Pancasila, dan PJOK; kemudian seni serta pengayaan yang diizinkan. Agama, muatan lokal, dan teater tetap dilewati sesuai arahan.
""")
(BASE/'TAHAP-1.md').write_text("""# Kelas 5 — tahap 1 selesai, 20 November 2026

1. **Matematika, Bahasa Indonesia, dan IPAS selesai: masing-masing delapan materi / 800 soal; total 2.400.** Semua sudah diimpor dan aktif.
2. Tiap materi mengikuti folder serta semester rancangan kelas 5 dan memuat 30 mudah, 30 sedang, 40 sulit. Empat opsi, satu kunci, dan pembahasan disertakan.
3. Matematika meliputi bilangan/operasi, KPK, FPB, pecahan, desimal/persen, bangun datar, bangun ruang/jaring-jaring, serta data/peluang. Ada 800 pemeriksaan model dan angka yang terikat pada kunci ekspor; kesetaraan nilai antaropsi ikut diperiksa.
4. Bahasa Indonesia meliputi dua teks, narasi, eksplanasi, laporan, klaim/bukti, pidato, apresiasi sastra, dan penyuntingan. Pertanyaan tetap menguji keterampilan bahasa meskipun latar bacaan beragam. Delapan puluh konteks asli digunakan; ejaan salah pada tugas menyunting merupakan bagian objek uji yang disengaja.
5. IPAS meliputi metode/bukti, organ, ekosistem, cahaya/bunyi/energi, bumi/cuaca, geografi Indonesia, sejarah, dan ekonomi/keberlanjutan. Ada 56 pemeriksaan angka dan jangkar fakta tambahan. Rujukan dan koreksi draf ada pada [catatan kurasi](ACUAN-DAN-KURASI.md).
6. Media: 23 gambar berbeda pada 28 soal. Lima jaring-jaring dipakai pada dua jenis pertanyaan; perintah yang sama tetap merupakan soal visual berbeda karena gambar dan susunan sisinya berbeda. Semua 2.400 gabungan teks/gambar unik; teks tanpa gambar mempunyai 2.392 bentuk berbeda.
7. [Audit akhir](AUDIT-TAHAP-1.json) memeriksa 2.400/2.400 prompt, opsi berurutan, kunci, pembahasan, tingkat, cakupan, dan media terhadap bank. Hash serta piksel gambar sesuai sumber. Seluruh 322 soal lama kelas 5 (275 aktif dan 47 draf), 11.200 soal kelas 3, serta 11.200 cakupan soal kelas 4 tetap sama isinya.
8. Semua 2.400 butir merupakan entri baru tanpa memakai ulang ID kelas lain. Total kelas 5 sekarang 2.675 soal unik aktif. Progres hanya 24 materi dalam cakupan ini yang diubah menjadi aktif.
9. Batas: kurasi dan pemeriksaan model bukan jaminan mutlak; label sulit belum dikalibrasi pada peserta atau dijamin sebagai kisi-kisi olimpiade tertentu. Pilihan ganda tidak menggantikan asesmen praktik sesuai kompetensi.
10. Empat soal pada IPAS materi 4 mendapat revisi versi 2: contoh 20/15 Hz diganti 200/150 Hz agar perbandingan tinggi nada memakai bunyi dalam rentang terdengar. ID, posisi kunci, tingkat dan cakupan tetap; [catatan revisi](ipas/04-cahaya-bunyi-dan-energi/REVISION-FREQUENCY.json) memuat sumber sebelum/sesudah dan hasil baca ulang bank.
11. Sebanyak 115 pembahasan pada Bahasa Indonesia serta IPAS materi 7 diperbaiki melalui revisi versi 2: rujukan seperti “pilihan pertama” diganti dengan rujukan tanpa posisi, sebab opsi diacak saat ekspor. Pertanyaan, opsi, kunci, ID dan cakupan tetap. Catatan sebelum/sesudah tersimpan pada REVISION-EXPLANATIONS.json di setiap folder terkait.

## Urutan berikutnya

1. **Bahasa Inggris → Pendidikan Pancasila → PJOK kelas 5**, masing-masing delapan materi sesuai rancangan tahunan. Ini melengkapi kelompok mapel inti berikutnya sebelum mengejar kelas 6.
2. Setelah itu Seni Musik, Seni Rupa, dan Seni Tari; lalu Koding/KA pilihan serta pengayaan sesuai status dan cakupan yang disepakati.
3. Tetap lewati agama/kepercayaan, muatan lokal, dan seni teater sesuai instruksi sebelumnya. Gunakan laporan soal pengguna untuk koreksi terarah dan hasil latihan untuk meninjau tingkat kesulitan.
""")
path=ROOT/'docs/kurikulum/bank-soal-progres.md';old=path.read_text();marker='<!-- sd5-stage1-20261120 -->';end='<!-- /sd5-stage1-20261120 -->'
section=marker+"\n## Pembaruan 20 November 2026 — kelas 5 tahap 1\n\n1. **Matematika, Bahasa Indonesia, dan IPAS kelas 5 selesai dan aktif:** 24 materi / 2.400 soal baru, setiap materi 30 mudah, 30 sedang, 40 sulit.\n2. Semua ID baru; isi bank lama serta kelas 3/4 tetap sama dalam audit. [Katalog](kelas-05-sd/bank-soal/README.md), [kurasi](kelas-05-sd/bank-soal/ACUAN-DAN-KURASI.md), [audit](kelas-05-sd/bank-soal/AUDIT-TAHAP-1.json).\n3. Berikutnya **Bahasa Inggris, Pendidikan Pancasila, dan PJOK kelas 5**; kemudian seni dan pengayaan yang diizinkan. Ini belum berarti seluruh mapel kelas 5 selesai.\n"+end
if marker in old:
 assert end in old;new=old[:old.index(marker)]+section+old[old.index(end)+len(end):]
else:new=old.rstrip()+'\n\n'+section+'\n'
assert path.read_text()==old,'Concurrent progress document change.'
path.write_text(new)
print('Updated exactly 24 Grade5 priority progress rows and their catalogs.')
