"""Export Grade5 music: current reviewed foundations and new musical reasoning."""
from pathlib import Path
from collections import Counter
import json,hashlib,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/'sd5_stage1'))
from package import export,destination
SUBJECT='seni-musik';BACKUP=Path('/root/backups/sd5-musik-20261121')
SOURCES={1:'02-tempo-dan-dinamika',2:'01-membaca-pola-notasi',3:'03-ragam-musik-nusantara',4:'04-teknik-vokal-serta-alat',5:'05-motif-melodi-sederhana',6:'06-aransemen-kelompok',7:'07-pertunjukan-musik',8:'08-apresiasi-dengan-alasan'}
EXCLUDE={1:{6,19,25,27,28,37,40,49,53,59},2:{3,6,11,13,17,31,34,37,55,60},3:{12,15,17,27,29,42,46,55,58,60},7:{13,19,25,28,30,31,34,43,46,59}}
ALIGNMENT={1:'Unsur musik dan ekspresi: tempo, dinamika, nada, pola waktu, aksen dan warna bunyi; membedakan unsur yang berubah dan tetap.',2:'Notasi serta frase: membaca legenda, durasi, tahan, diam, batas frasa/birama dan susunan frasa tanpa waktu tambahan tersembunyi.',3:'Musik daerah dan konteks: identitas karya, fungsi, bahasa, sumber belajar, variasi penyajian dan batas klaim budaya.',4:'Teknik vokal atau instrumen: artikulasi, ketepatan nada, pernapasan nyaman, perpindahan tuts, akhir bunyi dan teknik sesuai sumber.',5:'Komposisi pendek: motif, variasi, bentuk, bahan nada, pola tubuh, lirik asli pendek, ruang bunyi dan proses pemilihan gagasan.',6:'Latihan ansambel: hubungan masuk, iringan-melodi, waktu diam, tanda, pergantian peran, alat dan uji gabungan.',7:'Pertunjukan dan dokumentasi: kesiapan musikal, tanda panggung, cakupan dan kualitas rekaman, versi revisi dan kontribusi.',8:'Kritik yang membangun: istilah musik tepat, bukti bunyi, selera, prioritas dan saran teruji sesuai sasaran musikal.'}
EXPECTED_NEW={n:50 if n in EXCLUDE else 40 for n in range(1,9)}

def foundations(n):
 folder=ROOT/'docs/kurikulum/kelas-04-sd/bank-soal/seni-musik'/SOURCES[n]
 receipt=json.loads((folder/'import-receipt.json').read_text())
 live={int(q['id']):q for q in json.loads((BACKUP/'before-grade4.json').read_text())['questions']if q['subject']==SUBJECT}
 items=[]
 for number,ident in enumerate(receipt['question_ids'],1):
  q=live[int(ident)];assert q['status']=='published'and q['grade']=='sd_4'
  level={'easy':'mudah','medium':'sedang','hard':'sulit'}[q['question_difficulty']]
  if level=='sulit'or number in EXCLUDE.get(n,set()):continue
  assert q['scope_difficulty']=='basic'
  items.append({'existing':q,'difficulty':level,'source':{'kind':'shared_reviewed_foundation','folder':str(folder.relative_to(ROOT)),'number':number,'question_id':int(ident),'fingerprint':q['fingerprint'],'content_version':int(q['content_version']),'subject':SUBJECT,'target_grade':'sd_5','target_material':n,'alignment':ALIGNMENT[n]}})
 count=25 if n in EXCLUDE else 30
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
 return (read_new(HERE/f'musik-{n:02}-pelengkap.txt',n,True)if n in EXCLUDE else[])+read_new(HERE/f'musik-{n:02}.txt',n)
def merged(n):return sorted(foundations(n)+authored(n),key=lambda q:['mudah','sedang','sulit'].index(q['difficulty']))
def build():
 assert not any((destination(SUBJECT,n)/'import-receipt.json').exists()for n in range(1,9)),'Published packages frozen.'
 from music_images import make,decorate
 make()
 for n in range(1,9):
  items=merged(n);decorate(n,items)
  folder=export(SUBJECT,n,items,[ALIGNMENT[n],f'{EXPECTED_NEW[n]} baru dan {100-EXPECTED_NEW[n]} dasar terkurasi dengan ID bersama, isi sumber dipertahankan.',
   'Seluruh 40 soal sulit per materi baru; 8 kasus per materi. Istilah serta legenda khusus dijelaskan dalam soal.',
   'Penilaian editorial kesulitan belum kalibrasi peserta atau kisi-kisi olimpiade tertentu. Asesmen praktik musik tetap diperlukan.'])
  (folder/'AUTHORING.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
  review=json.loads((folder/'review.json').read_text());review['date']='2026-11-21';(folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':build()
