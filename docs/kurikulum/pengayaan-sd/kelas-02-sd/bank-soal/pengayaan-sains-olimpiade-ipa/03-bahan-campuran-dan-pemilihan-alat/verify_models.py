"""Sepuluh pemeriksaan terarah; konsep, kewajaran dan bahasa tetap dibaca terpisah."""
from itertools import combinations,product,permutations
checks=[]
def ck(n,ok,info):
 assert ok,(n,info)
 checks.append((n,info))
amounts=(1,3,5,7);holes=(2,4,6)
valid=[]
for k in range(4):
 for hs in combinations(holes,k):
  signatures={tuple(s<h for h in hs) for s in amounts}
  if len(signatures)==4:valid.append(hs)
ck(62,min(map(len,valid))==3,str(valid))
extra=[]
for caps in permutations((3,5)):
 for e in product(range(5),repeat=2):
  if all(c+x>=4 for c,x in zip(caps,e)):extra.append(sum(e))
ck(64,min(extra)==1,'Tambahanminimum1, kapasitasdi tempat3yangkurang.')
dissolved=min(8,5);retained=8-dissolved
ck(70,(retained,dissolved)==(3,5),'Garamtertahan3/hasilcairan5.')
feasible=[(2*x+4*y,x,y) for x,y in product(range(6),repeat=2) if 4*x+6*y>=10]
best=min(v[0] for v in feasible);plans={(x,y) for c,x,y in feasible if c==best}
ck(71,best==6 and plans=={(3,0),(1,1)},str(plans))
labels=('garam','pasir','besi')
possible=[s for s in permutations(labels) if all(a!=b for a,b in zip(s,labels)) and s[0]=='besi']
ck(75,possible==[('besi','garam','pasir')],str(possible))
waterP=7-(2+1);waterQ=8-4
ck(79,(waterP,waterQ)==(4,4),'MassaawalPmencakuplapisankering, air4/4.')
input2=12-5;solutions=[(r,p) for r,p in product(range(input2+1),repeat=2) if r+p==input2 and sum((r!=2,p!=9))==1]
ck(86,solutions==[(2,5)],str(solutions))
placements=[]
for row,col in product(range(2),range(3)):
 placements.append({(row+r)*4+col+c for r,c in product(range(2),repeat=2)})
valid_counts=[]
for mask in range(1<<len(placements)):
 picked=[placements[i] for i in range(len(placements)) if mask>>i&1]
 if all(not(a&b) for a,b in combinations(picked,2)):valid_counts.append(len(picked))
ck(95,max(valid_counts)==2,'Maksimumdua persegi2×2 pada4kolom3baris.')
possible=[h for h in range(1,11) if 2<h and not 4<h]
useful=[s for s in (1,2,3,4) if len({s<h for h in possible})==2]
ck(97,possible==[3,4] and useful==[3],f'lubang{possible},ujipembeda{useful}')
saltdown=4-1;wet=5+(1+4)
ck(99,(saltdown,wet)==(3,10),'Garambawah3, padatan+larutantertahanbasah10.')
for n,i in checks:print(f'{n}: PASS — {i}')
print(f'{len(checks)}/{len(checks)} pemeriksaan terarah lulus.')
