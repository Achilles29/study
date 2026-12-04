"""Grade5 Pancasila: traceable shared foundations and newly authored advanced cases."""
from pathlib import Path
from collections import Counter
import json,hashlib,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/'sd5_stage1'))
from package import export,destination
SUBJECT='pendidikan-pancasila'
BACKUP=Path('/root/backups/sd5-pancasila-20261121')
SOURCES={1:'01-pancasila-dalam-tindakan-sehari-hari',2:'02-norma-di-rumah-dan-sekolah',3:'03-hak-kewajiban-serta-tanggung-jawab',4:'04-identitas-dan-keragaman-budaya',5:'05-musyawarah-dalam-kelompok',6:'06-kerja-sama-lintas-perbedaan',7:'07-mengenal-wilayah-tempat-tinggal',8:'08-proyek-aturan-kelas-yang-adil'}
ALIGNMENT={1:'Dasar penerapan nilai sila; kasus baru menghubungkan nilai sebagai satu kesatuan.',2:'Fungsi, lingkup, dan penerapan norma sebagai dasar peninjauan aturan yang disepakati.',3:'Hak belajar, penghormatan, akses, kewajiban dan tanggung jawab sebagai dasar penalaran hak anak.',4:'Identitas serta variasi kebiasaan sebagai dasar penghargaan keragaman; kasus baru menambahkan pencegahan perundungan.',5:'Tujuan, giliran, alasan, dan keputusan sebagai dasar musyawarah beralasan.',6:'Kerja sama lintas kemampuan sebagai dasar gotong royong serta kepedulian sosial.',7:'Hubungan lingkungan tempat tinggal dengan NKRI sebagai fondasi; kasus baru memperluas ke kabupaten/kota, provinsi, dan kerja antardaerah.',8:'Proyek kesepakatan kelas sebagai dasar identifikasi kebutuhan, pembagian tugas, uji coba, dan refleksi masalah bersama.'}

def foundations(n):
 folder=ROOT/'docs/kurikulum/kelas-03-sd/bank-soal'/SUBJECT/SOURCES[n]
 receipt=json.loads((folder/'import-receipt.json').read_text())
 live={int(q['id']):q for q in json.loads((BACKUP/'before-grade3.json').read_text())['questions']if q['subject']=='ppkn'}
 items=[]
 for number,ident in enumerate(receipt['question_ids'],1):
  q=live[int(ident)];assert q['status']=='published'and q['grade']=='sd_3'
  level={'easy':'mudah','medium':'sedang','hard':'sulit'}[q['question_difficulty']]
  if level=='sulit':continue
  assert q['scope_difficulty']=='basic'
  items.append({'existing':q,'difficulty':level,'source':{'kind':'shared_reviewed_foundation','folder':str(folder.relative_to(ROOT)),'number':number,'question_id':int(ident),'fingerprint':q['fingerprint'],'content_version':int(q['content_version']),'subject':SUBJECT,'target_grade':'sd_5','target_material':n,'alignment':ALIGNMENT[n]}})
 assert len(items)==60 and Counter(q['difficulty']for q in items)=={'mudah':30,'sedang':30}
 return items

def authored(n):
 path=HERE/f'pancasila-{n:02}.txt';items=[];context=None;case=0
 digest=hashlib.sha256(path.read_bytes()).hexdigest()
 for lineno,line in enumerate(path.read_text().splitlines(),1):
  if not line or line.startswith('#'):continue
  if line.startswith('@ '):context=line[2:];case+=1;continue
  level,prompt,answer,b,c,d,why=line.split('|');assert level=='h'and context
  assert len({answer,b,c,d})==4
  items.append({'difficulty':'sulit','prompt':context+'\n\n'+prompt,'answer':answer,'wrong':[b,c,d],'explanation':why,'source':{'kind':'baru','subject':SUBJECT,'grade':'sd_5','material':n,'authoring_file':str(path.relative_to(ROOT)),'authoring_file_sha256':digest,'case':case,'line':lineno}})
 assert len(items)==40 and case==8
 return items

def build():
 assert not any((destination(SUBJECT,n)/'import-receipt.json').exists()for n in range(1,9)),'Published packages frozen.'
 from pancasila_images import make,decorate
 make()
 for n in range(1,9):
  items=foundations(n)+authored(n);decorate(n,items)
  folder=export(SUBJECT,n,items,[ALIGNMENT[n],
   '30 mudah dan 30 sedang merupakan butir dasar terkurasi dengan ID bersama dari kelas 3; tidak dibuat salinan, dan isi aslinya dipertahankan.',
   '40 soal sulit baru dalam delapan kasus kelas 5/Fase C. Penalaran menyasar nilai, hak, norma serta keputusan, bukan teka-teki hitungan umum.',
   'Kesulitan merupakan penilaian editorial; tidak diklaim sebagai kisi-kisi olimpiade tertentu.'])
  (folder/'AUTHORING.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
  review=json.loads((folder/'review.json').read_text());review.update(date='2026-11-21')
  (folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':build()
