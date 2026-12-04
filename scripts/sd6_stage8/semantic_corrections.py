from pathlib import Path
assert not any((Path(__file__).resolve().parents[2]/'docs/kurikulum/pengayaan-sd/kelas-06-sd/bank-soal/pengayaan-sosial-olimpiade-ips').glob('*/import-receipt.json')), 'Published authoring is frozen'
import json
HERE=Path(__file__).resolve().parent
changes=[]
def edit(file,fragment,line):
 p=HERE/file;ss=p.read_text().splitlines();idx=[i for i,s in enumerate(ss)if fragment in s];assert len(idx)==1,(file,fragment)
 i=idx[0];assert len(line.split('|'))==7;changes.append({'file':file,'before':ss[i],'after':line});ss[i]=line;p.write_text('\n'.join(ss)+'\n')
f='pengayaan-sosial-olimpiade-ips-02-dasar.txt'
edit(f,'Warga yang tidak hadir rapat','e|Mengapa warga yang tidak hadir rapat tetap perlu dijangkau saat mendata kebutuhan?|ketidakhadiran belum membuktikan tidak ada kebutuhan|semua yang tidak hadir pasti menolak layanan|hanya peserta rapat yang termasuk warga|kebutuhan ditentukan jumlah kursi rapat|Ketidakhadiran dapat berkaitan jadwal, akses atau pilihan. Penyebabnya perlu ditelaah tanpa menganggap kebutuhan mereka nihil.')
edit(f,'Jika daftar rumah menyebut kosong','m|Sebuah daftar hanya memeriksa satu rumah dan mencatatnya kosong. Mengapa kesimpulan “seluruh wilayah tidak berpenduduk” belum didukung?|cakupan satu rumah tidak mewakili seluruh wilayah|rumah kosong pasti berisi empat orang|setiap daftar selalu palsu|nama rumah menentukan jumlah warga|Catatan satu rumah tidak menjelaskan keadaan semua rumah lain. Periksa cakupan sebelum membuat klaim menyeluruh.')
p=HERE/f;p.write_text(p.read_text().replace('Dua desa berpenduduk 100 dan 300 mempunyai satu layanan masing-masing.','Desa P berpenduduk 100 dan Q 300. Keduanya mempunyai satu layanan masing-masing.').replace('2 kmsebagai','2 km sebagai'))
f='pengayaan-sosial-olimpiade-ips-07-dasar.txt'
edit(f,'Empat belas pendukung dari 20','m|Empat belas dari 20 responden mendukung program. Mengapa belum boleh menyatakan pasti 70 dari seluruh 100 warga mendukung?|80 jawaban lain belum diketahui|semua 20 pasti bukan warga|sampel tidak pernah berguna|persentase selalu nol|14/20=70% pada responden. Mengubahnya menjadi tepat 70 dari seluruh 100 warga memerlukan asumsi keterwakilan yang belum diberikan; 80 warga lain belum diketahui jawabannya.')
edit(f,'Dua kategori boleh dijumlah','e|Dua kelompok dapat memuat orang yang sama. Bagaimana memperoleh jumlah orang unik gabungannya?|jumlah kedua kelompok dikurangi irisan|jumlahkan keduanya tanpa memeriksa irisan|pakai kelompok dengan nama lebih panjang|anggap semua anggota kedua kelompok berbeda|Orang yang berada pada irisan muncul pada dua daftar. Kurangi satu kali agar tiap orang dihitung sekali.')
edit(f,'Pertanyaan meminta “murah dan cepat”','e|Survei bertanya “murah dan cepat” dengan satu pilihan ya/tidak. Apa kelemahannya bagi warga yang menilai murah tetapi lambat?|satu jawaban menyembunyikan perbedaan dua aspek|jumlah kata tidak dapat dihitung|pertanyaan tidak menyebut biaya|waktu layanan pasti sama dengan biaya|Biaya dan waktu dapat dinilai berbeda. Pisahkan pertanyaan agar jawaban dapat menunjukkan aspek mana yang perlu diperbaiki.')
f='pengayaan-sosial-olimpiade-ips-04-dasar.txt';p=HERE/f;p.write_text(p.read_text().replace('|sesuai tujuan serta akses pemahaman|','|dipakai bersama sesuai tujuan dan pemahaman|').replace('Jumlah pengunjung naik dari 40 ke 60.','Jumlah kunjungan naik dari 40 ke 60.'))
f='pengayaan-sosial-olimpiade-ips-08.txt';p=HERE/f;p.write_text(p.read_text().replace('daripada rencana Y','daripada rencana X'))
(HERE/'SEMANTIC-CORRECTIONS.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('Rewritten ambiguous stems:',len(changes))
