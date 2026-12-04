from build import merged
from pathlib import Path
import json
HERE=Path(__file__).resolve().parent
EDITS='''bahasa-indonesia;3;73;jumlah formulir lama yang sudah disimpan tahun lalu.;jadwal kegiatan yang tidak memerlukan ruang itu.;urutan semua pemohon tanpa perkiraan waktu peninjauan.
bahasa-indonesia;4;65;lokasi awal bazar tanpa menanyakan jadwal terbaru.;pesan lama yang masih menyebut halaman sekolah.;jumlah pedagang sebelum genangan tanpa jadwal buka.
bahasa-indonesia;4;77;jumlah penerusan ulang tanpa menelusuri foto asal.;tanggal unggahan ulang tanpa memeriksa tanggal foto.;keterangan populer tanpa mencocokkan lokasi foto.
bahasa-indonesia;6;69;judul tema tanpa menyebut penerima balasan.;jumlah peserta tanpa jalur menghubungi pengurus.;nama sekolah saja tanpa kontak atau penanggung jawab.
bahasa-indonesia;6;99;tambahan jam yang sama tanpa tanggal kalender.;daftar peserta tanpa menentukan Jumat yang mana.;tujuan kegiatan saja tanpa identitas pengirim.
bahasa-indonesia;8;87;nama situs tanpa judul atau tahun data.;tahun presentasi sebagai pengganti tahun pengumpulan.;nama kelompok sebagai pengganti sumber diagram.
ipa;1;85;urutan angka tanpa waktu dan keadaan saat pengukuran.;rata-rata saja tanpa catatan dua nilai menyimpang.;kesimpulan dugaan tanpa data alat yang digunakan.
ipa;1;87;suhu akhir saja yang ditulis ulang lebih banyak.;nama alat tanpa keadaan awal dan lama pemanasan.;jumlah pembaca alat tanpa volume dan kondisi awal.
ipa;3;63;lokasi temuan saja tanpa karakter tubuh.;nama lokal saja tanpa pemeriksaan spesimen.;kemampuan bergerak saja tanpa membedakan penutup tubuh.
ipa;3;75;tempat ditemukan saja tanpa memeriksa ciri sel.;warna wadah sebagai pengganti struktur organisme.;besar sampel saja tanpa cara reproduksi atau struktur.
ipa;3;87;memastikan hanya kemampuan terbang yang sudah dicatat.;membandingkan warna kandang alih-alih ciri organisme.;memilih nama kelompok dari tempat ditemukannya saja.
ipa;4;69;total individu saja tanpa pemisahan jenis.;daftar nama jenis saja tanpa jumlah tiap jenis.;jumlah kunjungan saja tanpa identifikasi organisme.
ipa;4;77;kekeruhan saja tanpa suhu atau keadaan ikan.;jumlah ikan akhir saja tanpa kondisi air.;suhu satu lokasi saja tanpa data lain atau ulangan.
ipa;4;87;jumlah kunjungan saja tanpa mengikuti bunga hingga berbuah.;warna bunga saja tanpa pencatatan penyerbukan.;jumlah lebah di luar kebun tanpa hasil pada bunga.
ipa;4;100;satu foto setelah pembukaan tanpa data hujan.;limpasan setelah pembukaan tanpa kondisi sebelumnya.;catatan satu lokasi yang dipindah tanpa penanda waktu.
ipa;5;75;massa sisa saja tanpa menelusuri gas yang keluar.;volume wadah saja tanpa massa bahan.;lama reaksi saja tanpa massa awal atau akhir.
ipa;5;98;warna saja pada satu tahap pembekuan.;bentuk wadah saja tanpa keadaan komponennya.;lama pengadukan saja tanpa pemeriksaan zat.
ipa;8;69;beberapa foto tanpa tanggal yang dapat diurutkan.;satu foto bertanggal tanpa pengamatan lanjutan.;waktu terbit saja tanpa catatan bentuk yang terlihat.
ipa;8;80;suhu satu siang yang dianggap mewakili semua bulan.;hujan satu pekan tanpa catatan musim lain.;ingatan satu pengunjung tanpa pencatatan berkala.
ipa;8;90;panjang bayangan saja tanpa waktu dan kondisi.;waktu ukur saja tanpa tinggi tiang dan hasil.;satu nilai tertinggi tanpa catatan arah atau cuaca.
ipa;8;97;suhu satu kota pada satu hari tanpa pembanding panjang.;beberapa hari dingin yang dipilih tanpa seluruh deret.;pendapat warga tanpa data suhu yang dapat ditinjau.'''
files={};log=[]
for line in EDITS.splitlines():
 s,n,no,*wrong=line.split(';');assert len(wrong)==3
 q=merged(s,int(n))[int(no)-1];assert'existing'not in q;p=HERE.parents[1]/q['source']['authoring_file'];lines=files.setdefault(p,p.read_text().splitlines());i=q['source']['line']-1;parts=lines[i].split('|');assert parts[1]==q['prompt'].split('\n')[-1]and parts[2]==q['answer'];parts[3:6]=wrong;assert len(set(parts[2:6]))==4;lines[i]='|'.join(parts);log.append({'subject':s,'material':n,'number':no,'old':q['wrong'],'new':wrong,'reason':'Pengecoh menguji kelengkapan bukti dalam konteks, bukan benda yang tidak berkaitan.'})
for p,ls in files.items():p.write_text('\n'.join(ls)+'\n')
(HERE/'DISTRACTOR-EDITS.json').write_text(json.dumps(log,ensure_ascii=False,indent=2)+'\n');print('Contextual distractor edits:',len(log))
