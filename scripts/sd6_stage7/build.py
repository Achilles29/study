"""Grade6 continuation: science enrichment, retaining source identities."""
from pathlib import Path
from collections import Counter
import json,hashlib
from package import export,destination,ROOT,MASTER_CODES
HERE=Path(__file__).resolve().parent;BACKUP=Path('/root/backups/sd6-stage7-20261126')
SUBJECTS=['pengayaan-sains-olimpiade-ipa'];FOUNDATIONS=json.loads((HERE/'FOUNDATIONS.json').read_text())
ALIGNMENT={'pengayaan-sains-olimpiade-ipa': {1: 'Pertanyaan ilmiah, pengukuran dan ketelitian, kontrol faktor, ulangan nyata, sampel, hubungan dan batas bukti.', 2: 'Hubungan pernapasan, peredaran, pencernaan, saraf, gerak, pengaturan air dan pelepasan panas pada model aman; bukan diagnosis.', 3: 'Jaring makanan, komponen habitat, adaptasi, perubahan iklim dan konservasi memakai data serta konsekuensi antarspesies.', 4: 'Lintasan rangkaian tertutup, seri/paralel, sakelar, konduktor, kutub dan elektromagnet serta rancangan alat baterai aman.', 5: 'Sifat bahan, perubahan wujud, pelarutan, pemisahan dan massa pada batas sistem dengan mempertimbangkan ketelitian ukur.', 6: 'Rotasi/revolusi, siang-malam, posisi dan fase Bulan, gerhana, musim, skala serta batas model tata surya.', 7: 'Sumber dan alur energi, energi berguna, konservasi/efisiensi, pasokan berubah, penyimpanan dan dampak pilihan sumber daya.', 8: 'Penyelidikan lintas konsep fisika/biologi/bumi dengan model, data, penyebab alternatif, prediksi pembeda dan keputusan berbukti.'}}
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
 folder=export(s,n,items,[ALIGNMENT[s][n],f'{100-shared} baru dan {shared} dasar terkurasi dengan ID bersama; isi dan versi sumber tetap.','40 sulit baru dalam delapan kasus; kesulitan editorial belum dikalibrasi peserta atau seleksi lomba tertentu.','Pengayaan Project Pintar melengkapi IPAS; urutan tahunan bukan mapel Sains Olimpiade wajib nasional. Pilihan ganda melengkapi praktik aman.'])
 (folder/'AUTHORING.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
 review=json.loads((folder/'review.json').read_text());review['date']='2026-11-26';(folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':
 import sys
 if len(sys.argv)>2:build(sys.argv[1],int(sys.argv[2]))
 else:
  for s in SUBJECTS:
   for n in range(1,9):build(s,n)
