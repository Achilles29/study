from package import source,take,authored,export,ROOT
base='docs/kurikulum/kelas-03-sd/bank-soal/matematika/'
folders=['01-bilangan-cacah-sampai-10-000','02-operasi-bilangan-cacah','03-kelipatan-dan-faktor-awal','04-pecahan-satuan-dan-pecahan-senilai','05-pola-bilangan-dan-hubungan-operasi','06-pengukuran-panjang-massa-dan-waktu','07-bangun-datar-keliling-dan-luas-awal','08-data-tabel-dan-diagram-batang']
sets={i+1:source(base+name)for i,name in enumerate(folders)}
export('matematika',1,take(sets[1],[15,15,20])+take(sets[2],[15,15,20]),['Bilangan sampai 10.000: nilai tempat, susunan digit, rentang dan pembulatan.','Operasi campuran: urutan, relasi, masalah kontekstual; operasi inti dijaga dalam batas Fase B.','100 butir dipilih dari dua paket Fase B yang telah dikurasi; pemakaian ulang ID dicatat secara eksplisit.'])
primes=authored((ROOT/'scripts/sd4_bank/matematika-prima.txt').read_text());assert len(primes)==30
export('matematika',2,take(sets[3],[21,21,28])+primes,['70 soal faktor dan kelipatan dipilih dari paket Fase B terkurasi.','30 butir baru mengenalkan definisi prima dan bukan prima, faktor prima, penghitungan pasangan, serta kendala bilangan.','Bilangan prima adalah tambahan editorial pada rancangan kelas 4; definisi dan prasyarat disebut pada soal awal.'])
export('matematika',3,sets[4],['Pecahan satuan, penyebut sama, pecahan senilai, perbandingan dengan model, batas kesimpulan dan masalah bagian keseluruhan.','100 butir bersama Fase B; kelas 3 dan 4 mempunyai CP fase yang sama. Tidak ada salinan ID baru untuk isi identik.'])
export('matematika',5,sets[5],['Pola bilangan, hubungan operasi, kotak kosong, pola berulang, kendala lebih dari satu, penalaran beberapa kemungkinan.','100 butir Fase B terkurasi digunakan bersama melalui penambahan cakupan kelas.'])
units=authored((ROOT/'scripts/sd4_bank/matematika-ukuran.txt').read_text());assert len(units)==20
score=lambda x:sum(term in x['existing']['prompt'].lower()for term in['luas','keliling','petak','cm','meter'])
export('matematika',7,take(sets[7][1:],[24,24,32],prefer=score)+units,['80 butir dipilih dengan prioritas keliling, luas, petak satuan, dan ukuran, disertai prasyarat bentuk.','20 soal baru menambah hubungan meter-sentimeter, pagar berpintu, gabungan dan pemotongan bangun, optimasi sisi bilangan bulat serta sisa bahan.'])
export('matematika',8,sets[8],['Tabel, turus, diagram batang, perubahan data, skala, jumlah yang belum diketahui, dan batas kesimpulan.','100 butir Fase B terkurasi; data soal dan gambar dipertahankan dari versi database yang aktif.'])
