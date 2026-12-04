"""Grade5 PJOK: selected shared prerequisites and new topic-specific movement cases."""
from pathlib import Path
from collections import Counter
import json,hashlib,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/'sd5_stage1'))
from package import export,destination
SUBJECT='pjok';BACKUP=Path('/root/backups/sd5-pjok-20261121')
SOURCES={2:(3,'03-permainan-bola-besar-modifikasi'),3:(3,'02-permainan-bola-kecil-modifikasi'),4:(4,'04-atletik-dasar'),5:(4,'05-senam-lantai-sederhana'),6:(3,'05-gerak-berirama'),7:(3,'06-kebugaran-dan-denyut-nadi-awal'),8:(3,'07-gizi-seimbang-serta-kebersihan')}
ALIGNMENT={1:'Strategi beregu: ruang dukungan, jalur umpan, transisi, penjagaan, modifikasi dan evaluasi taktik. Seluruh 100 butir baru; tidak memakai materi kategori gerak sebagai pengganti strategi.',2:'Teknik bola besar: kontrol, umpan, giring, perkenaan serta penyesuaian posisi dan laju.',3:'Teknik bola kecil: lempar-tangkap, pukul, raket, guliran sasaran serta koordinasi pengiriman.',4:'Lari, lompat, lempar: aba-aba, kendali lintasan, estafet modifikasi, tolakan, pendaratan dan arah sektor.',5:'Senam serta alat: keseimbangan statis/dinamis, peralihan rangkaian, tumpuan, matras dan kesiapan.',6:'Aktivitas ritmik: urutan, tempo, koordinasi tangan/kaki, peralihan, arah serta ruang kelompok.',7:'Kebugaran terukur: satuan laju, frekuensi/durasi/intensitas, mutu gerak, keadaan uji dan peningkatan bertahap.',8:'Gizi dan kebersihan dasar dilengkapi penalaran label, dukungan kesehatan serta pengelolaan respons emosi dalam olahraga.'}
EXPECTED_NEW={1:100,2:41,3:40,4:100,5:40,6:40,7:40,8:60}

def foundations(n):
 if n in[1,4]:return []
 grade,topic=SOURCES[n];folder=ROOT/f'docs/kurikulum/kelas-0{grade}-sd/bank-soal/pjok'/topic
 receipt=json.loads((folder/'import-receipt.json').read_text())
 live={int(q['id']):q for q in json.loads((BACKUP/f'before-grade{grade}.json').read_text())['questions']if q['subject']=='penjaskes'}
 items=[]
 for number,ident in enumerate(receipt['question_ids'],1):
  q=live[int(ident)];assert q['status']=='published'and q['grade']==f'sd_{grade}'
  level={'easy':'mudah','medium':'sedang','hard':'sulit'}[q['question_difficulty']]
  if level=='sulit':continue
  if n==2 and number==8:continue
  if n==8 and number not in list(range(1,21))+list(range(31,51)):continue
  assert q['scope_difficulty']=='basic'
  items.append({'existing':q,'difficulty':level,'source':{'kind':'shared_reviewed_foundation','folder':str(folder.relative_to(ROOT)),'number':number,'question_id':int(ident),'fingerprint':q['fingerprint'],'content_version':int(q['content_version']),'subject':'pjok','target_grade':'sd_5','target_material':n,'alignment':ALIGNMENT[n]}})
 expected={'mudah':20,'sedang':20}if n==8 else{'mudah':29,'sedang':30}if n==2 else{'mudah':30,'sedang':30}
 assert len(items)==sum(expected.values())and Counter(q['difficulty']for q in items)==expected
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
   'source':{'kind':'baru','subject':'pjok','grade':'sd_5','material':n,'authoring_file':str(path.relative_to(ROOT)),'authoring_file_sha256':digest,'case':case,'line':lineno}})
 if not standalone:assert len(items)==40 and case==8
 return items
def authored(n):
 base=read_new(HERE/f'pjok-{n:02}-dasar.txt',n,True)if n in[1,4]else read_new(HERE/'pjok-08-emosi.txt',n,True)if n==8 else read_new(HERE/'pjok-02-pelengkap.txt',n,True)if n==2 else[]
 return base+read_new(HERE/f'pjok-{n:02}.txt',n)
def merged(n):
 return sorted(foundations(n)+authored(n),key=lambda q:['mudah','sedang','sulit'].index(q['difficulty']))
def build():
 assert not any((destination(SUBJECT,n)/'import-receipt.json').exists()for n in range(1,9)),'Published packages frozen.'
 from pjok_images import make,decorate
 make()
 for n in range(1,9):
  items=merged(n);decorate(n,items)
  folder=export(SUBJECT,n,items,[ALIGNMENT[n],f'{EXPECTED_NEW[n]} soal baru dan {100-EXPECTED_NEW[n]} dasar terkurasi dengan ID bersama; isi kelas sumber dipertahankan.',
   'Soal sulit membahas keputusan, teknik, koordinasi serta pembacaan hasil yang terkait langsung dengan PJOK. Aturan permainan modifikasi dinyatakan dalam konteks.',
   'Data serta jadwal contoh bukan resep latihan universal; tidak dipakai membuat diagnosis. Praktik gerak tetap memerlukan arahan serta pendampingan yang sesuai.'])
  (folder/'AUTHORING.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
  review=json.loads((folder/'review.json').read_text());review['date']='2026-11-21'
  (folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':build()
