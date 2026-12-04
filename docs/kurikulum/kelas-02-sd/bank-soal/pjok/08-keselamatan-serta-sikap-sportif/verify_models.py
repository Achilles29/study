"""Pemeriksaan terarah pada 13 butir. Tidak menyatakan seluruh bahasa/etika telah dimodelkan."""
from itertools import product,permutations,combinations
checks=[]
def check(n,ok,detail):
 assert ok,(n,detail)
 checks.append((n,detail))
def routes(closed):
 out=[]
 def walk(r,c,path):
  if (r,c)==(2,3):out.append(path);return
  for dr,dc in [(1,0),(0,1)]:
   rr,cc=r+dr,c+dc
   if rr<3 and cc<4 and (rr,cc) not in closed:walk(rr,cc,path+[(rr,cc)])
 walk(0,0,[(0,0)]);return out
old=routes({(1,1)});new=routes(set())
check(63,len(old)==4,'Empat rute kanan/bawah menghindari B2.')
vals=[(c,d) for c,d in product(range(3),repeat=2) if 2+1+c+d==5 and c!=d]
check(68,vals==[(0,2),(2,0)],str(vals))
counts=[]
for a in range(64):
 for b in range(64):
  if a.bit_count()==b.bit_count()==4 and (a^b).bit_count()==2:counts.append(6-(a|b).bit_count())
check(71,set(counts)=={1},'Empat pemain/empat pencatat, tepat dua single-role: satu dari enam tanpa peran.')
alloc=[x for x in product(range(3),repeat=3) if sum(x)==2]
spread=lambda x:max(a+b for a,b in zip((3,2,1),x))-min(a+b for a,b in zip((3,2,1),x))
check(77,min(map(spread,alloc))==spread((0,1,1))==1,'Minimum1; satuB+satuC salah satu optimum, bukan satu-satunya.')
pairs=[(i,j) for i,j in combinations(range(4),2) if not(set(old[i][1:-1])&set(old[j][1:-1]))]
check(83,len(pairs)==2,str(pairs))
durations={len(p)-1+1 for p in old if (1,2) in p}
check(84,durations=={6} and 9-min(durations)==3,'Durasi6, mulai paling akhir3.')
possible=[p for p in product(range(3),repeat=3) if p.count(1)==1 and sum(p)==4]
check(85,not possible,'Tepat satu seri tidak memungkinkan total4.')
orders=[''.join(p) for p in permutations('ABCD') if p.index('A')<p.index('C') and p.index('D')==p.index('B')+1 and p[0]!='B']
check(86,orders==['ABDC','ACBD'],str(orders))
more=[a for a in product(range(5),repeat=3) if sum(a)==4 and all(2<=x+y<=3 for x,y in zip((1,2,1),a))]
check(87,len(more)==3,str(more))
check(93,len(new)-len(old)==6,'Sepuluh total dikurangi empat lama: enam tambahan.')
path=[(0,0),(0,1),(1,1),(1,2),(1,3),(2,3)]
fix=[]
for x in product(range(3),range(4)):
 p=path[:];p[3]=x
 if all(x!=(1,2) for x in p) and all((b[0]-a[0],b[1]-a[1]) in [(1,0),(0,1)] for a,b in zip(p,p[1:])):fix.append(x)
check(94,not fix,'Tidak ada satu petak pengganti B3 yang menyambung B2 keB4.')
vals={p.count(2) for p in product((1,2),repeat=4) if sum(p)==7}
check(95,vals=={3},'Tiga hasil sah bernilai2.')
ends={'PQ':max(1+4,2+2),'QP':max(1+2,2+4)}
check(96,ends=={'PQ':5,'QP':6},str(ends))
for n,s in checks:print(f'{n}: PASS — {s}')
print(f'{len(checks)}/{len(checks)} pemeriksaan terarah lulus.')
