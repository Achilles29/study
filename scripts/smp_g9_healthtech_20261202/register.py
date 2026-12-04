"""Register only this batch's published packets, preserving all other progress rows."""
from core import *
import os

progress=ROOT/'docs/kurikulum/bank-soal-progres.csv';original=progress.read_bytes()
with progress.open(encoding='utf-8-sig',newline='')as f:
 reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
scope={r['folder']:r for r in SCOPE}
scope.update({str(destination(r['mapel'],int(r['nomor_materi'])).relative_to(ROOT)):r for r in SCOPE});count=0
for r in rows:
 if r['folder']not in scope:continue
 p=destination(r['mapel'],int(r['nomor_materi']));receipt=p/'import-receipt.json'
 if not receipt.exists():continue
 rec=json.loads(receipt.read_text());assert rec['status']=='published'and rec['readback_exact_matches']==100 and rec['sha256_csv']==digest(p/'impor.csv')
 assert r['status']in['belum_dibuat','aktif'];r['status']='aktif';r['folder']=str(p.relative_to(ROOT));count+=1
 review=json.loads((p/'review.json').read_text())
 lines=[f"# {r['materi']} — kelas 9 SMP",'',
 '1. Status: aktif; 100 soal baru, 30 mudah, 30 sedang, dan 40 sulit.',
 f"2. Semester {r['semester']}; mengikuti materi rancangan satu tahun Project Pintar dengan acuan CP Fase D.",
 '3. [Soal, kunci, dan pembahasan](SOAL-DAN-PEMBAHASAN.md); [CSV impor](impor.csv); [checksum](impor.csv.sha256).',
 '4. [Asal butir](ASAL-BUTIR.json); [kurasi](KURASI.json); [bukti impor dan baca balik](import-receipt.json).',
 f"5. Gambar: {len(review['sha256_images'])} lampiran berbeda. "+('[Buka gambar](gambar).'if review['sha256_images']else'Paket ini berbasis teks.'),
 '6. Sebagian pertanyaan berbagi stimulus sebagai testlet. Setiap pertanyaan memiliki opsi, kunci, dan pembahasan sendiri.',
 '7. Tingkat sulit merupakan penilaian editorial; belum dikalibrasi peserta olimpiade. Pilihan ganda tidak menggantikan praktik, tulisan, dan presentasi.']
 (p/'README.md').write_text('\n'.join(lines)+'\n')
tmp=progress.with_suffix('.g9-healthtech.tmp')
with tmp.open('w',encoding='utf-8',newline='')as f:
 writer=csv.DictWriter(f,fieldnames=headers);writer.writeheader();writer.writerows(rows)
assert progress.read_bytes()==original,'Progress changed concurrently; retry registration against current file'
os.replace(tmp,progress)
print('Registered published packets:',count)
