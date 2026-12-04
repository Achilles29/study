"""Grade6 three-subject packages; source identities and published packages stay frozen."""
from pathlib import Path
from collections import Counter
import json,hashlib
from package import export,destination,ROOT
HERE=Path(__file__).resolve().parent;BACKUP=Path('/root/backups/sd6-stage1-20261123')
SUBJECTS=['matematika','bahasa-indonesia','ipas']
FOUNDATIONS=json.loads((HERE/'FOUNDATIONS.json').read_text())
ALIGNMENT={
'matematika':{1:'Bilangan serta pemilihan KPK/FPB untuk jadwal, pengelompokan dan syarat bilangan.',2:'Pecahan, desimal, persen, bagian dari keseluruhan dan perubahan dengan dasar yang jelas.',3:'Rasio, proporsi senilai dan skala dengan penyamaan satuan dan pembedaan bagian-total.',4:'Pola bilangan dan gambar, hubungan variabel, nilai tak diketahui dan aturan dengan batas.',5:'Keliling dan luas bangun gabungan, penguraian, batas luar/dalam, tumpang tindih serta satuan.',6:'Volume kubus, balok dan gabungan, kubus satuan, dimensi, pengisian serta kapasitas model.',7:'Lokasi pada petak, koordinat sederhana, perpindahan dan representasi kubus/balok.',8:'Representasi data, rata-rata sebagai pendalaman, ukuran pemusatan, peluang awal dan batas sampel.'},
'bahasa-indonesia':{1:'Membaca kritis informasi, cakupan klaim, sumber, tanggal dan dukungan bukti.',2:'Gagasan pokok, gagasan pendukung, ringkasan proporsional, modalitas dan kesetiaan makna.',3:'Eksplanasi, sebab-akibat, urutan proses, penghubung serta batas penjelasan.',4:'Persuasi dengan klaim, alasan, bukti, ajakan, sasaran pembaca dan kesantunan.',5:'Cerita, tokoh, konflik, alur, sudut pandang, inferensi dan pesan berbukti teks.',6:'Diskusi dan presentasi berdasarkan data, tanggapan, pertanyaan, sumber serta akses informasi.',7:'Laporan pengamatan dan ulasan bacaan, struktur, fakta-opini, penilaian serta bukti.',8:'Proyek literasi, tujuan pembaca, revisi isi/bahasa, umpan balik, sumber dan refleksi.'},
'ipas':{1:'Pertanyaan yang dapat diselidiki, variabel, pembanding, pengukuran, ulangan, keselamatan dan bukti.',2:'Hubungan sistem organ, kesehatan tubuh dan perubahan pubertas tanpa stereotip atau diagnosis mandiri.',3:'Adaptasi, habitat, komponen biotik/abiotik, jejaring makanan dan keseimbangan ekosistem.',4:'Rangkaian model sumber kecil, magnet, perubahan energi, sumber alternatif dan penghematan.',5:'Tata surya, rotasi, revolusi dan kemiringan sumbu, fase/gerhana serta perubahan bumi.',6:'Kemerdekaan, pembentukan pemerintahan, peran beragam, perjuangan, kronologi dan sumber sejarah.',7:'Hubungan global, pertukaran barang/gagasan, keragaman budaya serta perubahan dan partisipasi.',8:'Produksi-distribusi-konsumsi, sumber daya, biaya/dampak dan evaluasi aksi lingkungan.'}}
def foundations(subject,n):return FOUNDATIONS.get(subject,{}).get(str(n),[])
def counts(subject,n):
 c=Counter(q['difficulty']for q in foundations(subject,n))
 return {'mudah':30-c['mudah'],'sedang':30-c['sedang'],'sulit':40}
def read_new(path,subject,n,basic=False):
 items=[];context=None;case=0;digest=hashlib.sha256(path.read_bytes()).hexdigest()
 for lineno,line in enumerate(path.read_text().splitlines(),1):
  if not line or line.startswith('#'):continue
  if line.startswith('@ '):context=line[2:].replace('\\n','\n');case+=1;continue
  parts=line.split('|');assert len(parts)==7,(path,lineno,len(parts))
  level,prompt,answer,b,c,d,why=parts
  assert level in('e','m','h')and len(set([answer,b,c,d]))==4,(path,lineno)
  assert basic or(level=='h'and context)
  items.append({'difficulty':{'e':'mudah','m':'sedang','h':'sulit'}[level],'prompt':(context+'\n\n'if context else'')+prompt,'answer':answer,'wrong':[b,c,d],'explanation':why,'source':{'kind':'baru','subject':subject,'grade':'sd_6','material':n,'skill':ALIGNMENT[subject][n],'authoring_file':str(path.relative_to(ROOT)),'authoring_file_sha256':digest,'case':case,'line':lineno}})
 if not basic:assert len(items)==40 and case==8,(path,len(items),case)
 return items
def merged(subject,n):
 items=foundations(subject,n).copy();basic=HERE/f'{subject}-{n:02}-dasar.txt'
 if basic.exists():items+=read_new(basic,subject,n,True)
 items+=read_new(HERE/f'{subject}-{n:02}.txt',subject,n)
 assert Counter(q['difficulty']for q in items)=={'mudah':30,'sedang':30,'sulit':40},(subject,n,Counter(q['difficulty']for q in items))
 return sorted(items,key=lambda q:['mudah','sedang','sulit'].index(q['difficulty']))
def build(subject,n):
 folder=destination(subject,n);assert not(folder/'import-receipt.json').exists(),'Published package frozen'
 from images import make,decorate
 make(subject,n);items=merged(subject,n);decorate(subject,n,items)
 shared=len(foundations(subject,n));folder=export(subject,n,items,[ALIGNMENT[subject][n],f'{100-shared} baru dan {shared} dasar dengan ID bersama, tidak mengubah isi sumber.', '40 sulit baru dalam delapan kasus; kesulitan editorial belum dikalibrasi peserta atau seleksi lomba tertentu.', 'Mengikuti rancangan satu tahun kelas6 aplikasi. Soal pilihan ganda tidak menggantikan praktik, karya, diskusi atau penilaian proses.'])
 (folder/'AUTHORING.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
 review=json.loads((folder/'review.json').read_text());review['date']='2026-11-23';(folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':
 import sys
 if len(sys.argv)>2:build(sys.argv[1],int(sys.argv[2]))
 else:
  for s in SUBJECTS:
   for n in range(1,9):build(s,n)
