"""Grade6 continuation: optional coding and AI, retaining source identities."""
from pathlib import Path
from collections import Counter
import json,hashlib
from package import export,destination,ROOT,MASTER_CODES
HERE=Path(__file__).resolve().parent;BACKUP=Path('/root/backups/sd6-stage4-20261124')
SUBJECTS=['koding-dan-kecerdasan-artifisial'];FOUNDATIONS=json.loads((HERE/'FOUNDATIONS.json').read_text())
ALIGNMENT={'koding-dan-kecerdasan-artifisial': {1: 'Dekomposisi masalah sekolah, tujuan, masukan-keluaran, ketergantungan, pembagian tahap, '
                                         'abstraksi dan pengujian solusi.',
                                      2: 'Algoritma, urutan, pengulangan, keadaan, batas langkah, syarat berhenti serta penelusuran '
                                         'kesalahan.',
                                      3: 'Pemrograman visual dengan kondisi: jika/selain itu, AND/OR/NOT yang dijelaskan, variabel, '
                                         'kejadian serta uji batas.',
                                      4: 'Data dan label: aturan kelas, konsistensi, ketidakpastian, keragaman, duplikasi dan pemisahan '
                                         'data uji.',
                                      5: 'Model AI sederhana: belajar dari contoh, prediksi, pola semu, kesalahan, batas penerapan dan '
                                         'pengujian.',
                                      6: 'Evaluasi keluaran AI: cocokkan sumber, hitung ulang, periksa cakupan, rujukan dan kelengkapan '
                                         'sebelum menggunakan.',
                                      7: 'Etika, privasi, kepengarangan, izin penggunaan yang dinyatakan, keterbukaan bantuan serta dampak '
                                         'keputusan.',
                                      8: 'Proyek solusi digital sekolah: kebutuhan pengguna, rancangan, uji cabang, pengelolaan data, '
                                         'perubahan versi dan evaluasi.'}}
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
 review=json.loads((folder/'review.json').read_text());review['date']='2026-11-24';(folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':
 import sys
 if len(sys.argv)>2:build(sys.argv[1],int(sys.argv[2]))
 else:
  for s in SUBJECTS:
   for n in range(1,9):build(s,n)
