"""Explicit Grade4 enrichment mapping, sharing curated PhaseB IDs without cloning."""
from pathlib import Path
import sys,re,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sd4_bank'))
from package import ROOT,source,take,authored,export
HERE=Path(__file__).resolve().parent
SOURCE=ROOT/'docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal'
L='logika-dan-berpikir-kritis';D='informatika-dan-literasi-digital';K='koding-dan-kecerdasan-artifisial-pradasar';I='pengayaan-sains-olimpiade-ipa';S='pengayaan-sosial-olimpiade-ips'
def old(subject,n):
 ps=list((SOURCE/subject).glob(f'{n:02d}-*'));assert len(ps)==1
 return source(str(ps[0].relative_to(ROOT)))
def portion(subject,n,counts,rest=False,prefer=None):
 all_items=old(subject,n);selected=take(all_items,counts,prefer)
 return [it for it in all_items if it not in selected]if rest else selected
def new(file):
 rows=authored((HERE/file).read_text())
 for i,it in enumerate(rows,1):it['source'].update(file='scripts/sd4_stage4/'+file,line=i)
 diagrams={
  'science-04.txt':('Bagan tertutup untuk soal ini memuat','jejaring-pq.png'),
  'science-07.txt':('Catatan kehilangan air','ulangan-air.png'),
  'science-08.txt':('Grafik A','skala-grafik.png'),
  'social-01.txt':('pusat ditutup.','peta-grid.png'),
  'social-07.txt':('P menghemat 10 dengan','rencana-sumber-daya.png'),
  'code-06.txt':('Model benar','uji-terang-redup.png'),
  'code-07.txt':('AI memberi dua hitungan','draf-hitungan.png'),
  'digital-06.txt':('Pesan tak dikenal meminta kata sandi','pesan-hadiah.png'),
 }
 if file in diagrams:
  needle,name=diagrams[file];matches=[it for it in rows if needle in it['prompt']]
  assert len(matches)==1,(file,needle,len(matches))
  it=matches[0];it['prompt']+='\n[GAMBAR: '+name+']';it['new_images']={name:str(HERE/'images'/name)}
 return rows
classification=lambda it:bool(re.search(r'label|kelompok|gambar|bentuk|kategori|bola|jenis|kartu',it['existing']['prompt'],re.I))
force=lambda it:not re.search(r'indra|aroma|rasa asam|informasi bunyi|informasi sentuhan',it['existing']['prompt'],re.I)
plans=[
 (L,1,lambda:old(L,1),'Argumen lengkap: klaim-alasan-bukti, relevansi serta batas kesimpulan.'),
 (L,2,lambda:portion(L,2,[21,21,28])+new('logic-02.txt'),'Klasifikasi sebagai model syarat, ditambah cukup/perlu, jika-maka, pembantah dan kombinasi aturan.'),
 (L,3,lambda:portion(L,3,[21,21,28])+new('logic-03.txt'),'Pola dan strategi: susunan, rute, dekomposisi, bekerja mundur, batas bawah dan kelengkapan.'),
 (L,4,lambda:portion(L,5,[21,21,28])+new('logic-04.txt'),'Membaca data ditambah skala, rata-rata awal, ukuran kelompok dan nilai yang tidak mewakili semua anggota.'),
 (L,5,lambda:new('logic-05.txt'),'Survei: populasi/sampel, cakupan, nonrespons, pertanyaan menggiring dan laporan terbatas.'),
 (L,6,lambda:old(L,6),'Sebab-akibat, penjelasan alternatif, pembanding, variabel pengganggu dan uji terarah.'),
 (L,7,lambda:old(L,7),'Perspektif, kepentingan pihak, keputusan berkriteria, kompromi dan konsekuensi.'),
 (L,8,lambda:old(L,8),'Informasi keliru, argumen relevan, generalisasi dan pemeriksaan dasar klaim.'),
 (D,1,lambda:old(D,1),'Komponen perangkat serta model aliran masukan/proses/simpan/keluaran.'),
 (D,2,lambda:old(D,2),'Berkas, folder, versi, salinan serta pemulihan berdasarkan keadaan tersimpan.'),
 (D,3,lambda:portion(D,3,[18,18,24])+portion(D,4,[12,12,16]),'60 pencarian strategis dan 40 pemeriksaan sumber; tujuan, bukti, konteks serta tanggal.'),
 (D,4,lambda:old(D,6),'Data/tabel/grafik: kategori, legenda, koreksi, cakupan, skala dan batas interpretasi.'),
 (D,5,lambda:old(D,5),'Jaringan/layanan, akses, penerima, izin, jalur serta jejak kiriman.'),
 (D,6,lambda:new('digital-06.txt'),'Keamanan akun dan rekayasa sosial melalui pesan rekaan; verifikasi independen dan pendampingan.'),
 (D,7,lambda:old(D,7),'Karya digital, tujuan pembaca, tata isi, sumber, izin, versi dan ekspor.'),
 (D,8,lambda:portion(D,8,[21,21,28])+new('digital-08.txt'),'Etika/privasi dengan pelengkap aksesibilitas: teks alternatif, legenda, kontras, urutan dan saluran informasi.'),
 (K,1,lambda:portion(K,1,[21,21,28])+new('code-01.txt'),'Dekomposisi ditambah abstraksi dan model yang mempertahankan informasi penting.'),
 (K,2,lambda:old(K,2),'Algoritma urutan, pengulangan, simbol dan pelacakan instruksi.'),
 (K,3,lambda:portion(K,3,[21,21,28])+new('code-03.txt'),'Kondisi gabungan ditambah peristiwa serta urutan respons yang didefinisikan.'),
 (K,4,lambda:portion(K,4,[18,18,24])+portion(K,5,[12,12,16]),'60 variabel/keadaan dan 40 pengujian/debug: perubahan nilai dan kasus uji.'),
 (K,5,lambda:portion(K,6,[21,21,28])+portion(K,7,[9,9,12],prefer=classification),'70 belajar dari contoh dan 30 pemeriksaan keluaran model, diprioritaskan pada kategori/gambar/label; fitur, contoh uji dan batas prediksi.'),
 (K,6,lambda:portion(K,6,[21,21,28],rest=True)+new('code-06.txt'),'30 butir data latihan/uji dan 70 pelengkap kualitas, label, keterwakilan serta bias model.'),
 (K,7,lambda:new('code-07.txt'),'AI generatif: pola, keluaran rekaan, pemeriksaan sumber, proses revisi serta peran manusia.'),
 (K,8,lambda:old(K,8),'Etika, izin, privasi, atribusi, penggunaan yang jujur dan dampak.'),
 (I,1,lambda:portion(I,1,[21,21,28])+new('science-01.txt'),'Pengukuran dan 30 pelengkap uji adil: variabel, ulangan, pembanding serta pelaporan.'),
 (I,2,lambda:portion(I,2,[18,18,24])+new('science-02.txt'),'60 pancaindra/respons dan 40 pelengkap organ/sistem tubuh; tanpa diagnosis.'),
 (I,3,lambda:portion(I,3,[21,21,28])+new('science-03.txt'),'Daur hidup/variasi dengan 30 pelengkap kecocokan ciri dan lingkungan; bukan perubahan sifat seketika karena keinginan.'),
 (I,4,lambda:new('science-04.txt'),'Produsen, konsumen, pengurai dan jejaring; arah energi eksplisit serta perubahan populasi bersyarat.'),
 (I,5,lambda:portion(I,7,[21,21,28],prefer=force)+new('science-05.txt'),'70 gaya/gerak/pengamatan dan 30 pelengkap gesekan, permukaan serta perubahan bentuk.'),
 (I,6,lambda:old(I,6),'Perubahan/perpindahan energi, cahaya, panas, bunyi dan pengujian perbandingan.'),
 (I,7,lambda:new('science-07.txt'),'Daur air, cuaca, tanah, ketersediaan air dan pembacaan catatan sumber daya.'),
 (I,8,lambda:portion(I,1,[21,21,28],rest=True)+new('science-08.txt'),'30 butir pengukuran/bukti dan 70 pelengkap grafik, penjelasan, hipotesis serta batas data.'),
 (S,1,lambda:portion(S,3,[21,21,28])+new('social-01.txt'),'Peta/grid/arah dengan 30 pelengkap skala, perkiraan jarak dan batas model peta.'),
 (S,2,lambda:old(S,4),'Bentang alam, cuaca dan pilihan kegiatan; menolak determinisme lingkungan tunggal.'),
 (S,3,lambda:old(S,7),'Keragaman budaya, pertemuan, konteks sumber dan interaksi tanpa stereotip.'),
 (S,4,lambda:old(S,2),'Sejarah lokal lewat sumber lisan, foto, catatan, tanggal serta perbandingan.'),
 (S,5,lambda:old(S,6),'Produksi/distribusi/konsumsi, perjalanan barang serta nilai tambah menurut konteks.'),
 (S,6,lambda:old(S,5),'Uang, harga, prioritas, anggaran dan pengelolaan berdasarkan data rekaan.'),
 (S,7,lambda:new('social-07.txt'),'Sumber daya, regenerasi, penggunaan, kepentingan warga, keadilan serta keberlanjutan bersyarat.'),
 (S,8,lambda:old(S,8),'Data sosial/wilayah: cakupan, perbandingan, skala, perubahan dan cerita yang seimbang.'),
]
if __name__=='__main__':
 for subject,n,make,note in plans:
  if len(sys.argv)>1 and subject!=sys.argv[1]:continue
  if len(sys.argv)>2 and n!=int(sys.argv[2]):continue
  p=export(subject,n,make(),[note,'Butir bersama mempertahankan ID/versi Fase B; butir baru dicatat terpisah. Kesulitan editorial belum diuji empiris.'])
  r=json.loads((p/'review.json').read_text());r['date']='2026-11-18';(p/'review.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
