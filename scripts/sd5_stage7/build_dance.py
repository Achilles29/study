"""Export Grade5 dance: current reviewed foundations and new movement reasoning."""
from pathlib import Path
from collections import Counter
import json,hashlib,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/'sd5_stage1'))
from package import export,destination
SUBJECT='seni-tari';BACKUP=Path('/root/backups/sd5-tari-20261122')
SOURCES={1:'01-analisis-unsur-tari',2:'02-ragam-gerak-nusantara',4:'03-iringan-dan-tempo',5:'04-pola-lantai-berkelompok',7:'07-pementasan',8:'08-apresiasi-berbasis-unsur'}
ALIGNMENT={1:'Gerak dan makna: ruang, waktu, tenaga, hubungan aksi-respons, gagasan dan batas tafsir dalam konteks karya.',2:'Tari tradisi serta konteks: sumber, versi, unsur pendukung, makna menurut sumber, penyesuaian pembelajaran dan pengakuan kontribusi.',3:'Teknik gerak aman: kesiapan, kendali, peralihan, penyesuaian individual, jangkauan, jalur dan uji bertahap dalam tari.',4:'Iringan dan dinamika: sumber bunyi, aksen, tempo, durasi pose, pergiliran, tanda dan sinkronisasi gerak-bunyi.',5:'Komposisi kelompok: desain kelompok, peran, pola, arah hadap/perjalanan, pergiliran motif, fokus dan penyesuaian ruang.',6:'Properti serta kostum aman: fungsi artistik, kecocokan gerak, pandangan, sapuan, serah-terima, kondisi dan penataan benda.',7:'Pementasan: kesiapan ruang, tanda, alur, pemulihan, serah tugas, sumber, dokumentasi dan tanggung jawab setelah penyajian.',8:'Ulasan karya: sasaran, bukti gerak, konteks, tanggapan, kontribusi, revisi, versi dan langkah perbaikan yang dapat diuji.'}
EXPECTED_NEW={n:100 if n in[3,6]else 40 for n in range(1,9)}

def foundations(n):
 if n in[3,6]:return []
 folder=ROOT/'docs/kurikulum/kelas-04-sd/bank-soal/seni-tari'/SOURCES[n]
 receipt=json.loads((folder/'import-receipt.json').read_text())
 live={int(q['id']):q for q in json.loads((BACKUP/'before-grade4.json').read_text())['questions']if q['subject']==SUBJECT}
 items=[]
 for number,ident in enumerate(receipt['question_ids'],1):
  q=live[int(ident)];assert q['status']=='published'and q['grade']=='sd_4'
  level={'easy':'mudah','medium':'sedang','hard':'sulit'}[q['question_difficulty']]
  if level=='sulit':continue
  assert q['scope_difficulty']=='basic'
  items.append({'existing':q,'difficulty':level,'source':{'kind':'shared_reviewed_foundation','folder':str(folder.relative_to(ROOT)),'number':number,'question_id':int(ident),'fingerprint':q['fingerprint'],'content_version':int(q['content_version']),'subject':SUBJECT,'target_grade':'sd_5','target_material':n,'alignment':ALIGNMENT[n]}})
 count=30
 assert Counter(q['difficulty']for q in items)=={'mudah':count,'sedang':count}
 return items

def read_new(path,n,standalone=False):
 items=[];context=None;case=0;digest=hashlib.sha256(path.read_bytes()).hexdigest()
 for lineno,line in enumerate(path.read_text().splitlines(),1):
  if not line or line.startswith('#'):continue
  if line.startswith('@ '):context=line[2:];case+=1;continue
  level,prompt,answer,b,c,d,why=line.split('|')
  assert standalone or(context and level=='h')
  assert len({answer,b,c,d})==4
  items.append({'difficulty':{'e':'mudah','m':'sedang','h':'sulit'}[level],'prompt':(context+'\n\n'if context else'')+prompt,'answer':answer,'wrong':[b,c,d],'explanation':why,
   'source':{'kind':'baru','subject':SUBJECT,'grade':'sd_5','material':n,'authoring_file':str(path.relative_to(ROOT)),'authoring_file_sha256':digest,'case':case,'line':lineno}})
 if not standalone:assert len(items)==40 and case==8
 return items

def authored(n):
 return (read_new(HERE/f'tari-{n:02}-dasar.txt',n,True)if n in[3,6]else[])+read_new(HERE/f'tari-{n:02}.txt',n)
def merged(n):return sorted(foundations(n)+authored(n),key=lambda q:['mudah','sedang','sulit'].index(q['difficulty']))
def build():
 assert not any((destination(SUBJECT,n)/'import-receipt.json').exists()for n in range(1,9)),'Published packages frozen.'
 from dance_images import make,decorate
 make()
 for n in range(1,9):
  items=merged(n);decorate(n,items)
  folder=export(SUBJECT,n,items,[ALIGNMENT[n],f'{EXPECTED_NEW[n]} baru dan {100-EXPECTED_NEW[n]} dasar terkurasi dengan ID bersama, isi sumber dipertahankan.',
   'Seluruh 40 soal sulit per materi baru; 8 kasus per materi. Istilah serta legenda khusus dijelaskan dalam soal.',
   'Penilaian editorial kesulitan belum kalibrasi peserta atau kisi-kisi olimpiade tertentu. Asesmen praktik tari dan refleksi tetap diperlukan.'])
  (folder/'AUTHORING.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
  review=json.loads((folder/'review.json').read_text());review['date']='2026-11-22';(folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':build()
