"""Grade6 continuation: English, Pancasila and PJOK, retaining source identities."""
from pathlib import Path
from collections import Counter
import json,hashlib
from package import export,destination,ROOT,MASTER_CODES
HERE=Path(__file__).resolve().parent;BACKUP=Path('/root/backups/sd6-stage2-20261123')
SUBJECTS=['bahasa-inggris','pendidikan-pancasila','pjok'];FOUNDATIONS=json.loads((HERE/'FOUNDATIONS.json').read_text())
ALIGNMENT={
'bahasa-inggris':{1:'Interaksi, pendapat, alasan, persetujuan/keberatan santun dan klarifikasi dalam bahasa sederhana.',2:'Deskripsi lokasi dan peristiwa, hubungan tempat, rujukan serta ciri yang membedakan.',3:'Petunjuk/prosedur, urutan, prasyarat, larangan, pengecualian dan revisi makna.',4:'Cerita lampau sederhana: pelaku, urutan, perubahan rencana, rujukan dan penyuntingan recount.',5:'Rencana masa depan, syarat, pilihan, tanggung jawab, janji dan hal yang belum diputuskan.',6:'Membandingkan dua teks: persamaan, perbedaan, pembaruan, lingkup dan dukungan informasi.',7:'Menulis pesan/cerita pendek: tujuan, pembaca, kelengkapan, hubungan kalimat dan revisi.',8:'Presentasi multimodal: kesetaraan gambar-teks-lisan, rujukan, tanggapan, akses dan perbaikan.'},
'pendidikan-pancasila':{1:'Pancasila sebagai dasar negara/pandangan hidup; penerapan nilai terpadu dalam keputusan bersama.',2:'UUD sebagai hukum dasar tertulis, Pembukaan, tujuan negara serta hubungan dengan aturan yang sesuai hak.',3:'Hak, kewajiban dan keadilan; akses, penyesuaian kebutuhan, tanggung jawab dan penyelesaian sengketa.',4:'Identitas beragam, penghormatan, anti-stereotip, privasi dan pelibatan yang bermakna.',5:'Musyawarah demokratis dan inklusif: alasan, informasi, partisipasi, keputusan dan peninjauan.',6:'Persatuan dalam keberagaman, gotong royong, komunikasi dan kontribusi lintas perbedaan.',7:'Wilayah kabupaten/kota/provinsi dalam NKRI, kedaulatan menurut UUD serta kerja sama antardaerah.',8:'Aksi warga sekolah, pembagian peran, pelaksanaan, pertanggungjawaban, evaluasi dan refleksi.'},
'pjok':{1:'Variasi dan transfer gerak lokomotor/nonlokomotor/manipulatif sesuai ruang, objek dan permainan.',2:'Taktik bola besar: dukungan, ruang/jalur, transisi, pemilihan umpan dan aturan modifikasi.',3:'Keterampilan bola kecil: arah, waktu, lempar/tangkap/pukul/raket dan penyesuaian sasaran.',4:'Atletik: lari, estafet, lompat, lempar, mutu teknik dan pencatatan kemajuan yang sebanding.',5:'Senam dan gerak berirama: rangkaian, tumpuan, keseimbangan, tempo, koordinasi dan keselamatan.',6:'Rencana kebugaran pribadi: tujuan, kesiapan, frekuensi/durasi/intensitas, pemulihan dan evaluasi.',7:'Kesehatan reproduksi sesuai usia: pubertas, kebersihan, fasilitas, batas tubuh, dukungan dan informasi tepat.',8:'Pencegahan risiko dan pertolongan awal sederhana: keselamatan lokasi, bantuan, batas tindakan dan pencatatan.'}}
def foundations(s,n):return FOUNDATIONS.get(s,{}).get(str(n),[])
def read_new(path,s,n,basic=False):
 items=[];context=None;case=0;digest=hashlib.sha256(path.read_bytes()).hexdigest()
 for lineno,line in enumerate(path.read_text().splitlines(),1):
  if not line or line.startswith('#'):continue
  if line.startswith('@ '):context=line[2:].replace('\\n','\n');case+=1;continue
  parts=line.split('|');assert len(parts)==7,(path,lineno)
  level,prompt,answer,b,c,d,why=parts;assert level in('e','m','h')and len({answer,b,c,d})==4
  assert basic or(level=='h'and context)
  items.append({'difficulty':{'e':'mudah','m':'sedang','h':'sulit'}[level],'prompt':(context+'\n\n'if context else'')+prompt,'answer':answer,'wrong':[b,c,d],'explanation':why,'source':{'kind':'baru','subject':s,'grade':'sd_6','material':n,'skill':ALIGNMENT[s][n],'authoring_file':str(path.relative_to(ROOT)),'authoring_file_sha256':digest,'case':case,'line':lineno}})
 if not basic:assert len(items)==40 and case==8,(path,len(items),case)
 return items
def merged(s,n):
 items=foundations(s,n).copy();p=HERE/f'{s}-{n:02}-dasar.txt'
 if p.exists():items+=read_new(p,s,n,True)
 items+=read_new(HERE/f'{s}-{n:02}.txt',s,n)
 assert Counter(q['difficulty']for q in items)=={'mudah':30,'sedang':30,'sulit':40},(s,n,Counter(q['difficulty']for q in items))
 return sorted(items,key=lambda q:['mudah','sedang','sulit'].index(q['difficulty']))
def build(s,n):
 folder=destination(s,n);assert not(folder/'import-receipt.json').exists(),'Published package frozen'
 from images import make,decorate
 make(s,n);items=merged(s,n);decorate(s,n,items);shared=len(foundations(s,n))
 folder=export(s,n,items,[ALIGNMENT[s][n],f'{100-shared} baru dan {shared} dasar terkurasi dengan ID bersama; isi dan versi sumber tetap.','40 sulit baru dalam delapan kasus; kesulitan editorial belum dikalibrasi peserta atau seleksi lomba tertentu.','Urutan tahunan aplikasi Fase C, bukan bab nasional baku per kelas; pilihan ganda melengkapi praktik.'])
 (folder/'AUTHORING.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
 review=json.loads((folder/'review.json').read_text());review['date']='2026-11-23';(folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':
 import sys
 if len(sys.argv)>2:build(sys.argv[1],int(sys.argv[2]))
 else:
  for s in SUBJECTS:
   for n in range(1,9):build(s,n)
