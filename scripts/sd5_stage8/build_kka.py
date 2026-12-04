"""Build grade-5 KKA packages; preserve reviewed foundations and source identities."""
from pathlib import Path
from collections import Counter
import json,hashlib,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/'sd5_stage1'))
from package import export,destination,MASTER_CODES
SUBJECT='koding-dan-kecerdasan-artifisial';BACKUP=Path('/root/backups/sd5-kka-20261122')
MASTER='koding-ka';MASTER_CODES[SUBJECT]=MASTER
SOURCE_SUBJECT='koding-dan-kecerdasan-artifisial-pradasar'
SOURCES={1:'01-dekomposisi-abstraksi-dan-representasi',2:'02-algoritma-dan-pola-berulang',3:'03-peristiwa-dan-kondisi-gabungan',5:'06-kualitas-data-dan-bias',6:'05-model-klasifikasi-dan-contoh-latih',7:'08-etika-hak-cipta-dan-privasi'}
ALIGNMENT={1:'Berpikir komputasional tanpa gawai: dekomposisi, abstraksi, representasi, ketergantungan dan penelusuran solusi.',2:'Pola dan langkah algoritmik: urutan, pengulangan, batas kelompok, penelusuran dan perbaikan petunjuk.',3:'Percabangan dalam kegiatan harian: syarat, DAN/ATAU, batas, prioritas, keadaan dan pengujian cabang.',4:'Program visual sederhana: peristiwa, urutan, pengulangan, kondisi, gerak, variabel serta pengujian program dengan aturan eksplisit.',5:'Data dan kualitasnya: tujuan, ciri, kelengkapan, label, satuan, keterwakilan, kebocoran uji dan batas kesimpulan.',6:'Pengenalan KA: penginderaan, mesin cerdas/non-cerdas, klasifikasi, pengaruh masukan, manfaat dan batas prediksi.',7:'Privasi dan penggunaan aman: minimisasi data, izin, pelaporan, verifikasi isi, bantuan KA, sumber dan publikasi aman.',8:'Proyek permainan/cerita interaktif: tujuan, rancangan, keadaan, peristiwa, komunikasi antartokoh, aksesibilitas, pengujian dan revisi.'}
EXPECTED_NEW={n:100 if n in[4,8]else 42 if n==3 else 40 for n in range(1,9)}
def foundations(n):
 if n not in SOURCES:return []
 folder=ROOT/'docs/kurikulum/pengayaan-sd/kelas-04-sd/bank-soal'/SOURCE_SUBJECT/SOURCES[n]
 ids=json.loads((folder/'import-receipt.json').read_text())['question_ids']
 live={int(q['id']):q for q in json.loads((BACKUP/'before-grade4.json').read_text())['questions']if q['subject']==SOURCE_SUBJECT}
 items=[]
 for number,ident in enumerate(ids,1):
  q=live[int(ident)];assert q['status']=='published'and q['grade']=='sd_4'
  level={'easy':'mudah','medium':'sedang','hard':'sulit'}[q['question_difficulty']]
  if level=='sulit' or (n==3 and number in[23,54]):continue
  assert q['scope_difficulty']=='basic'
  items.append({'existing':q,'difficulty':level,'source':{'kind':'shared_reviewed_foundation','folder':str(folder.relative_to(ROOT)),'number':number,'question_id':int(ident),'fingerprint':q['fingerprint'],'content_version':int(q['content_version']),'source_subject':SOURCE_SUBJECT,'target_subject':SUBJECT,'target_grade':'sd_5','target_material':n,'alignment':ALIGNMENT[n]}})
 assert Counter(x['difficulty']for x in items)==({'mudah':29,'sedang':29}if n==3 else{'mudah':30,'sedang':30})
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

def authored(n):return (read_new(HERE/f'kka-{n:02}-dasar.txt',n,True)if (HERE/f'kka-{n:02}-dasar.txt').exists()else[])+read_new(HERE/f'kka-{n:02}.txt',n)
def merged(n):return sorted(foundations(n)+authored(n),key=lambda q:['mudah','sedang','sulit'].index(q['difficulty']))
def build():
 assert not any((destination(SUBJECT,n)/'import-receipt.json').exists()for n in range(1,9)),'Published packages frozen.'
 from kka_images import make,decorate
 make()
 for n in range(1,9):
  items=merged(n);decorate(n,items)
  folder=export(SUBJECT,n,items,[ALIGNMENT[n],f'{EXPECTED_NEW[n]} baru dan {100-EXPECTED_NEW[n]} dasar terkurasi dengan ID bersama; sumber pengayaan pradasar relevan, tidak diubah.', 'Semua 40 soal sulit baru per materi dalam delapan kasus. Aturan model/blok dijelaskan; bukan tuntutan hafalan antarmuka tertentu.', 'Kesulitan editorial belum dikalibrasi peserta atau disamakan dengan kisi-kisi lomba. Praktik/proyek dan penilaian proses tetap diperlukan.'])
  (folder/'AUTHORING.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
  review=json.loads((folder/'review.json').read_text());review['date']='2026-11-22';(folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':build()
