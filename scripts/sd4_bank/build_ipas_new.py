from package import ROOT,source,take,authored,export
from ipas_maps import national_map,hard_maps
import json,hashlib
science='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sains-olimpiade-ipa/'
social='docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/pengayaan-sosial-olimpiade-ips/'
new=authored((ROOT/'scripts/sd4_bank/ipas-tubuh-sehat.txt').read_text())
export('ipas',2,take(source(science+'02-pancaindra-dan-respons-tubuh'),[21,21,28])+new,['Sistem tubuh di rancangan ini dibatasi fungsi dan perawatan pancaindra, tanggapan, akses belajar serta kebiasaan sehat sesuai CP Fase B.','70 butir Fase B dipilih dari pengayaan pancaindra yang telah dikurasi; 30 butir baru menambah keselamatan, kebersihan, akses dan pembandingan bukti.','Soal tidak mengajarkan diagnosis atau pengobatan mandiri.'])
national=national_map();base=authored((ROOT/'scripts/sd4_bank/ipas-peta-dasar.txt').read_text())
for item in base:
 if national.name in item['prompt']:item['new_images']={national.name:national}
hard,model=hard_maps();assert len(base)==30 and len(hard)==20
p=export('ipas',6,take(source(social+'04-bentang-alam-dan-kehidupan-masyarakat'),[15,15,20])+base+hard,['50 butir bentang alam dan kaitan kehidupan masyarakat dipilih dari bank Fase B terkurasi.','50 butir baru melengkapi pulau utama, arah, legenda, cakupan peta, batas kabupaten/provinsi dalam contoh rekaan, serta perencanaan rute.','Peta ikhtisar pulau memakai data Natural Earth domain publik; peta jaringan jalan A–D secara tegas rekaan, bukan petunjuk perjalanan nyata.','20 sulit pada jaringan jalan diuji dengan pencarian lintasan minimum, penghitungan jalur, titik singgah wajib dan perubahan titik tertutup.'])
(p/'VERIFIKASI-PETA.json').write_text(json.dumps({'date':'2026-11-17','models':model,'national_map_source':'https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_110m_admin_0_countries.geojson','source_subset_sha256':hashlib.sha256((ROOT/'scripts/sd4_bank/indonesia-map-source.geojson').read_bytes()).hexdigest(),'license':'Public domain; https://www.naturalearthdata.com/about/terms-of-use/'},ensure_ascii=False,indent=2)+'\n')
old=take(source(social+'05-kebutuhan-uang-dan-pilihan-ekonomi'),[12,12,16])+take(source(social+'06-produksi-dan-perjalanan-barang'),[12,12,16]);new=authored((ROOT/'scripts/sd4_bank/ipas-sumber-daya.txt').read_text())
export('ipas',8,old+new,['40 butir kebutuhan dan pilihan ekonomi, 40 butir produksi/perjalanan barang, serta 20 butir baru sumber daya dan pemanfaatan yang bertanggung jawab.','Cakupan meliputi kebutuhan, keterbatasan sumber, penggunaan bahan kembali, data pemakaian, stok dan batas klaim keberhasilan.','Harga atau jumlah dalam soal adalah data contoh; tidak diklaim sebagai harga pasar nyata.'])
