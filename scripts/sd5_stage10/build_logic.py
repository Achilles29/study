"""Build grade-5 logic packages; preserve reviewed foundations and source identities."""
from pathlib import Path
from collections import Counter
import json,hashlib,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/'sd5_stage1'))
from package import export,destination,MASTER_CODES
SUBJECT='logika-dan-berpikir-kritis';BACKUP=Path('/root/backups/sd5-logic-20261122')
MASTER=SUBJECT
SOURCE_SUBJECT=SUBJECT
SOURCES={1:'01-argumen-lengkap-dan-hubungan-bukti',4:'04-data-skala-dan-rata-rata-awal',5:'06-sebab-akibat-dan-variabel-pengganggu',6:'05-sampel-dan-survei-yang-adil',7:'08-informasi-keliru-dan-pemeriksaan-sumber',8:'07-perspektif-keadilan-dan-keputusan'}
ALIGNMENT={1:'Argumen/asumsi: klaim, alasan, bukti, hubungan pendukung, asumsi tersembunyi serta batas simpulan.',2:'Pola/aturan/kontra contoh: dugaan pola, syarat aturan, kasus pembeda, pengecualian dan pembatasan klaim umum.',3:'Kombinatorika: pilihan, pasangan/susunan, peran urutan, batasan, daftar sistematis serta pemeriksaan kelengkapan tanpa ganda.',4:'Data/grafik/ukuran ringkas: frekuensi, rentang, median awal, rata-rata, pencilan, skala dan kesimpulan yang sesuai pertanyaan.',5:'Kausalitas/rancangan uji: hubungan kejadian versus sebab, pembanding, variabel pengganggu, pengulangan dan batas generalisasi.',6:'Bias/stereotip/representasi: siapa terwakili, pertanyaan menggiring, stereotip dari ciri kelompok, kesempatan respons serta revisi survei.',7:'Sumber/klaim digital: asal bukti, konteks, tanggal/masa berlaku, independensi, kepentingan penerbit dan ketidakcukupan bukti.',8:'Keputusan multi-kriteria: syarat wajib, manfaat/biaya/waktu/keadilan, bobot, penilaian, konsekuensi serta kepekaan pilihan.'}
EXPECTED_NEW={n:100 if n in[2,3] else 80 if n==7 else 40 for n in range(1,9)}
def foundations(n):
 if n not in SOURCES:return []
 folder=ROOT/'docs/kurikulum/pengayaan-sd/kelas-04-sd/bank-soal'/SOURCE_SUBJECT/SOURCES[n]
 ids=json.loads((folder/'import-receipt.json').read_text())['question_ids']
 live={int(q['id']):q for q in json.loads((BACKUP/'before-grade4.json').read_text())['questions']if q['subject']==SOURCE_SUBJECT}
 items=[]
 for number,ident in enumerate(ids,1):
  q=live[int(ident)];assert q['status']=='published'and q['grade']=='sd_4'
  level={'easy':'mudah','medium':'sedang','hard':'sulit'}[q['question_difficulty']]
  if level=='sulit' or (n==7 and number not in[10,13,14,17,18,24,25,27,29,30,32,34,36,39,41,42,44,45,54,57]):continue
  assert q['scope_difficulty']=='basic'
  items.append({'existing':q,'difficulty':level,'source':{'kind':'shared_reviewed_foundation','folder':str(folder.relative_to(ROOT)),'number':number,'question_id':int(ident),'fingerprint':q['fingerprint'],'content_version':int(q['content_version']),'source_subject':SOURCE_SUBJECT,'target_subject':SUBJECT,'target_grade':'sd_5','target_material':n,'alignment':ALIGNMENT[n]}})
 assert Counter(x['difficulty']for x in items)==({'mudah':10,'sedang':10}if n==7 else{'mudah':30,'sedang':30})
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

def authored(n):return (read_new(HERE/f'logic-{n:02}-dasar.txt',n,True)if (HERE/f'logic-{n:02}-dasar.txt').exists()else[])+read_new(HERE/f'logic-{n:02}.txt',n)
def merged(n):return sorted(foundations(n)+authored(n),key=lambda q:['mudah','sedang','sulit'].index(q['difficulty']))
def build():
 assert not any((destination(SUBJECT,n)/'import-receipt.json').exists()for n in range(1,9)),'Published packages frozen.'
 from logic_images import make,decorate
 make()
 for n in range(1,9):
  items=merged(n);decorate(n,items)
  folder=export(SUBJECT,n,items,[ALIGNMENT[n],f'{EXPECTED_NEW[n]} baru dan {100-EXPECTED_NEW[n]} dasar terkurasi dengan ID bersama; dasar dari pengayaan kelas 4 relevan, isi tidak diubah.', 'Semua 40 soal sulit baru per materi dalam delapan kasus. Aturan, istilah, batas dan kriteria dijelaskan; bukan teka-teki yang mengandalkan asumsi tidak dinyatakan.', 'Kesulitan editorial belum dikalibrasi peserta atau disamakan dengan kisi-kisi lomba. Jalur pengayaan aplikasi; kegiatan tanpa gawai dan penilaian proses tetap diperlukan.'])
  (folder/'AUTHORING.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
  review=json.loads((folder/'review.json').read_text());review['date']='2026-11-22';(folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':build()
