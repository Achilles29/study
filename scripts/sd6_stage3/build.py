"""Grade6 continuation: English, Pancasila and PJOK, retaining source identities."""
from pathlib import Path
from collections import Counter
import json,hashlib
from package import export,destination,ROOT,MASTER_CODES
HERE=Path(__file__).resolve().parent;BACKUP=Path('/root/backups/sd6-stage3-20261123')
SUBJECTS=['seni-musik','seni-rupa','seni-tari'];FOUNDATIONS=json.loads((HERE/'FOUNDATIONS.json').read_text())
ALIGNMENT={'seni-musik': {1: 'Analisis irama dan melodi: ketukan, durasi, jeda, kontur serta hubungan frasa dengan notasi yang dijelaskan.',
                2: 'Tempo dan dinamika: variasi bertahap/mendadak, aksen, karakter serta kendali antarperubahan.',
                3: 'Keragaman musik Nusantara: bunyi, cara memainkan, peran, konteks dan batas generalisasi budaya.',
                4: 'Latihan mandiri: tujuan teknik, pemecahan bagian, ketepatan, pemantauan dan kebiasaan aman.',
                5: 'Aransemen sederhana: mempertahankan identitas melodi sambil mengubah iringan, peran, tekstur dan bentuk.',
                6: 'Kolaborasi ansambel: masuk/akhir, keseimbangan bunyi, ketukan, respons dan koordinasi peran.',
                7: 'Pentas akhir: interpretasi, urutan artistik, penataan suara, kesiapan dan pemulihan yang direncanakan.',
                8: 'Evaluasi proses artistik: tujuan, bukti musikal, perbandingan versi, umpan balik serta revisi.'},
 'seni-rupa': {1: 'Analisis unsur/prinsip rupa: garis, bentuk, warna, gelap-terang, tekstur, ruang, penekanan dan keseimbangan.',
               2: 'Gambar ruang: tumpang tindih, ukuran relatif, pandangan, kedalaman dan perspektif sederhana.',
               3: 'Seni rupa lintas budaya: teknik, konteks, motif, pengamatan, atribusi dan karya adaptasi yang tepat.',
               4: 'Poster informatif: hierarki, kontras, ruang, hubungan gambar-teks, pembaca serta uji keterbacaan.',
               5: 'Eksperimen media: sifat bahan, teknik, uji terarah, transparansi, tekstur, daya rekat dan pilihan sesuai tujuan.',
               6: 'Karya tiga dimensi: volume, sisi, konstruksi, tumpuan, sambungan, bahan serta kesesuaian rancangan.',
               7: 'Portofolio proses: sketsa, uji, versi, keputusan, bukti perkembangan dan refleksi artistik.',
               8: 'Pameran akhir: kurasi, hubungan karya, ruang display, pencahayaan, label dan tanggapan pengunjung.'},
 'seni-tari': {1: 'Kajian tari daerah: gerak, bentuk penyajian, konteks budaya, sumber serta adaptasi yang diakui.',
               2: 'Gerak dan ekspresi: ruang, waktu, tenaga, arah, level, fokus dan hubungan dengan gagasan.',
               3: 'Eksplorasi iringan: bunyi internal/eksternal, ketukan, aksen, frasa, diam serta hubungan gerak-bunyi.',
               4: 'Perancangan koreografi: motif, pengembangan, urutan, pola lantai, formasi, transisi dan tujuan artistik.',
               5: 'Kolaborasi latihan: aba-aba, peran, pengamatan pasangan, koordinasi ruang/waktu dan inklusi.',
               6: 'Revisi gerak: mengenali kendala, mempertahankan gagasan, menyesuaikan teknik, ruang, transisi dan pengujian.',
               7: 'Pementasan akhir: kualitas gerak, jalur, orientasi penonton, kesiapan artistik dan pemulihan terencana.',
               8: 'Refleksi proses: pengamatan gerak, versi, bukti perubahan, alasan artistik serta sasaran lanjut.'}}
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
