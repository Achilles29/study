"""Build grade-5 science packages; preserve reviewed foundations and source identities."""
from pathlib import Path
from collections import Counter
import json,hashlib,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/'sd5_stage1'))
from package import export,destination,MASTER_CODES
SUBJECT='pengayaan-sains-olimpiade-ipa';BACKUP=Path('/root/backups/sd5-science-20261122');MASTER=SUBJECT
SBASE=ROOT/'docs/kurikulum/pengayaan-sd/kelas-04-sd/bank-soal'/SUBJECT
IBASE=ROOT/'docs/kurikulum/kelas-04-sd/bank-soal/ipas'
SOURCES={1:(SBASE/'01-rancangan-percobaan-yang-adil',list(range(1,61))),2:(SBASE/'02-sistem-tubuh-dan-kesehatan',list(range(19,31))+[i for i in range(49,61)if i!=52]),3:(SBASE/'04-rantai-makanan-dan-keseimbangan',[i for i in range(1,61)if i not in[2,8,11,19,22,26,32,35,38,40,42,48]]),5:(IBASE/'05-perubahan-materi-serta-pemanfaatannya',list(range(1,61))),7:(SBASE/'06-energi-panas-cahaya-dan-bunyi',list(range(1,61))),8:(SBASE/'07-bumi-cuaca-dan-sumber-daya',[i for i in range(1,61)if i not in[3,18,36,39]])}
ALIGNMENT={1:'Pengukuran, satuan, kondisi awal, variabel pembanding, ulangan, resolusi, bias alat dan batas ketidakpastian.',2:'Hubungan pernapasan, peredaran, pencernaan, gerak dan koordinasi; interpretasi data tanpa diagnosis atau uji berisiko.',3:'Ekosistem dan populasi: jejaring makanan, kebutuhan habitat, faktor biotik/abiotik, daya dukung kualitatif dan bukti lapangan.',4:'Fotosintesis, respirasi, sumber materi pertumbuhan dan aliran materi/energi; kontrol percobaan tanaman.',5:'Sifat bahan, perubahan wujud, kekekalan massa dan urutan pemisahan campuran berdasarkan sifat terukur.',6:'Cahaya dan bunyi: sumber, jalur, medium, pemantulan, penyerapan serta rancangan pembanding.',7:'Rangkaian, penghantar, magnet dan aliran energi; pembandingan kondisi serta penelusuran gangguan aman.',8:'Bumi/cuaca: daur air, data cuaca, habitat/permukaan, risiko lokal dan keputusan mitigasi berdasarkan bukti.'}
EXPECTED_NEW={1:40,2:77,3:52,4:100,5:40,6:100,7:40,8:44}
def foundations(n):
 if n not in SOURCES:return []
 folder,selected=SOURCES[n];source_subject=folder.parent.name
 ids=json.loads((folder/'import-receipt.json').read_text())['question_ids']
 live={int(q['id']):q for q in json.loads((BACKUP/'before-grade4.json').read_text())['questions']if q['subject']==source_subject}
 items=[]
 for number,ident in enumerate(ids,1):
  if number not in selected:continue
  q=live[int(ident)];assert q['status']=='published'and q['grade']=='sd_4'
  level={'easy':'mudah','medium':'sedang','hard':'sulit'}[q['question_difficulty']];assert level!='sulit'
  assert q['scope_difficulty']=='basic'
  items.append({'existing':q,'difficulty':level,'source':{'kind':'shared_reviewed_foundation','folder':str(folder.relative_to(ROOT)),'number':number,'question_id':int(ident),'fingerprint':q['fingerprint'],'content_version':int(q['content_version']),'source_subject':source_subject,'target_subject':SUBJECT,'target_grade':'sd_5','target_material':n,'alignment':ALIGNMENT[n]}})
 assert len(items)==100-EXPECTED_NEW[n]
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

def authored(n):return (read_new(HERE/f'science-{n:02}-dasar.txt',n,True)if (HERE/f'science-{n:02}-dasar.txt').exists()else[])+read_new(HERE/f'science-{n:02}.txt',n)
def merged(n):return sorted(foundations(n)+authored(n),key=lambda q:['mudah','sedang','sulit'].index(q['difficulty']))
def build():
 assert not any((destination(SUBJECT,n)/'import-receipt.json').exists()for n in range(1,9)),'Published packages frozen.'
 from science_images import make,decorate
 make()
 for n in range(1,9):
  items=merged(n);decorate(n,items)
  folder=export(SUBJECT,n,items,[ALIGNMENT[n],f'{EXPECTED_NEW[n]} baru dan {100-EXPECTED_NEW[n]} dasar terkurasi dengan ID bersama; dasar dari IPAS/pengayaan kelas 4 relevan, isi tidak diubah.', 'Semua 40 soal sulit baru per materi dalam delapan kasus. Aturan, istilah, batas dan kriteria dijelaskan; bukan teka-teki yang mengandalkan asumsi tidak dinyatakan.', 'Kesulitan editorial belum dikalibrasi peserta atau disamakan dengan kisi-kisi lomba. Jalur pengayaan aplikasi; kegiatan tanpa gawai dan penilaian proses tetap diperlukan.'])
  (folder/'AUTHORING.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
  review=json.loads((folder/'review.json').read_text());review['date']='2026-11-22';(folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':build()
