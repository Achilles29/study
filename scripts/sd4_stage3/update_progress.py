"""Update only Grade4 arts progress and append stage-three documents."""
from pathlib import Path
import csv,json,hashlib,os
ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'docs/kurikulum/kelas-04-sd/bank-soal'
SUBJECTS={'seni-musik':'Seni Musik','seni-rupa':'Seni Rupa','seni-tari':'Seni Tari'}
progress=ROOT/'docs/kurikulum/bank-soal-progres.csv'
progress_before=progress.read_bytes()
with progress.open(encoding='utf-8-sig',newline='')as f:
 reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
selected=[r for r in rows if r['kelas']=='kelas-04-sd'and r['mapel']in SUBJECTS]
assert len(selected)==24
for row in selected:
 p=ROOT/row['folder'];r=json.loads((p/'import-receipt.json').read_text())
 assert r['status']=='published'and r['readback_exact_matches']==100
 assert r['sha256_csv']==hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest()
 row['status']='aktif'
 rv=json.loads((p/'review.json').read_text());rv.update(import_status='published',readback_exact_matches=100)
 (p/'review.json').write_text(json.dumps(rv,ensure_ascii=False,indent=2)+'\n')
 (p/'README.md').write_text(f"# {row['materi']} — kelas 4 SD\n\n1. {SUBJECTS[row['mapel']]}, semester {row['semester']}; materi {row['nomor_materi']} pada [rancangan tahunan](../../../{row['mapel']}.md).\n2. **100 soal aktif: 30 mudah, 30 sedang, 40 sulit.**\n3. [Baca soal, opsi, kunci dan pembahasan](SOAL-DAN-PEMBAHASAN.md).\n4. [CSV impor](impor.csv), [checksum](impor.csv.sha256), [review](review.json), [bukti impor](import-receipt.json), [asal butir](ASAL-BUTIR.json).\n5. {r['new']} soal baru dan {r['reused']} soal bersama Fase B; ID sumber dipertahankan. Gambar yang dipakai tersimpan di folder gambar dan ditampilkan pada naskah baca.\n6. [Riset dan batas asesmen](../RESEARCH.md), [pemeriksaan model](../VERIFIKASI-INDEPENDEN.json).\n")
tmp=progress.with_suffix('.csv.stage3.tmp')
with tmp.open('w',encoding='utf-8',newline='')as f:
 writer=csv.DictWriter(f,fieldnames=headers);writer.writeheader();writer.writerows(rows)
assert progress.read_bytes()==progress_before,'Progress changed concurrently; reread before applying'
os.replace(tmp,progress)

for subject,title in SUBJECTS.items():
 lines=[f'# {title} kelas 4 SD','', '1. **8 materi / 800 soal aktif**, setiap materi 30 mudah, 30 sedang, 40 sulit.','2. [Riset dan batas asesmen](RESEARCH.md), [verifikasi model](VERIFIKASI-INDEPENDEN.json), [audit impor](AUDIT-IMPOR.json).','', '## Materi dan berkas','']
 entries=[];ids=[]
 for row in [r for r in selected if r['mapel']==subject]:
  p=ROOT/row['folder'];rc=json.loads((p/'import-receipt.json').read_text());ids+=rc['question_ids']
  entries.append({'material':row['materi'],'semester':row['semester'],'rows':100,'readback_exact_matches':100,'new':rc['new'],'shared':rc['reused'],'question_ids':rc['question_ids'],'sha256_csv':rc['sha256_csv']})
  lines.append(f"{row['nomor_materi']}. **{row['materi']}** — semester {row['semester']}; [naskah, kunci, pembahasan]({p.name}/SOAL-DAN-PEMBAHASAN.md), [CSV]({p.name}/impor.csv), [asal butir]({p.name}/ASAL-BUTIR.json).")
 assert len(ids)==len(set(ids))==800
 new=sum(e['new']for e in entries);shared=sum(e['shared']for e in entries)
 lines+=['',f'1. Asal: **{new} soal baru / {shared} soal bersama Fase B**. Butir bersama memakai ID yang sama dengan tambahan cakupan kelas 4.','2. Penilaian praktik dan portofolio tetap diperlukan; paket pilihan ganda ini untuk pemahaman dan penalaran. Label kesulitan belum dikalibrasi empiris.']
 (BASE/subject/'README.md').write_text('\n'.join(lines)+'\n')
 audit={'date':'2026-11-18','subject':subject,'status':'complete','active_materials':8,'verified_questions':800,'new':new,'shared_phase_b':shared,'errors':[],'materials':entries}
 (BASE/subject/'AUDIT-IMPOR.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')

audit=json.loads((BASE/'AUDIT-TAHAP-3.json').read_text());assert audit['status']=='complete'
(BASE/'TAHAP-3.md').write_text('''# Bank soal kelas 4 — urutan 3

1. **Selesai, diimpor dan aktif: 24 materi / 2.400 soal.** [Seni Musik](seni-musik/README.md), [Seni Rupa](seni-rupa/README.md), [Seni Tari](seni-tari/README.md) masing-masing 8 materi dan 800 soal.
2. Setiap materi: **30 mudah, 30 sedang, 40 sulit**, empat opsi, satu kunci, serta pembahasan. Folder materi berisi CSV/checksum, naskah baca, gambar bila digunakan, review, asal butir dan bukti impor.
3. **730 soal baru / 1.670 soal bersama Fase B**. Musik 300/500, Rupa 230/570, Tari 200/600. Butir bersama mempertahankan ID serta versi isi; bukan salinan entri baru.
4. [Audit akhir](AUDIT-TAHAP-3.json): 2.400/2.400 cocok dengan bank, tanpa ID berulang antarmateri atau dengan 4.800 soal tahap 1/2. Isi tahap sebelumnya serta 11.200 soal kelas 3 tetap sama dalam pemeriksaan akhir.
5. Media: 34 gambar berbeda, termasuk tujuh diagram baru, dipakai pada 59 soal. Gambar dibuka dan hash/piksel penyimpanan dibandingkan dengan sumber.
6. Pemeriksaan: struktur seluruh 2.400 soal, 116 model baru yang terikat pada soal/kunci, dan 18 skrip pemeriksa materi sumber dijalankan ulang. [Musik](seni-musik/VERIFIKASI-INDEPENDEN.json), [Rupa](seni-rupa/VERIFIKASI-INDEPENDEN.json), [Tari](seni-tari/VERIFIKASI-INDEPENDEN.json).
7. Riset menggunakan panduan resmi 2025 dan rancangan per kelas Project Pintar. Lihat RESEARCH.md tiap mapel. Soal pengetahuan/penalaran tidak menggantikan unjuk kerja serta portofolio; label sulit belum dikalibrasi empiris dan bukan klaim silabus olimpiade seni nasional.
8. Total kelas 4 setelah tahap 1–3: **72 materi / 7.200 soal unik aktif**, mencakup sembilan mapel.

## Rekomendasi berikutnya

1. Lanjut **urutan 4: pengayaan kelas 4**, yaitu IPA/Sains, IPS, Informatika, Logika Berpikir Kritis, serta Koding dan Kecerdasan Artifisial, mengikuti folder pengayaan dan progres yang tersedia.
2. Dahulukan Logika Berpikir Kritis dan Informatika, kemudian Koding/KA; materi IPA/IPS pengayaan ditinjau terhadap IPAS agar menambah kedalaman, bukan sekadar mengulang bank inti.
3. Sebelum mengejar kelas berikutnya, gunakan laporan soal pengguna untuk perbaikan terarah dan kumpulkan bukti hasil latihan agar penentuan tingkat kesulitan dapat ditinjau berdasarkan pemakaian.
''')

def replace_section(path,marker,end,snippet):
 text=path.read_text()
 if marker in text:
  assert end in text;text=text[:text.index(marker)]+snippet+text[text.index(end)+len(end):]
 else:text=text.rstrip()+'\n\n'+snippet+'\n'
 path.write_text(text)
marker='<!-- sd4-stage3-20261118 -->';end='<!-- /sd4-stage3-20261118 -->'
root_section=marker+'\n## Urutan 3 — selesai 18 November 2026\n\n1. Seni Musik, Seni Rupa dan Seni Tari: **24 materi / 2.400 soal aktif**. [Paket, acuan dan pemeriksaan](TAHAP-3.md), [audit akhir](AUDIT-TAHAP-3.json).\n2. Total kelas 4 saat ini **72 materi / 7.200 soal unik aktif** pada sembilan mapel.\n3. [Seni Musik](seni-musik/README.md), [Seni Rupa](seni-rupa/README.md), [Seni Tari](seni-tari/README.md).\n4. Berikutnya: pengayaan kelas 4, dengan pencocokan terhadap IPAS agar cakupannya bertambah.\n'+end
replace_section(BASE/'README.md',marker,end,root_section)
global_section=marker+'\n## Pembaruan 18 November 2026 — urutan 3 kelas 4\n\n1. **Seni Musik, Seni Rupa dan Seni Tari selesai dan aktif**: masing-masing 8 materi / 800 soal, total 2.400. Setiap materi 30 mudah, 30 sedang, 40 sulit.\n2. Paket terdiri atas 730 soal baru dan 1.670 soal bersama Fase B dengan ID yang dipertahankan. [Berkas dan rincian](kelas-04-sd/bank-soal/TAHAP-3.md), [audit bank](kelas-04-sd/bank-soal/AUDIT-TAHAP-3.json).\n3. Kelas 4 sekarang **72 materi / 7.200 soal unik aktif** pada sembilan mapel. Seni Teater tetap dilewati.\n4. Prioritas berikutnya pengayaan kelas 4: Logika Berpikir Kritis dan Informatika, Koding/KA, kemudian pendalaman IPA/IPS yang dicocokkan dengan IPAS.\n'+end
replace_section(ROOT/'docs/kurikulum/bank-soal-progres.md',marker,end,global_section)
print('Updated only 24 Grade4 arts progress rows; catalogs, receipts and stage-three summary saved.')
