"""Export Grade5 visual art: current reviewed foundations and new visual reasoning."""
from pathlib import Path
from collections import Counter
import json,hashlib,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/'sd5_stage1'))
from package import export,destination
SUBJECT='seni-rupa';BACKUP=Path('/root/backups/sd5-rupa-20261121')
SOURCES={1:'02-teknik-gambar-objek',4:'03-ragam-hias-nusantara',5:'04-poster-visual',6:'06-bentuk-tiga-dimensi',7:'07-kurasi-pameran',8:'08-ulasan-karya-berdasarkan-unsur'}
ALIGNMENT={1:'Pengamatan dan sketsa: bentuk besar, perbandingan, arah, detail, ruang sela, pandangan dan kondisi cahaya.',2:'Perspektif sederhana: ukuran tampak benda sebanding, tumpang tindih, satu titik hilang, sudut pandang dan konsistensi petunjuk ruang.',3:'Warna serta kontras: hue, nilai, palet, model cat RYB yang dijelaskan, fokus, pemisahan bentuk dan akses pembacaan.',4:'Seni rupa tradisi: sumber bentuk, pengolahan motif, variasi, teknik, penamaan dan informasi budaya sesuai cakupan sumber.',5:'Desain pesan visual: hierarki, keselarasan gambar-teks, arah, konteks pembaca, tata letak dan uji penggunaan.',6:'Patung atau konstruksi: volume, sambungan, penopang, pandangan, bahan dan hubungan rancangan dengan hasil uji.',7:'Pameran dan label karya: hubungan tema, penataan, identitas, teknik/bahan, proses, penanganan dan bukti evaluasi.',8:'Kritik yang sopan: pengamatan, tafsir, niat, kriteria, alasan visual, saran dan hasil revisi yang dapat diperiksa.'}
EXPECTED_NEW={n:100 if n in[2,3]else 40 for n in range(1,9)}

def foundations(n):
 if n in[2,3]:return []
 folder=ROOT/'docs/kurikulum/kelas-04-sd/bank-soal/seni-rupa'/SOURCES[n]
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
 return (read_new(HERE/f'rupa-{n:02}-dasar.txt',n,True)if n in[2,3]else[])+read_new(HERE/f'rupa-{n:02}.txt',n)
def merged(n):return sorted(foundations(n)+authored(n),key=lambda q:['mudah','sedang','sulit'].index(q['difficulty']))
def build():
 assert not any((destination(SUBJECT,n)/'import-receipt.json').exists()for n in range(1,9)),'Published packages frozen.'
 from art_images import make,decorate
 make()
 for n in range(1,9):
  items=merged(n);decorate(n,items)
  folder=export(SUBJECT,n,items,[ALIGNMENT[n],f'{EXPECTED_NEW[n]} baru dan {100-EXPECTED_NEW[n]} dasar terkurasi dengan ID bersama, isi sumber dipertahankan.',
   'Seluruh 40 soal sulit per materi baru; 8 kasus per materi. Istilah serta legenda khusus dijelaskan dalam soal.',
   'Penilaian editorial kesulitan belum kalibrasi peserta atau kisi-kisi olimpiade tertentu. Asesmen praktik seni rupa dan portofolio tetap diperlukan.'])
  (folder/'AUTHORING.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
  review=json.loads((folder/'review.json').read_text());review['date']='2026-11-21';(folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':build()
