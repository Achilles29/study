"""Pemeriksaan aspek terbatas; bukan bukti kecukupan bahasa/kesulitan seluruh soal."""
from itertools import product, combinations
from pathlib import Path
import hashlib,json
P=Path(__file__).parent
EXPECTED='9970f2eb3eb5fc3fb1d3734bb1fdab2799ef72402e94d9d98e00950f5b672f5c'
assert hashlib.sha256((P/'impor.csv').read_bytes()).hexdigest()==EXPECTED
results=[]
def check(n,actual,expected):
 assert actual==expected,(n,actual,expected)
 results.append({'number':n,'actual':actual,'expected':expected,'passed':True})
# Enumerasi pilihan belanja dan dana yang masih disimpan.
plans=[(2,1,2),(0,5,2),(3,0,2),(2,0,2)] # paket pensil,satuan,penghapus
check(61,[i+1 for i,(d,a,b)in enumerate(plans)if 2*d+a>=5 and b>=2 and 18-(3*d+2*a+3*b)>=4],[1])
check(62,[4-3,8-6],[1,2])
check(63,[3*3+2,2*5],[11,10])
check(64,12-5-3+3-4,3)
check(65,{'X':2+5-2,'Y_eligible':2+5>=8,'plain':2+5},{'X':5,'Y_eligible':False,'plain':7})
check(66,[b<8 for b in range(1,13)],[2*4>b for b in range(1,13)])
check(67,[(p,e,p+e)for p in range(1,11)for e in range(1,11)if 2*p+e==7 and 2*p+2*e==10],[(2,3,5)])
check(68,[(red,blue)for red in range(4)for blue in range(6)if red+blue==4 and 5-blue>=4],[(3,1)])
check(69,[min(2*s+5*b for s in range(5)for b in range(4)if s+3*b>=need)for need in [1,3]],[2,5])
check(70,[(b,m)for b in range(1,12)for m in range(1,12)if b+m==11 and b-m==1 and ((b!=6)+(m!=4)==1)],[(6,5)])
check(71,min(3+2*a for a in range(8)if 2*a>=4),7)
choices=[(2*s+5*k+8*b,s,k,b)for s,k,b in product(range(8),repeat=3)if s+3*k+5*b>=7]
low=min(c[0]for c in choices)
check(72,[list(x)for x in choices if x[0]==low],[[12,1,2,0],[12,2,0,1]])
check(73,sorted({11-(p+5)for p in range(1,10)if 4<p<7}),[0,1])
check(74,12-(12-2)//2,7)
amount=3;days=[]
for day in range(1,5):
 amount+=2
 if day==2:amount-=3
 days.append(amount)
check(75,days,[5,4,6,8])
# 76: small finite counterexamples illustrate the general all-red argument.
check(76,[all(c=='R'for c in ['R']*n)for n in [2,3,4,20]],[True]*4)
check(79,min(len(c)for n in range(1,6)for c in combinations([5,5,2,2,2],n)if sum(c)==9),3)
check(80,max(2*d+a for d in range(2)for a in range(12)if 6+3+3*d+2*a<=20),6)
check(81,[6+3>=8,6>=4 and 3>=4],[True,False])
check(82,min(4*a+5*b for a,b in product(range(5),repeat=2)if 3*a+4*b>=4 and 3*a+2*b>=2),5)
check(83,min(2*s+5*b for s,b in product(range(5),repeat=2)if s+2*b>=4),8)
check(84,[4+c-6 for c in [1,2,3]],[-1,0,1])
benih=[(5*(a+b),4*a+3*b-6,a,b)for a,b in product(range(4),repeat=2)if 4*a+3*b>=6]
check(85,list(min(benih)),[10,0,0,2])
check(87,[6+2,7+3],[8,10])
check(88,[list(sel)for sel in product([0,1],repeat=2)if all(10-3*sel[0]-2*sel[1]>=price for price in [4,6])],[[0,0],[0,1],[1,0]])
check(89,[sum([2,2,3,3,4])-2,sum([2,2,3,3,4])-1-1],[12,12])
check(90,sorted({tuple(sorted(c))for c in combinations([5,5,2,2],2)if sum(c)==7}),[(2,5)])
check(91,min(3*s+5*p for s,p in product(range(5),repeat=2)if s+2*p>=2)+2*3,11)
check(92,6+(5-2),9)
check(93,min(2*a+4*d+3 for a,d in product(range(5),repeat=2)if a+2*d>=1),5)
check(94,[(b,m)for b in range(1,13)for m in range(1,13)if b+m+3==12 and b>m>3],[(5,4)])
check(95,min(4*a+3*b for a in range(2)for b in range(5)if 3*a+2*b>=6),9)
check(96,[15-8-2-4,15-8-2-6],[1,-1])
check(97,min(6*a+4*b for a,b in product(range(5),repeat=2)if 3*a+2*b>=5),10)
def can_paint(start):
 balance=start
 for _ in range(3):
  if balance<5:return False
  balance-=5;balance+=3
 return True
check(98,min(n for n in range(16)if can_paint(n)),9)
check(99,[list(pair)for pair in combinations([2,3,5],2)if sum(pair)==10-2],[[3,5]])
check(100,min(6*p+7*q+3*r for p,q,r in product(range(5),repeat=3)if 2*p+q+2*r>=3 and p+2*q>=2),10)
print(json.dumps({'bounded_aspects':len(results),'results':results},ensure_ascii=False,indent=2))
