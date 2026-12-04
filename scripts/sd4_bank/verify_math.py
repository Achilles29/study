"""Independent finite searches for the new contest-style mathematical claims."""
from itertools import permutations,combinations,product
from math import cos,sin,radians,acos,degrees
from pathlib import Path
import json,csv,collections
from package import ROOT,destination
checks=[]
def check(name,actual,expected):
 assert actual==expected,(name,actual,expected);checks.append({'model':name,'result':actual,'expected':expected,'ok':True})
def prime(n):return n>1 and all(n%d for d in range(2,n))
ps=[n for n in range(2,100)if prime(n)]
check('prima-pasangan-30',len([(a,b)for a,b in combinations(ps,2)if a+b==30]),3)
check('prima-jumlah20-hasilkali',max(a*b for a,b in combinations(ps,2)if a+b==20),91)
check('prima-tiga-faktor',len([n for n in range(1,31)if sum(n%d==0 for d in range(1,n+1))==3]),3)
check('prima-kembar-rentang',len([(a,b)for a,b in combinations(range(11,30),2)if prime(a)and prime(b)and b-a==2]),2)
check('prima-selisih4',len([p for p in range(2,20)if prime(p)and p+4<20 and prime(p+4)]),3)
solutions=[]
for a,b,c,d in permutations('1379'):
 x=int(a+b);y=int(c+d)
 if prime(x)and prime(y):solutions.append(x+y)
check('prima-kartu1379-maksimum',max(solutions),128)
check('prima-kartu0137-mustahil',sum(prime(int(a+b))and prime(int(c+d))for a,b,c,d in permutations('0137')if a!='0'and c!='0'),0)
check('prima-kelipatan6-plus1',max(n for n in range(1,20)if n%2==n%3==0 and prime(n+1)),18)
check('prima-ganjil-sampai20',len([n for n in range(1,21)if prime(n)and n%2]),7)
check('prima-tiga-berbeda-jumlah10',max(max(t)for t in combinations(ps,3)if sum(t)==10),5)
check('ukuran-maksimum-luas-keliling24',max(a*b for a in range(1,13)for b in range(1,13)if 2*(a+b)==24),36)
check('ukuran-minimum-keliling-luas48',min(2*(a+b)for a in range(1,49)for b in range(1,49)if a*b==48),28)
check('ukuran-kawat60-sisi-berbeda',max(a*b for a in range(1,30)for b in range(1,a)if 2*(a+b)==60),224)
def angle(a,b):
 v=(cos(radians(a)),sin(radians(a)));w=(cos(radians(b)),sin(radians(b)));dot=max(-1,min(1,v[0]*w[0]+v[1]*w[1]));return degrees(acos(dot))
for count,expected in [(8,8),(12,24)]:
 check(f'sinar-{count}-tumpul',sum(90+1e-7<angle(a*360/count,b*360/count)<180-1e-7 for a,b in combinations(range(count),2)),expected)
for step,expected in [(30,11),(20,30)]:
 check(f'semilingkaran-lancip-{step}',sum(angle(a,b)<90-1e-7 for a,b in combinations(range(0,181,step),2)),expected)
for n,total,expected in [(3,13,2),(3,8,1)]:
 check('jam-jumlah-'+str(total),sum(a+b==total and 90+1e-7<angle(a*30,b*30)<180-1e-7 for a,b in combinations(range(1,13),2)),expected)
for cols,rows,expected in [(4,2,30),(3,3,36)]:
 rectangles=[(l,r,t,b)for l in range(cols)for r in range(l+1,cols+1)for t in range(rows)for b in range(t+1,rows+1)];check(f'persegi-panjang-{cols}x{rows}',len(rectangles),expected)
for cols,rows,expected in [(4,3,20),(5,3,26)]:
 squares=[(x,y,k)for x in range(cols)for y in range(rows)for k in range(1,max(cols,rows)+1)if x+k<=cols and y+k<=rows];check(f'persegi-{cols}x{rows}',len(squares),expected)
for n,expected in [(3,3),(6,15)]:
 sequences=[]
 for seq in product([90,-45],repeat=n):
  heading=0
  for turn in seq:heading=(heading+turn)%360
  if heading==0:sequences.append(seq)
 check('robot-urutan-'+str(n),len(sequences),expected)
# Read every final CSV choice and count, not merely the authoring representation.
for n in range(1,9):
 p=destination('matematika',n);rs=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));assert len(rs)==100
 check('distribusi-'+str(n),dict(collections.Counter(r['kesulitan']for r in rs)),{'mudah':30,'sedang':30,'sulit':40})
 for i,r in enumerate(rs,1):assert len(set(r[k]for k in'abcd'))==4 and len(r['kunci'])==1 and r['kunci']in'ABCD',(n,i)
report={'date':'2026-11-17','status':'passed','checks':checks,'note':'Pencarian hingga menghasilkan saksi/semua kasus pada klaim prima, optimasi ukuran, sudut sinar, dan bangun. Bukan klaim seluruh pembahasan semantik dibuktikan otomatis.'}
p=ROOT/'docs/kurikulum/kelas-04-sd/bank-soal/matematika';(p/'VERIFIKASI-ARITMETIKA.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print('Independent checks passed:',len(checks))
