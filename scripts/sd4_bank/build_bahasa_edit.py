from package import ROOT,source,take,authored,export
old=source('docs/kurikulum/kelas-03-sd/bank-soal/bahasa-indonesia/08-merevisi-ejaan-dan-urutan-paragraf')
new=authored((ROOT/'scripts/sd4_bank/bahasa-presentasi.txt').read_text());assert len(new)==20
export('bahasa-indonesia',8,take(old,[24,24,32])+new,['80 butir ejaan, tanda baca, kalimat, rujukan, dan urutan paragraf dipilih dari bank Fase B.','20 butir baru melengkapi persiapan presentasi, keterbacaan tampilan, suara, pembagian peran, kesetiaan pada data, tanggapan, dan batas kesimpulan.','Perbedaan huruf kapital pada pilihan merupakan bagian kompetensi ejaan, sehingga audit opsi memakai pembandingan peka huruf besar-kecil.'])
