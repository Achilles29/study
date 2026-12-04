from core import *
from collections import Counter
from package import export
from images import decorate
import re,unicodedata

def normalized(t):return' '.join(unicodedata.normalize('NFC',re.sub(r'\[GAMBAR:[^]]+\]','',t)).split())
def candidates():
 result={str(g):{s:{str(n):[]for n in range(1,9)}for s in SUBJECTS}for g in[8,9]}
 for name in ['MATH8','MATH9','SCIENCE8','SCIENCE9','LANGUAGE8','LANGUAGE9']:
  data=json.loads((HERE/(name+'-NEW.json')).read_text())
  for g,subjects in data.items():
   for s,mats in subjects.items():
    for n,a in mats.items():result[g][s][n]+=a
 return result

def run():
 base={8:json.loads((HERE/'G8-RETAINED.json').read_text()),9:json.loads((HERE/'G9-FOUNDATIONS.json').read_text())};new=candidates();removed={e['id']for e in json.loads((HERE/'REPLACEMENT-PLAN.json').read_text())};seen={8:{normalized(q['prompt'])for i,q in LIVE.items()if i not in removed and any(s['grade']=='smp_8'for s in q['scopes'])},9:{normalized(q['prompt'])for q in LIVE.values()if any(s['grade']=='smp_9'for s in q['scopes'])}};records=[]
 for g in[8,9]:
  for s in SUBJECTS:
   for n in range(1,9):
    items=base[g][s][str(n)].copy();c=Counter(q['difficulty']for q in items)
    for q in new[str(g)][s][str(n)]:
     level=q['difficulty']
     if c[level]>={'mudah':30,'sedang':30,'sulit':40}[level]:continue
     key=normalized(q['prompt']);assert key not in seen[g],(g,s,n,q['source'],key[:180]);seen[g].add(key);items.append(q);c[level]+=1
    assert c=={'mudah':30,'sedang':30,'sulit':40},(g,s,n,c)
    items.sort(key=lambda q:['mudah','sedang','sulit'].index(q['difficulty']));decorate(g,s,n,items)
    p=export(g,s,n,items,['Kelas8: revisi terpisah, paket awal tidak ditimpa. Kelas9: tahap tiga mapel prioritas.','Soal pakai ulang dinyatakan sebagai prasyarat dan dicatat ID/versinya.','Kasus, testlet dan varian disediakan terbuka; tingkat sulit editorial belum dikalibrasi peserta kompetisi.','Kelas9 Matematika materi2–3 adalah pengayaan transisi Fase E; tidak diklaim tuntutan wajib CP Fase D.'])
    save(p/'AUTHORING.json',items);records.append(dict(grade=g,subject=s,material=n,folder=str(p.relative_to(ROOT)),questions=100,new=sum('existing'not in q for q in items),reused=sum('existing'in q for q in items)))
 save(HERE/'BUILD.json',records);print('Built',len(records),'new',sum(r['new']for r in records),'reused',sum(r['reused']for r in records))
if __name__=='__main__':run()
