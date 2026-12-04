from core import *
from collections import Counter
from package import export
from new_images import decorate
import re,unicodedata

def normalized(t):return' '.join(unicodedata.normalize('NFC',re.sub(r'\[GAMBAR:[^]]+\]','',t)).split())
def candidates():
 out={s:{str(n):[]for n in range(1,9)}for s in SUBJECTS}
 for name in ['COMPUTATIONAL','LIFE','LANGUAGES','HISTORY','ARTS','DECISIONS','SOCIAL','ALIGNMENT','PRACTICAL']:
  for s,mats in json.loads((HERE/(name+'-NEW.json')).read_text()).items():
   for n,items in mats.items():out[s][n]+=items
 return out

def run():
 found=json.loads((HERE/'FOUNDATIONS.json').read_text());new=candidates();seen=set();report=[]
 baseline=json.loads(Path('/root/backups/smp8-remaining-20261201/before.json').read_text());prior={normalized(q['prompt'])for q in baseline['questions']if any(s['grade']=='smp_8'for s in q['scopes'])}
 for s in SUBJECTS:
  for n in range(1,9):
   items=found[s][str(n)]+new[s][str(n)];c=Counter(q['difficulty']for q in items);assert c=={'mudah':30,'sedang':30,'sulit':40},(s,n,c)
   for q in items:
    p=q['existing']['prompt']if'existing'in q else q['prompt'];key=normalized(p)
    assert key not in seen|prior,(s,n,q['source'],'duplicate',key[:160]);seen.add(key)
    assert not re.search(r'\{[A-Za-z_]\w*\}|PLACEHOLDER|Dengarkan:|Dini bercerita:',p),(s,n,q['source'])
   items.sort(key=lambda q:['mudah','sedang','sulit'].index(q['difficulty']))
   decorate(s,n,items)
   p=export(s,n,items,['Rancangan tahunan Fase D; paket mencampurkan prasyarat terkurasi dan soal pelengkap baru sesuai catatan asal.','Soal lama digunakan dengan ID dan versi asli; pemakaian ulang tidak dihitung sebagai ide baru.','Soal baru memakai kasus, testlet, dan varian yang tercatat. Kesulitan editorial belum dikalibrasi pada peserta olimpiade.','Asesmen pilihan ganda melengkapi, bukan menggantikan, praktik, proses kreatif, dan penjelasan strategi.'])
   save(p/'AUTHORING.json',items);report.append(dict(subject=s,material=n,folder=str(p.relative_to(ROOT)),questions=100,new=sum('existing'not in q for q in items),shared=sum('existing'in q for q in items)))
 save(HERE/'BUILD.json',report);print('Built',len(report),'new',sum(x['new']for x in report),'shared',sum(x['shared']for x in report))
if __name__=='__main__':run()
