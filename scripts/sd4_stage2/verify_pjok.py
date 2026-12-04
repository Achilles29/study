"""Independent finite checks for new Grade 4 PJOK data and planning questions."""
from pathlib import Path
from itertools import combinations,permutations,product
from heapq import heappush,heappop
from fractions import Fraction
import json
ROOT=Path(__file__).resolve().parents[2];checks=[]
def check(name,a,b):
 assert a==b,(name,a,b);checks.append({'case':name,'result':a,'expected':b,'passed':True})
patterns=[p for p in product([6,8],repeat=4)if sum(p)==28]
check('empat-bagian-total28-semua-pola',len(patterns),6)
check('empat-bagian-total28-awal6',len([p for p in patterns if p[0]==6]),3)
check('estafet-urutan-AB-Csyarat',[''.join(p)for p in permutations('ABC')if p[0]!='A'and p.index('C')<p.index('B')],['CAB','CBA'])
check('estafet-total-dengan-dua-pergantian',7+8+9+2,26)
check('hasil-terbaik-sah',max([Fraction(4),Fraction(38,10),Fraction(45,10)])==Fraction(45,10),True)
check('jumlah-sah-bukan-terbaik',str(sum([Fraction(4),Fraction(38,10),Fraction(45,10)])),str(Fraction(123,10)))
def shortest(required,closed=False):
 edges=[('A','B',2),('B','C',3),('C','D',2),('A','D',3)];g={n:[]for n in 'ABCD'}
 for a,b,w in edges:
  if closed and set([a,b])==set(['B','C']):continue
  g[a].append((b,w));g[b].append((a,w))
 queue=[(0,'A',0,('A',))];best=None;paths=[]
 while queue:
  cost,node,stage,path=heappop(queue)
  if best is not None and cost>best:break
  if node=='D'and stage==len(required):best=cost;paths.append(''.join(path));continue
  for other,w in g[node]:
   nxt=stage
   if stage<len(required)and other==required[stage]:nxt+=1
   elif other in required[stage+1:]:continue
   if best is None or cost+w<=best:heappush(queue,(cost+w,other,nxt,path+(other,)))
 return best,sorted(paths)
check('rute-wajibBC',shortest('BC'),(7,['ABCD']))
check('rute-BCditutup',shortest('BC',True),(11,['ABADCD']))
check('rute-hanyaB-semua-minimum',shortest('B'),(7,['ABAD','ABCD']))
check('lempar-enam-percobaan',3*2,6)
check('jadwal-lempar-secara-lengkap',6*40+2*20,280)
check('rencana-pelaksanaan-sah',[3*3,3+2+3,2+2+1],[9,8,5])
u=set(range(6));pairs=[(set(a),set(b))for a in combinations(u,4)for b in combinations(u,5)]
check('rangkaian-dua-kriteria-batas',[min(len(a&b)for a,b in pairs),max(len(a&b)for a,b in pairs)],[3,4])
check('rangkaian-keenamgagalkeduanya',sorted({len(a&b)for a,b in pairs if 5 not in a and 5 not in b}),[4])
check('matras-tiga-giliran',3*2+2,8)
check('tiga-hitungan-sesudah-mantap',len(range(3,6)),3)
check('jadwal-pemanasan',2+3*2+1,9)
check('ruang-tiga-kelompok',3*3+2,11)
check('tiga-pasangan-satuayun',3*2+1,7)
check('waktu-ronde-AnaBeniCici',[3*2,2*3,4*1],[6,6,4])
check('alat-layak-setelah-perubahan',4-1,3)
report={'date':'2026-11-17','status':'passed','checks':checks,'limits':'Uji terbatas logika/hitungan model. Tidak membuktikan keterampilan fisik, diagnosis kesehatan, atau kalibrasi statistik kesulitan.'}
p=ROOT/'docs/kurikulum/kelas-04-sd/bank-soal/pjok/VERIFIKASI-INDEPENDEN.json';p.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print('PJOK independent finite checks:',len(checks),'passed')
