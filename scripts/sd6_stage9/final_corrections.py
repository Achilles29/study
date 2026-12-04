from pathlib import Path
import json
HERE=Path(__file__).resolve().parent
assert not any((HERE.parents[1]/'docs/kurikulum/pengayaan-sd/kelas-06-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar').glob('*/import-receipt.json')),'Published package frozen'
assert not(HERE/'EDITORIAL-FIXES.json').exists(),'Already applied'
fixes={'03-dasar':{11:'hasil belum setara pada semua syarat',25:'sepadan dengan penghematan berikutnya'},'04':{6:'akses luar gagal; lokal masih berfungsi',15:'perubahan setelah cadangan mungkin belum ikut'},'05-dasar':{24:'kecocokan dapat diperiksa',57:'asal hasil sulit ditelusuri'},'05':{17:'5 dari 7',40:'30 poin persentase',41:'masukan uji sebanding'},'06-dasar':{7:'meninjau hasil berdasarkan bukti',13:'pihak yang berpotensi terdampak',17:'ikut dinilai kebutuhannya'},'07':{20:'AI memberi ide judul; isi oleh tim'},'08':{45:'perbaiki hak akses dan keterbacaan, lalu uji'}}
records=[]
for suff,edits in fixes.items():
 p=HERE/f'koding-dan-kecerdasan-artifisial-pradasar-{suff}.txt';ss=p.read_text().splitlines()
 for num,ans in edits.items():
  v=ss[num-1].split('|');assert len(v)==7;records.append({'file':p.name,'line':num,'prompt':v[1],'before':v[2],'after':ans});v[2]=ans;assert len(set(v[2:6]))==4;ss[num-1]='|'.join(v)
 p.write_text('\n'.join(ss)+'\n')
(HERE/'EDITORIAL-FIXES.json').write_text(json.dumps({'date':'2026-11-27','corrections':records,'findings':['Pemeriksaan ulang sesudah peringkasan opsi menemukan tiga pemetaan revisi pada materi5yang meleset dari soal, satu pada dasar6serta satu frasa yang membalik dampak pada dasar5. Semua diperbaiki sebelum ekspor/impor.','Beberapa peringkasan lainnya diperjelas agar tidak mengubah syarat hasil, makna pengawasan atau kontribusi AI.','Spasi antara angka/satuan dan label kelompok dirapikan pada naskah baru saja.','Kasus tinjauan proyek membedakan kesalahan yang diketahui sesudah uji dari status yang tersedia saat penerapan.']},ensure_ascii=False,indent=2)+'\n')
print('Final answer/phrasing corrections',len(records))
