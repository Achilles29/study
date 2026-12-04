"""Verifikasi aspek tertentu, bukan pengganti pembacaan seluruh soal."""
from itertools import combinations,permutations,product
checks=[]
def check(n,a,b):
 assert a==b,(n,a,b)
 checks.append(n)
# 65: setiap pilihan kartu berukuran k harus memuat kedua jenis.
wet=set(range(5));dry=set(range(5,9));guaranteed=[]
for k in range(1,10):
 if all(set(s)&wet and set(s)&dry for s in combinations(range(9),k)):guaranteed.append(k)
check(65,min(guaranteed),6)
first=set(range(4));sizes=set()
for second in combinations(range(8),4):
 second=set(second)
 if first&second:sizes.add(len(first|second))
check(66,sizes,{4,5,6,7})
possible=[(a,b,c) for a,b,c in product(range(1,6),range(2,7),range(3,8)) if a+b+c==15]
check(69,{a for a,b,c in possible},{2,3,4,5})
parts=[]
for both,only_length,only_leaves in product(range(9),repeat=3):
 neither=2
 if both+only_length==5 and both+only_leaves==4 and both+only_length+only_leaves+neither==8:parts.append((both,only_length+only_leaves))
check(73,parts,[(3,3)])
check(77,[(b,c) for b in range(10) for c in (2,3) if 4+b+c==9 and b%2==0],[(2,3)])
check(78,len([order for order in permutations((2,3,4,5)) if order[-1]==5 and order[0]!=2]),4)
pairs=list(combinations('ABC',2));days=[]
for n in range(1,4):
 for schedule in product(pairs,repeat=n):
  counts={k:sum(k in pair for pair in schedule) for k in 'ABC'}
  if all(v>=2 for v in counts.values()):days.append(n)
check(79,min(days),3)
sessions={'P':(5,4),'Q':(3,2),'R':(4,3)};plans=[]
for n in (1,2):
 for subset in combinations(sessions,n):
  if sum(sessions[k][0] for k in subset)>=9:plans.append((sum(sessions[k][1] for k in subset),''.join(subset)))
check(80,min(plans),(7,'PR'))
check(81,{x for x in product(range(5,7),range(4,6),(4,)) if sum(x)==14},{(5,5,4),(6,4,4)})
unknown=[(a,b) for a,b in product(range(9),repeat=2) if a+b==50-40]
claims={4<=a<=6 and 4<=b<=6 for a,b in unknown}
after_read=max(sum(x[0]==a for x in unknown) for a,b in unknown)
check(85,(len(unknown),claims,after_read),(7,{False,True},1))
valid=[(p,q) for p,q in product(range(11),repeat=2) if p+q==10 and sum((p==4,q==6,p==5))==2]
check(87,valid,[(4,6)])
check(89,[x for x in range(9) if 2<=x<=4],[2,3,4])
raw=[1]*7+[0]*3
check(96,{sum(raw[i] for i in range(10) if i not in lost) for lost in combinations(range(10),2)},{5,6,7})
valid=[]
for monday in permutations((2,4,6)):
 wed=tuple(x+2 for x in monday)
 if monday[0]==4 and wed[2]==8:valid.append((monday,wed))
check(98,valid,[((4,2,6),(6,4,8))])
# 100: semua15pilihan empat petak untuk masing-masing dari tiga pengamat.
subsets=[set(s) for s in combinations(range(6),4)]
minimum=6;witness=None
for observations in product(subsets,repeat=3):
 repeated=sum(sum(p in s for s in observations)>1 for p in range(6))
 if repeated<minimum:minimum=repeated;witness=observations
check(100,minimum,3)
print(f'{len(checks)}/{len(checks)} pemeriksaan aspek lulus:',','.join(map(str,checks)))
