"""Export only the explicitly mapped stage-three packages; published CSVs are frozen."""
from pathlib import Path
import sys,re,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sd4_bank'))
from package import ROOT,source,take,authored,export
HERE=Path(__file__).resolve().parent
SOURCE=ROOT/'docs/kurikulum/kelas-03-sd/bank-soal'

def old(subject,n):
 folders=list((SOURCE/subject).glob(f'{n:02d}-*'));assert len(folders)==1
 return source(str(folders[0].relative_to(ROOT)))

def new(file,images=None):
 items=authored((HERE/file).read_text())
 for i,it in enumerate(items,1):
  it['source'].update(file='scripts/sd4_stage3/'+file,line=i)
  for needle,name in (images or {}).items():
   if needle in it['prompt']:
    it['prompt']+='\n[GAMBAR: '+name+']'
    it.setdefault('new_images',{})[name]=str(HERE/'images'/name)
 return items

shared_notes=['Butir Fase B memakai ID, versi isi dan opsi terbit yang sama setelah pencocokan topik. Catatan asal setiap butir dapat ditelusuri; tidak mengklon bank kelas 3.','Pilihan ganda melatih pengetahuan dan penalaran; asesmen praktik/portofolio tetap diperlukan. Tingkat sulit belum dikalibrasi empiris dan bukan klaim silabus olimpiade seni resmi.']
plans=[
 ('seni-musik',1,lambda:old('seni-musik',2),'Notasi angka, legenda durasi/diam/tahan, pembacaan serta perubahan pola.'),
 ('seni-musik',2,lambda:new('music-02.txt',{'Pada grafik rancangan':'dinamika-tahap.png'}),'Tempo/dinamika, istilah dasar, aksen, waktu, pengujian kondisi dan penalaran beberapa syarat.'),
 ('seni-musik',3,lambda:old('seni-musik',3),'Ragam lagu Nusantara, konteks budaya, bahasa, makna, sumber dan batas interpretasi.'),
 ('seni-musik',4,lambda:take(old('seni-musik',4),[21,21,28])+take(old('seni-musik',5),[9,9,12]),'70 vokal serta 30 alat ritmis: suara nyaman, frasa, awal bunyi, pengendalian serta koordinasi alat.'),
 ('seni-musik',5,lambda:new('music-05.txt',{'Motif mana naik, tetap, lalu turun?':'motif-arah.png'}),'Kontur, pengulangan, variasi, durasi, awal nada, sambungan motif dan penalaran urutan. Pergeseran tempat diatonis tidak dinyatakan selalu sama interval semitonnya.'),
 ('seni-musik',6,lambda:old('seni-musik',7),'Pembagian peran ansambel, keseimbangan, susunan bagian, isyarat dan pengujian aransemen kelompok.'),
 ('seni-musik',7,lambda:new('music-07.txt'),'Persiapan, program, isyarat, keseimbangan, perpindahan, pemulihan dan tanggung jawab pertunjukan musik.'),
 ('seni-musik',8,lambda:old('seni-musik',8),'Apresiasi memakai bukti terdengar, tujuan karya, istilah musik, perbandingan dan batas kesimpulan.'),
 ('seni-rupa',1,lambda:take(old('seni-rupa',1),[21,21,28])+new('rupa-01-proporsi.txt',{'tinggi badan kendi 6 petak':'proporsi-kendi.png'}),'70 komposisi/fokus/unsur dan 30 proporsi. Model ukuran menyatakan dimensi yang dibandingkan, bukan aturan ukuran estetis universal.'),
 ('seni-rupa',2,lambda:old('seni-rupa',2),'Pengamatan objek, garis bentuk, detail, perbandingan sudut pandang dan keputusan teknik gambar.'),
 ('seni-rupa',3,lambda:old('seni-rupa',4),'Motif dan ragam hias dalam konteks sumber, identitas, pengembangan, pengulangan serta batas generalisasi budaya.'),
 ('seni-rupa',4,lambda:new('rupa-04-poster.txt',{'Sebuah bidang tinggi 12 petak':'poster-12.png'}),'Poster: ajakan, hierarki perhatian, gambar/teks, keterbacaan, kebenaran informasi, revisi dan uji pengguna.'),
 ('seni-rupa',5,lambda:old('seni-rupa',5),'Kolase/cetak dari bahan sekitar, sifat bahan, percobaan, proses, ruang susun serta penanganan sesuai pendampingan.'),
 ('seni-rupa',6,lambda:old('seni-rupa',6),'Bentuk tiga dimensi, sisi/sudut pandang, rancangan sambungan, bahan, model serta kestabilan sesuai data.'),
 ('seni-rupa',7,lambda:new('rupa-07-kurasi.txt',{'Panel lebar 12 petak':'panel-12.png'}),'Kurasi: tema, pemilihan dengan alasan, label/katalog, izin, tata pamer, jalur, perawatan dan pengembalian.'),
 ('seni-rupa',8,lambda:old('seni-rupa',8),'Ulasan memakai unsur visual, bukti dan alasan; membedakan selera, tujuan, fakta, tafsir dan rencana pengembangan.'),
 ('seni-tari',1,lambda:old('seni-tari',1),'Ruang, waktu, tenaga, arah/level, hubungan unsur dan analisis berdasarkan data pengamatan.'),
 ('seni-tari',2,lambda:old('seni-tari',3),'Ragam tari tradisi dengan konteks sumber, variasi, dokumentasi dan penghormatan budaya tanpa stereotip.'),
 ('seni-tari',3,lambda:new('tari-03-iringan.txt',{'A bergerak 1–4, B 3–6.':'gerak-bersama.png'}),'Iringan tubuh/luar tubuh, tempo, aksen, hitungan, koordinasi serta akses isyarat; tidak menginstruksikan gerak berisiko.'),
 ('seni-tari',4,lambda:old('seni-tari',4),'Pola lantai kelompok, acuan ruang, susunan/lintasan dan keterkaitan waktu menurut model yang eksplisit.'),
 ('seni-tari',5,lambda:old('seni-tari',6),'Kreasi motif, pengembangan gagasan/unsur, sambungan, durasi, variasi serta pemecahan masalah rancangan.'),
 ('seni-tari',6,lambda:old('seni-tari',7),'Latihan/revisi kelompok: bagian, isyarat, ruang, waktu, bukti hasil uji, prioritas dan tindak lanjut.'),
 ('seni-tari',7,lambda:new('tari-07-pentas.txt',{'Satu jalur di denah memuat ruas':'jalur-pentas.png'}),'Persiapan dan pementasan, identitas kreasi, sumber, akses isyarat, jalur/properti, pemulihan dan pengembalian.'),
 ('seni-tari',8,lambda:old('seni-tari',8),'Apresiasi berbasis unsur, perbandingan rekaman, hubungan tujuan-bukti, batas interpretasi dan refleksi.'),
]
if __name__=='__main__':
 for subject,n,make,note in plans:
  if len(sys.argv)>1 and subject!=sys.argv[1]:continue
  if len(sys.argv)>2 and n!=int(sys.argv[2]):continue
  p=export(subject,n,make(),[note]+shared_notes)
  rv=json.loads((p/'review.json').read_text());rv['date']='2026-11-18'
  (p/'review.json').write_text(json.dumps(rv,ensure_ascii=False,indent=2)+'\n')
