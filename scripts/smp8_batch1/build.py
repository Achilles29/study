from core import *
from collections import Counter
import re,unicodedata
from package import export
from images import decorate
ACTIVE_SUBJECTS=['matematika','ipa']
def normalized(t):return' '.join(unicodedata.normalize('NFC',re.sub(r'\[GAMBAR:[^]]+\]','',t)).split())
def run():
 found=json.loads((HERE/'FOUNDATIONS-DRAFT.json').read_text());report=[];seen=set()
 old=json.loads(Path('/root/backups/smp8-batch1-20261130/before.json').read_text());prior={normalized(q['prompt'])for q in old['questions']if any(s['grade']=='smp_8'for s in q['scopes'])}
 for s in ACTIVE_SUBJECTS:
  new=json.loads((HERE/('MATH-NEW.json'if s=='matematika'else'SCIENCE-NEW.json')).read_text())
  for n in range(1,9):
   p=destination(s,n);assert not(p/'import-receipt.json').exists(),'Published package frozen';items=found[s][str(n)].copy();counts=Counter(q['difficulty']for q in items)
   for q in items:
    key=normalized(q['existing']['prompt']);assert key not in seen|prior;seen.add(key)
   for q in new[str(n)]:
    d=q['difficulty'];key=normalized(q['prompt'])
    if counts[d]>={'mudah':30,'sedang':30,'sulit':40}[d]:continue
    assert key not in seen|prior,(s,n,q['source']);items.append(q);counts[d]+=1;seen.add(key)
   assert counts=={'mudah':30,'sedang':30,'sulit':40},(s,n,counts)
   items.sort(key=lambda q:['mudah','sedang','sulit'].index(q['difficulty']));decorate(s,n,items)
   export(s,n,items,['Rancangan tahunan kelas8 sesuai CP FaseD dan kurikulum aplikasi.','Desain dan varian serta sumber prasyarat dicatat. Label sulit belum dikalibrasi peserta olimpiade.','Pilihan ganda tidak menggantikan praktik dan penjelasan strategi. Model biologis bukan diagnosis atau saran kesehatan individual.']);save(p/'AUTHORING.json',items)
   report.append({'subject':s,'material':n,'folder':str(p.relative_to(ROOT)),'questions':100,'new':sum('existing'not in q for q in items),'shared':sum('existing'in q for q in items)})
 save(HERE/'BUILD.json',report);print('Built',len(report),'new',sum(x['new']for x in report),'shared',sum(x['shared']for x in report))
if __name__=='__main__':run()
