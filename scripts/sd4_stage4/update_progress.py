"""Update only forty Grade4 enrichment progress rows and their catalogs."""
from pathlib import Path
from collections import Counter
import csv,json,hashlib,os
from build import L,D,K,I,S
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
BASE=ROOT/'docs/kurikulum/pengayaan-sd/kelas-04-sd/bank-soal'
SUBJECTS={L:'Logika dan Berpikir Kritis',D:'Informatika dan Literasi Digital',K:'Koding dan Kecerdasan Artifisial Pradasar',I:'Pengayaan Sains/IPA',S:'Pengayaan Sosial/IPS'}
audit=json.loads((BASE/'AUDIT-TAHAP-4.json').read_text());assert audit['status']=='complete'
shared_core=set(audit['shared_ids_with_prior_core_list'])
model=json.loads((HERE/'MODEL-VERIFICATION.json').read_text());assert model['status']=='passed'
progress=ROOT/'docs/kurikulum/bank-soal-progres.csv';before=progress.read_bytes()
with progress.open(encoding='utf-8-sig',newline='')as f:
 reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
selected=[r for r in rows if r['jalur']=='pengayaan-sd'and r['kelas']=='kelas-04-sd'and r['mapel']in SUBJECTS]
assert len(selected)==40
for row in selected:
 folder=ROOT/row['folder'];receipt=json.loads((folder/'import-receipt.json').read_text())
 shared_core_count=len(shared_core&set(receipt['question_ids']))
 assert receipt['status']=='published'and receipt['readback_exact_matches']==100
 assert receipt['sha256_csv']==hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest()
 row['status']='aktif'
 review=json.loads((folder/'review.json').read_text());review.update(import_status='published',readback_exact_matches=100)
 (folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
 (folder/'README.md').write_text(f"""# {row['materi']} — pengayaan kelas 4 SD

1. {SUBJECTS[row['mapel']]}; semester {row['semester']}, materi {row['nomor_materi']} pada [rancangan tahunan](../../../{row['mapel']}.md).
2. **100 soal aktif: 30 mudah, 30 sedang, 40 sulit.** Empat opsi, satu kunci dan pembahasan setiap soal.
3. [Baca soal dan pembahasan](SOAL-DAN-PEMBAHASAN.md), [CSV impor](impor.csv), [checksum](impor.csv.sha256).
4. [Review](review.json), [pemeriksaan isi/model](VERIFIKASI.json), [asal butir](ASAL-BUTIR.json), [bukti impor](import-receipt.json).
5. {receipt['new']} soal baru dan {receipt['reused']} soal bersama Fase B; ID dan versi sumber dipertahankan. Gambar bila digunakan ada di folder gambar dan tampil di naskah baca.
6. [Riset dan batas asesmen](../RESEARCH.md). Rancangan pengayaan editorial, dengan tingkat sulit belum dikalibrasi empiris pada peserta.
7. {shared_core_count} ID pada materi ini juga dipakai IPAS inti kelas 4; [audit cakupan bersama](../../AUDIT-TAHAP-4.json). ID yang sama dihitung sekali dalam total soal unik.
""")
tmp=progress.with_suffix('.csv.stage4.tmp')
with tmp.open('w',encoding='utf-8',newline='')as f:
 writer=csv.DictWriter(f,fieldnames=headers);writer.writeheader();writer.writerows(rows)
assert progress.read_bytes()==before,'Concurrent progress change: reread before applying.'
os.replace(tmp,progress)

for subject,title in SUBJECTS.items():
 entries=[];new_checks={};source_checks={}
 lines=[f'# {title} — kelas 4 SD','',
  '1. **8 materi / 800 soal aktif.** Setiap materi 30 mudah, 30 sedang, 40 sulit.',
  '2. [Riset](RESEARCH.md), [pemeriksaan model dan batas](VERIFIKASI-INDEPENDEN.json), [audit impor](AUDIT-IMPOR.json).','',
  '## Materi dan berkas','']
 for row in [r for r in selected if r['mapel']==subject]:
  folder=ROOT/row['folder'];receipt=json.loads((folder/'import-receipt.json').read_text())
  verification=json.loads((folder/'VERIFIKASI.json').read_text())
  for check in verification['new_model_checks']:new_checks[(check['file'],check['line'])]=check
  for check in verification['source_verifiers']:source_checks[check['folder']]=check
  entries.append({'material':row['materi'],'semester':row['semester'],'questions':100,'exact_database_matches':100,'new':receipt['new'],'shared_phase_b':receipt['reused'],'shared_with_core':len(shared_core&set(receipt['question_ids'])),'question_ids':receipt['question_ids'],'sha256_csv':receipt['sha256_csv']})
  lines.append(f"{row['nomor_materi']}. **{row['materi']}** — semester {row['semester']}; [naskah, kunci, pembahasan]({folder.name}/SOAL-DAN-PEMBAHASAN.md), [CSV]({folder.name}/impor.csv), [review]({folder.name}/README.md).")
 ids=[i for e in entries for i in e['question_ids']];assert len(ids)==len(set(ids))==800
 new=sum(e['new']for e in entries);shared=sum(e['shared_phase_b']for e in entries)
 lines+=['',f'1. Asal: **{new} soal baru / {shared} soal bersama Fase B**. ID dan versi butir bersama tetap sama dengan cakupan kelas 4 ditambahkan.',
  f"2. Dari 800 soal mapel ini, {sum(e['shared_with_core']for e in entries)} ID juga dipakai IPAS inti kelas 4; tidak dihitung dua kali dalam total soal unik.",
  '3. Pengayaan mengikuti rancangan Project Pintar. Pembagian semester dan tingkat kesulitan merupakan keputusan editorial; asesmen praktik tetap diperlukan sesuai materi.']
 (BASE/subject/'README.md').write_text('\n'.join(lines)+'\n')
 (BASE/subject/'AUDIT-IMPOR.json').write_text(json.dumps({'date':'2026-11-18','status':'complete','active_materials':8,'verified_questions':800,'new':new,'shared_phase_b':shared,'errors':[],'materials':entries},ensure_ascii=False,indent=2)+'\n')
 (BASE/subject/'VERIFIKASI-INDEPENDEN.json').write_text(json.dumps({'date':'2026-11-18','status':'passed','new_model_checks':len(new_checks),'checks':list(new_checks.values()),'source_verifiers':list(source_checks.values()),'limits':model['limits']},ensure_ascii=False,indent=2)+'\n')

links=', '.join(f'[{title}]({s}/README.md)'for s,title in SUBJECTS.items())
(BASE/'README.md').write_text(f"""# Bank soal pengayaan kelas 4 SD

1. **Selesai, diimpor dan aktif: lima mapel / 40 materi / 4.000 soal.**
2. {links}.
3. Tiap mapel delapan materi / 800 soal. Tiap materi **30 mudah, 30 sedang, 40 sulit** dengan empat opsi, kunci dan pembahasan.
4. Paket materi berisi naskah baca, CSV/checksum, gambar bila digunakan, review, asal butir dan bukti impor.
5. **1.080 soal baru / 2.920 soal bersama Fase B**, memakai ID serta versi sumber yang sama. Tidak ada ID berulang di antara 40 materi pengayaan. Sebanyak **432 ID juga dipakai di IPAS inti**; dihitung sekali dalam total unik, tanpa membuat entri salinan.
6. [Rincian tahap dan rekomendasi](TAHAP-4.md), [audit akhir](AUDIT-TAHAP-4.json), [acuan riset](CATATAN-ACUAN.md), [pemeriksaan sebelum impor](PREFLIGHT.json).
7. Total kelas 4 setelah tahap 1–4: **14 mapel / 112 materi / 11.200 cakupan soal aktif**, setara **10.768 soal unik**. [Bank inti](../../../kelas-04-sd/bank-soal/README.md).
8. Paket ini pengayaan editorial Project Pintar; tingkat sulit belum dikalibrasi empiris, dan tidak diklaim mencakup keseluruhan kisi-kisi OSN nasional.
""")
(BASE/'TAHAP-4.md').write_text(f"""# Bank soal kelas 4 — urutan 4

1. **Selesai dan aktif: 40 materi / 4.000 soal**, pada {links}. Masing-masing mapel delapan materi dan 800 soal.
2. Setiap materi 30 mudah, 30 sedang, 40 sulit; soal, empat opsi, satu kunci serta pembahasan tersimpan dalam naskah baca dan CSV. Gambar disertakan bila digunakan.
3. Ada **1.080 soal baru dan 2.920 soal bersama Fase B**. Logika 190/610, Informatika 130/670, Koding/KA 230/570, IPA 400/400, IPS 130/670. Butir bersama mempertahankan ID dan versi isi; tidak diklon menjadi entri baru.
4. Pemeriksaan struktur dilakukan terhadap 4.000 soal. Sebanyak **160 pemeriksaan model baru** menguji antara lain kombinasi, irisan, rata-rata, skala, jalur, alur program dan neraca air. Empat skrip pemeriksa sumber yang tersedia dijalankan ulang; kurasi sebelumnya dipertahankan pada sumber yang tidak berubah. Lihat VERIFIKASI-INDEPENDEN.json pada tiap mapel serta VERIFIKASI.json tiap materi.
5. Gambar: **{audit['media']['distinct_stored_images']} gambar berbeda**, termasuk delapan diagram baru, dengan {audit['media']['question_image_references']} pemakaian. Gambar dibuka untuk diperiksa keterbacaannya, lalu hash dan piksel tersimpan dicocokkan dengan lampiran.
6. [Audit akhir](AUDIT-TAHAP-4.json): **4.000/4.000 soal cocok** dengan bank aktif, termasuk prompt, opsi berurutan, kunci, pembahasan, kesulitan, cakupan serta media. Sebanyak 432 ID berbagi cakupan dengan IPAS inti; pengayaan menambah 3.568 soal unik untuk kelas 4. Seluruh 7.200 soal inti kelas 4 dan 11.200 soal kelas 3 tetap sama isinya.
7. Riset dan batas asesmen dicatat di [acuan](CATATAN-ACUAN.md) dan RESEARCH.md setiap mapel. Rancangan pengayaan mengikuti Project Pintar dengan CP sebagai rujukan fase. Label kesulitan belum dikalibrasi empiris, dan paket tidak diklaim mencakup seluruh silabus OSN 2026. [Daftar ID bersama IPAS](AUDIT-TAHAP-4.json) disertakan agar hitungan tidak menggandakan butir.
8. Total kelas 4 setelah tahap 1–4: **14 mapel / 112 materi / 11.200 cakupan soal aktif**, setara **10.768 soal unik**. Seni Teater tetap dilewati sesuai instruksi.

## Rekomendasi berikutnya

1. **Lanjut kelas 5 SD, mulai Matematika, Bahasa Indonesia dan IPAS**, masing-masing delapan materi sesuai rancangan tahunan. Daftar progres masih menandai materi kelas 5 belum dibuat.
2. Tinjau terhadap CP Fase C sebelum penulisan karena kelas 5 memasuki fase berikutnya. Rancangan Matematika memuat bilangan/operasi, KPK, FPB, pecahan, desimal/persen, geometri dan data. Hindari meneruskan soal Fase B tanpa pemeriksaan tuntutan materi.
3. Setelah tiga mapel prioritas: Bahasa Inggris, Pendidikan Pancasila, PJOK; lalu Musik, Rupa, Tari; kemudian pengayaan serta Koding/KA pilihan berdasarkan cakupan yang sesuai. Tetap lewati agama, muatan lokal dan teater sesuai arahan sebelumnya.
4. Sambil menambah cakupan, gunakan laporan soal dan hasil latihan nyata untuk koreksi terarah serta peninjauan tingkat kesulitan.
""")

def append_section(path,snippet):
 marker='<!-- sd4-stage4-20261118 -->';end='<!-- /sd4-stage4-20261118 -->'
 before=path.read_text();text=before
 block=marker+'\n'+snippet+'\n'+end
 if marker in text:
  assert end in text;text=text[:text.index(marker)]+block+text[text.index(end)+len(end):]
 else:text=text.rstrip()+'\n\n'+block+'\n'
 assert path.read_text()==before,'Concurrent documentation change.'
 path.write_text(text)
append_section(ROOT/'docs/kurikulum/kelas-04-sd/bank-soal/README.md',
 '## Urutan 4 — selesai 18 November 2026\n\n1. Lima mapel pengayaan selesai dan aktif: **40 materi / 4.000 soal**. [Paket pengayaan](../../pengayaan-sd/kelas-04-sd/bank-soal/TAHAP-4.md), [audit](../../pengayaan-sd/kelas-04-sd/bank-soal/AUDIT-TAHAP-4.json).\n2. Total kelas 4: **14 mapel / 112 materi / 11.200 cakupan soal aktif**, setara **10.768 soal unik**.\n3. Rekomendasi selanjutnya kelas 5: Matematika, Bahasa Indonesia dan IPAS, dengan riset serta penyesuaian CP Fase C sebelum penulisan.')
append_section(ROOT/'docs/kurikulum/bank-soal-progres.md',
 '## Pembaruan 18 November 2026 — urutan 4 kelas 4\n\n1. Pengayaan Logika, Informatika, Koding/KA, IPA dan IPS kelas 4 selesai dan aktif: **40 materi / 4.000 soal**, setiap materi 30 mudah, 30 sedang, 40 sulit.\n2. Ada 1.080 soal baru dan 2.920 soal bersama Fase B dengan ID/versi yang dipertahankan. [Paket dan rekomendasi](pengayaan-sd/kelas-04-sd/bank-soal/TAHAP-4.md), [audit](pengayaan-sd/kelas-04-sd/bank-soal/AUDIT-TAHAP-4.json).\n3. Total kelas 4 sekarang **14 mapel / 112 materi / 11.200 cakupan soal aktif**, setara **10.768 soal unik**; Seni Teater tetap dilewati.\n4. Berikutnya kelas 5, diawali Matematika, Bahasa Indonesia dan IPAS sesuai CP Fase C. Agama, muatan lokal dan teater tetap dilewati sesuai instruksi.')
print('Updated only 40 Grade4 enrichment progress rows and stage-four catalogs.')
