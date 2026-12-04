"""Build grade-5 digital-literacy packages; preserve reviewed foundations and source identities."""
from pathlib import Path
from collections import Counter
import json,hashlib,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/'sd5_stage1'))
from package import export,destination,MASTER_CODES
SUBJECT='informatika-dan-literasi-digital';BACKUP=Path('/root/backups/sd5-digital-20261122')
MASTER=SUBJECT
SOURCE_SUBJECT=SUBJECT
SOURCES={1:'01-komponen-dan-alur-informasi',2:'02-berkas-folder-dan-cadangan',3:'03-pencarian-strategis-dan-sumber-tepercaya',4:'04-data-tabel-dan-grafik',5:'05-jaringan-layanan-dan-jejak',6:'06-keamanan-akun-dan-rekayasa-sosial',7:'07-desain-konten-digital'}
ALIGNMENT={1:'Sistem komputasi: hubungan perangkat, program, data, manusia, masukan/proses/keluaran, batas tugas dan solusi pencatatan.',2:'Berkas dan kolaborasi: struktur folder, versi, komentar, penyerahan hasil, penyelesaian perubahan bersamaan dan pemulihan.',3:'Pencarian dan misinformasi: kata kunci, sumber asal, bukti, tanggal, cakupan klaim, independensi sumber dan perbaikan informasi.',4:'Representasi/kualitas data: data mentah, definisi kategori, unit hitung, penyajian, sampel, kelengkapan dan batas kesimpulan.',5:'Internet dan identitas: pertukaran data, hubungan perangkat/layanan, salinan/akses, izin aplikasi, data minimum, autentikasi dan jejak.',6:'Keamanan siber pradasar: pesan menipu, kanal konfirmasi, rahasia akses, pembaruan, cadangan serta respons insiden dengan pendamping.',7:'Desain informasi/atribusi: tujuan audiens, urutan informasi, keterbacaan, akses alternatif, representasi bukti, sumber serta izin latihan.',8:'Dampak sosial/penggunaan sehat: keseimbangan kegiatan, rekomendasi sebagai pilihan sistem, inklusi, empati, kendali penggunaan dan evaluasi kebiasaan.'}
EXPECTED_NEW={n:100 if n==8 else 43 if n==6 else 40 for n in range(1,9)}
def foundations(n):
 if n not in SOURCES:return []
 folder=ROOT/'docs/kurikulum/pengayaan-sd/kelas-04-sd/bank-soal'/SOURCE_SUBJECT/SOURCES[n]
 ids=json.loads((folder/'import-receipt.json').read_text())['question_ids']
 live={int(q['id']):q for q in json.loads((BACKUP/'before-grade4.json').read_text())['questions']if q['subject']==SOURCE_SUBJECT}
 items=[]
 for number,ident in enumerate(ids,1):
  q=live[int(ident)];assert q['status']=='published'and q['grade']=='sd_4'
  level={'easy':'mudah','medium':'sedang','hard':'sulit'}[q['question_difficulty']]
  if level=='sulit' or (n==6 and number in[42,54,60]):continue
  assert q['scope_difficulty']=='basic'
  items.append({'existing':q,'difficulty':level,'source':{'kind':'shared_reviewed_foundation','folder':str(folder.relative_to(ROOT)),'number':number,'question_id':int(ident),'fingerprint':q['fingerprint'],'content_version':int(q['content_version']),'source_subject':SOURCE_SUBJECT,'target_subject':SUBJECT,'target_grade':'sd_5','target_material':n,'alignment':ALIGNMENT[n]}})
 assert Counter(x['difficulty']for x in items)==({'mudah':30,'sedang':27}if n==6 else{'mudah':30,'sedang':30})
 return items

def read_new(path,n,standalone=False):
 items=[];context=None;case=0;digest=hashlib.sha256(path.read_bytes()).hexdigest()
 for lineno,line in enumerate(path.read_text().splitlines(),1):
  if not line or line.startswith('#'):continue
  if line.startswith('@ '):context=line[2:];case+=1;continue
  parts=line.split('|');assert len(parts)==7,(path,lineno,len(parts))
  level,prompt,answer,b,c,d,why=parts
  assert standalone or(context and level=='h')
  assert len({answer,b,c,d})==4
  items.append({'difficulty':{'e':'mudah','m':'sedang','h':'sulit'}[level],'prompt':(context+'\n\n'if context else'')+prompt,'answer':answer,'wrong':[b,c,d],'explanation':why,'source':{'kind':'baru','subject':SUBJECT,'grade':'sd_5','material':n,'authoring_file':str(path.relative_to(ROOT)),'authoring_file_sha256':digest,'case':case,'line':lineno}})
 if not standalone:assert len(items)==40 and case==8,(path,len(items),case)
 return items

def authored(n):return (read_new(HERE/f'digital-{n:02}-dasar.txt',n,True)if (HERE/f'digital-{n:02}-dasar.txt').exists()else[])+read_new(HERE/f'digital-{n:02}.txt',n)
def merged(n):return sorted(foundations(n)+authored(n),key=lambda q:['mudah','sedang','sulit'].index(q['difficulty']))
def build():
 assert not any((destination(SUBJECT,n)/'import-receipt.json').exists()for n in range(1,9)),'Published packages frozen.'
 from digital_images import make,decorate
 make()
 for n in range(1,9):
  items=merged(n);decorate(n,items)
  folder=export(SUBJECT,n,items,[ALIGNMENT[n],f'{EXPECTED_NEW[n]} baru dan {100-EXPECTED_NEW[n]} dasar terkurasi dengan ID bersama; dasar dari pengayaan kelas 4 relevan, isi tidak diubah.', 'Semua 40 soal sulit baru per materi dalam delapan kasus. Aturan layanan/simulasi dijelaskan; bukan tuntutan hafalan antarmuka tertentu.', 'Kesulitan editorial belum dikalibrasi peserta atau disamakan dengan kisi-kisi lomba. Jalur pengayaan aplikasi; kegiatan tanpa gawai dan penilaian proses tetap diperlukan.'])
  (folder/'AUTHORING.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
  review=json.loads((folder/'review.json').read_text());review['date']='2026-11-22';(folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':build()
