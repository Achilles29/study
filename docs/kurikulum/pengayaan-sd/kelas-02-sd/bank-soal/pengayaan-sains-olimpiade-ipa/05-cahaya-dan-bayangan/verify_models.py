"""Hanya aspek angka/aturan yang disebut, bukan audit seluruh makna soal."""
from itertools import product,combinations,permutations
checks=[]
def check(n,a,b):
 assert a==b,(n,a,b)
 checks.append(n)
check(62,6+5-8,3)
# 66: jaminan memakai nilai paling buruk dari setiap tempat.
places={'A':(5,6),'B':(4,7),'C':(6,9)}
possible=[(drop,k) for drop in range(9) for k,(first,second) in places.items() if first<=5 and second>=8-drop]
check(66,min(possible), (1,'B'))
samples={'P':(1,1,0),'Q':(1,0,0),'R':(0,0,0),'S':(0,0,1)}
check(69,[k for k,v in samples.items() if sum(x!=1 for x in v)==1],['P'])
cards={'P':({'A','B'},3),'Q':({'C','D'},3),'R':({'A','C'},2),'S':({'B','D'},5)}
valid=[(cards[a][1]+cards[b][1],a+b) for a,b in combinations(cards,2) if cards[a][0]|cards[b][0]==set('ABCD')]
check(74,min(valid),(6,'PQ'))
# 75: empat susunan yang tertulis, ukuran keseluruhan dari dua persegi panjang.
arrangements=[(3+2,max(6,4)),(6+2,max(3,4)),(3+4,max(6,2)),(max(3,2),6+4)]
check(75,[i for i,(w,h) in enumerate(arrangements) if w<=5 and h<=6],[0])
labels={'A':4,'B':7,'C':10};valid=[]
for x,y in combinations(labels,2):
 d=labels.copy();d[x],d[y]=d[y],d[x]
 if d['A']>d['B']>d['C']:valid.append(x+y)
check(77,valid,['AC'])
adds=[(x+y,x,y) for x,y in product(range(10),repeat=2) if 3*(2+x)==2*(4+y)]
check(78,min(adds),(4,2,2))
holes={'P':set('ABC'),'Q':set('ABD'),'R':set('BCD')}
check(80,[a+b for a,b in combinations(holes,2) if holes[a]&holes[b]==set('AB')],['PQ'])
# 83: seluruh16riwayat, cek tiap posisi terhadap batas.
paths=[]
for steps in product((2,-1),repeat=4):
 pos=1;valid=True
 for step in steps:
  pos+=step
  if not 1<=pos<=7:valid=False
 if valid and pos==7:paths.append(steps)
check(83,paths,[])
sizes={'P':4,'Q':6,'R':8}
check(89,[a+b for a,b in permutations(sizes,2) if sizes[a]<=6 and sizes[b]>=6],['PQ','PR','QR'])
valid=[]
for closed in 'ABC':
 a,b,c=(x!=closed for x in 'ABC')
 if not(a and b) and (b or c):valid.append(closed)
check(90,valid,['A','B'])
covered={'P':set(range(1,5)),'Q':set(range(3,7)),'R':set(range(5,9))};valid=[]
for counts in product(range(5),repeat=3):
 stack=[k for k,n in zip(covered,counts) for _ in range(n)]
 if stack and all(set().union(*(covered[k] for i,k in enumerate(stack) if i!=removed))==set(range(1,9)) for removed in range(len(stack))):valid.append((sum(counts),counts))
check(94,min(valid),(4,(2,0,2)))
end=[]
for steps in product((0,1),repeat=3):
 state=[1,0]
 for i in steps:state[i]=1-state[i]
 if state==[1,1]:end.append(steps)
check(98,(1,0,0) in end,True)
print(f'{len(checks)}/{len(checks)} pemeriksaan aspek lulus:',','.join(map(str,checks)))
