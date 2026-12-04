from core import *
from collections import Counter
import os
BASE=ROOT/'docs/kurikulum/kelas-08-smp/bank-soal';ENR=ROOT/'docs/kurikulum/pengayaan-smp/kelas-08-smp/bank-soal'
audit=json.loads((BASE/'AUDIT-SISA-19.json').read_text());assert audit['status']=='complete'and audit['exact_database_content_matches']==15200

def link(p,q,label):return f'[{label}]({os.path.relpath(q,p)})'
def write(p,s):p.write_text(s.rstrip()+'\n')
def append(p,marker,text):
 old=p.read_text()if p.exists()else'';assert marker not in old,(p,'Already documented');p.parent.mkdir(parents=True,exist_ok=True);write(p,old+'\n\n<!-- '+marker+' -->\n\n'+text+'\n<!-- /'+marker+' -->')

for r in SCOPE:
 s,n=r['mapel'],int(r['nomor_materi']);p=destination(s,n);e=next(e for e in audit['materials']if e['subject']==s and e['number']==n);v=json.loads((p/'review.json').read_text())
 lines=[f"# {r['materi']} — kelas 8 SMP",'',f"1. Status: aktif; semester {r['semester']}. Jalur {'pengayaan aplikasi'if r['jalur']!='inti'else'mata pelajaran inti/pilihan sesuai kurikulum aplikasi'}.",'2. Jumlah: 100 soal; 30 mudah, 30 sedang, 40 sulit; empat pilihan, satu kunci, dan pembahasan.',f"3. Komposisi: {e['new']} soal baru; {e['shared']} soal prasyarat pakai ulang. Nomor, asal, ID, dan versi terdapat pada [asal butir](ASAL-BUTIR.json).",'4. [Baca soal, kunci, dan pembahasan](SOAL-DAN-PEMBAHASAN.md); [CSV impor](impor.csv); [checksum](impor.csv.sha256).','5. [Hasil kurasi](KURASI.json); [manifest peninjauan](review.json); [bukti impor serta baca balik](import-receipt.json).',f"6. Gambar: {len(v['sha256_images'])} lampiran. "+('[Buka folder gambar](gambar).'if v['sha256_images']else'Butir pada paket ini dapat dikerjakan tanpa lampiran gambar.'),'7. Kesulitan bersifat editorial; belum dikalibrasi peserta olimpiade. Kasus/testlet dan varian tidak dihitung sebagai ide independen. Prasyarat dapat berasal dari kelas lebih rendah.','8. Pilihan ganda melengkapi praktik dan penjelasan strategi. Gunakan laporan soal untuk koreksi berbasis ID bila ditemukan masalah.']
 write(p/'README.md','\n'.join(lines))
for s in SUBJECTS:
 rows=[r for r in SCOPE if r['mapel']==s];p=destination(s,1).parent;entries=[e for e in audit['materials']if e['subject']==s];new=sum(e['new']for e in entries);shared=sum(e['shared']for e in entries)
 lines=[f'# {s.replace("-"," ").title()} — bank soal kelas 8 SMP','',f'1. Delapan materi aktif, 800 soal: 240 mudah, 240 sedang, 320 sulit.',f'2. Komposisi: {new} soal baru dan {shared} soal prasyarat pakai ulang; ID/versi sumber tetap.','3. Tiap folder menyediakan CSV, kunci, pembahasan, lampiran bila digunakan, asal butir, kurasi, dan bukti impor.','4. Kesulitan belum dikalibrasi peserta olimpiade; sebagian soal adalah prasyarat. Kasus dan varian dicatat.','','## Materi','']
 for i,r in enumerate(rows,1):q=ROOT/r['folder'];e=next(e for e in entries if e['number']==int(r['nomor_materi']));lines.append(f"{i}. Semester {r['semester']}: "+link(p,q/'README.md',r['materi'])+f" — 100 aktif; {e['new']} baru, {e['shared']} pakai ulang.")
 if (p/'README.md').exists():append(p/'README.md','smp8-remaining-20261201', '\n'.join(lines))
 else:write(p/'README.md','\n'.join(lines))

research=json.loads((HERE/'RESEARCH.json').read_text());notes=['# Riset, asal, dan batas kurasi — sisa 19 program kelas 8','', '1. Selesai 152 materi / 15.200 soal aktif pada 1 Desember 2026.','2. Sebanyak 2.717 soal baru dan 12.483 ID prasyarat bersama; bukan 15.200 ide baru.','3. Paket baru menggunakan kasus, testlet dan varian. Pemakaian ulang sumber SD maupun SMP 7 dipertahankan secara terbuka.','4. Sebanyak 350 kandidat sumber diganti karena kecocokan topik kurang langsung; 640 kandidat Prakarya diganti kasus bahan, teknik, proses, keselamatan, dan uji fungsi.','5. Seluruh data baru dan sumber melalui pemeriksaan format, kunci-opsi, duplikasi persis, versi, hash, serta baca balik. Sebanyak 687 jawaban hitungan baru mempunyai pemeriksaan terpisah.','6. Peninjauan semantik sumber lama mencakup pemetaan dan sampel; tidak mengklaim membaca manual ulang semua 12.483 butir.','7. Label sulit belum dikalibrasi peserta olimpiade. Pilihan ganda tidak menggantikan praktik, performa, penjelasan strategi, atau proses kreatif.','8. Kalender/semester dan delapan materi mengikuti rancangan aplikasi; CP Fase D mencakup kelas 7–9. Lima pengayaan bukan mapel wajib nasional.','','## Rujukan yang diperiksa','']
for i,e in enumerate(research['sources'],1):notes.append(f"{i}. [{e['title']}]({e['url']}). {e['read_scope']}")
notes+=['','## Bukti pengerjaan','', '1. [Audit database](AUDIT-SISA-19.json).','2. [Verifikasi isi](VERIFIKASI-ISI-SISA-19.json).','3. [Verifikasi berkas](VERIFIKASI-BERKAS-SISA-19.json).','4. [Catatan sumber terstruktur](RESEARCH-SISA-19.json).']
write(BASE/'RESEARCH-SISA-19.md','\n'.join(notes));save(BASE/'RESEARCH-SISA-19.json',research)
header=f'''## Status terkini — kelas 8 selesai, 1 Desember 2026

1. Seluruh lingkup yang disetujui: **21 mapel/program, 168 materi, 16.800 soal aktif**. Teater, agama/kepercayaan, dan muatan lokal dilewati.
2. Tahap ini menuntaskan 19 mapel/program: 152 materi dan 15.200 soal. Matematika serta IPA dari tahap pertama tetap utuh.
3. Tahap ini berisi 2.717 soal baru dan 12.483 ID prasyarat bersama. Masing-masing materi 30 mudah, 30 sedang, 40 sulit; label sulit belum dikalibrasi peserta olimpiade.
4. Baca balik seluruh 15.200 soal cocok dengan berkas. Seluruh 64.041 soal lama tetap utuh; hanya cakupan kelas 8 yang ditambahkan untuk soal pakai ulang.
5. Gambar: {audit['images']['distinct']} gambar berbeda dan {audit['images']['references']} referensi; hash dan piksel diperiksa. Sebanyak 687 pemeriksaan jawaban hitungan baru lulus.
6. [Riset dan batas kurasi](RESEARCH-SISA-19.md), [audit database](AUDIT-SISA-19.json), [verifikasi isi](VERIFIKASI-ISI-SISA-19.json), [verifikasi berkas](VERIFIKASI-BERKAS-SISA-19.json).

### Program yang selesai pada tahap ini
'''
lines=[header,'']
for i,s in enumerate(SUBJECTS,1):lines.append(f'{i}. '+link(BASE,destination(s,1).parent/'README.md',s.replace('-',' ').title())+' — 8 materi / 800 aktif.')
append(BASE/'README.md','smp8-remaining-20261201','\n'.join(lines))
enrlines=['# Bank soal pengayaan kelas 8 SMP','', '1. Lima program aplikasi, 40 materi, 4.000 soal aktif. Ini pengayaan, bukan penambahan mapel wajib nasional.','2. Masing-masing materi memuat 30 mudah, 30 sedang, 40 sulit; kesulitan belum dikalibrasi kompetisi.','3. '+link(ENR,BASE/'AUDIT-SISA-19.json','Audit database')+'; '+link(ENR,BASE/'RESEARCH-SISA-19.md','riset dan batas kurasi')+'.','']
for i,s in enumerate([s for s in SUBJECTS if gradefolder(s).startswith('pengayaan')],1):enrlines.append(f'{i}. '+link(ENR,destination(s,1).parent/'README.md',s.replace('-',' ').title())+' — 800 aktif.')
if(ENR/'README.md').exists():append(ENR/'README.md','smp8-remaining-20261201','\n'.join(enrlines))
else:write(ENR/'README.md','\n'.join(enrlines))
for relative in ['docs/kurikulum/bank-soal-progres.md','docs/kurikulum/README.md']:
 p=ROOT/relative;rel=link(p.parent,BASE/'README.md','Katalog lengkap kelas 8');aud=link(p.parent,BASE/'AUDIT-SISA-19.json','audit database')
 append(p,'smp8-remaining-20261201',f'''## Kelas 8 SMP selesai — 1 Desember 2026

1. Lingkup disetujui 21 mapel/program: 168 materi, 16.800 soal aktif; seluruh materi berkomposisi 30 mudah, 30 sedang, 40 sulit.
2. Tahap lanjutan menyelesaikan 19 program / 152 materi / 15.200 soal: 2.717 baru dan 12.483 ID prasyarat bersama. Bukan seluruhnya soal atau ide baru; varian dan asal dicatat.
3. Seluruh 15.200 isi cocok saat baca balik; 64.041 soal lama tetap utuh. Sebanyak 687 pemeriksaan hitungan baru lulus.
4. Label sulit belum dikalibrasi peserta olimpiade. Praktik dan proses kreatif tetap membutuhkan asesmen pelengkap.
5. {rel}; {aud}. CSV progres diperbarui hanya untuk 152 materi tahap ini.
6. Saran berikut: audit mutu dan tingkat kesulitan dengan sampel pengguna/guru sebelum melanjutkan kelas 9. Teater, agama/kepercayaan, dan muatan lokal tetap dilewati.''')
print('Documented 152 materials, 19 programs, both tracks and progress')
