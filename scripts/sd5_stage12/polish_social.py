"""Editorial refinements before freezing the import packages."""
from pathlib import Path
HERE=Path(__file__).resolve().parent
CHANGES={
1:{'besar tulisan nama pulau':'arah utara sebagai satu-satunya data layanan','urutan pulau dalam daftar abjad':'jumlah pulau tanpa titik pelabuhan','hanya warna kemasan':'hanya harga yang sudah dihitung tanpa ketersediaan','besar tulisan nama layanan':'kapasitas saja tanpa jadwal keberangkatan','hanya panjang nama gudang':'jumlah pelabuhan di pulau asal saja','apakah huruf A lebih dahulu daripada B':'apakah jalan awal sudah pernah dilalui tanpa mengecek jalan akhir','warna simbol pantai':'harga kapal tanpa akses darat','warna laut pada satu cetakan':'letak relatif tanpa data layanan'},
2:{'warna papan desa saja':'hanya jarak terdekat masing-masing rumah ke laut','nama desa yang lebih pendek':'jumlah perahu saja sebagai ukuran seluruh pekerjaan','jumlah huruf kata pesisir':'satu foto pantai tanpa catatan kegiatan'},
3:{'besar tulisan kartu museum':'bentuk etalase sebagai penentu bekas alat','menentukan umur dari urutan abjad':'menentukan umur pasti hanya dari nomor koleksi','kesamaan warna label saja':'kedekatan tempat penyimpanan museum saja','apakah nama museum sama panjang?':'apakah kemiripan bentuk saja sudah cukup menetapkan asal?','warna papan penjelasan':'kedekatan etalase tanpa konteks asal','peramal hasil pertandingan':'ahli meteorologi yang mengkaji cuaca','penentu semua harga barang':'akuntan yang mencatat transaksi usaha','penyusun jadwal pelayaran saja':'operator yang mengatur jadwal pelayaran'},
5:{'nama daerah yang paling pendek':'jumlah tempat singgah tanpa lama tinggal','jumlah huruf nama desa':'jumlah pemain saat ini tanpa konteks aturan','warna sampul buku saja':'tanggal unggah satu foto sebagai bukti seluruh versi'},
6:{'jumlah huruf nama toko':'jumlah perantara tanpa durasi tiap tahap','jumlah tulisan pakai ulang':'jumlah kotak awal tanpa biaya pengembalian'},
8:{'nama lebih panjang berarti tenaga lebih banyak':'setiap nama terdaftar pasti hadir pada semua jadwal','jumlah huruf nama taman':'jumlah usul yang ditulis tanpa menguji dampak','warna logo usaha':'jarak satu usaha saja tanpa aliran dan waktu'}
}
for n,changes in CHANGES.items():
 for p in HERE.glob(f'social-{n:02}*.txt'):
  s=p.read_text()
  for a,b in changes.items():s=s.replace(a,b)
  p.write_text(s)
