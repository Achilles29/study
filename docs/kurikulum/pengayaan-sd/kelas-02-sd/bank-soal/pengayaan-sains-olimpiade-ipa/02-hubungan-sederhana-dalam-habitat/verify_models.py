"""Sepuluh pemeriksaan terarah pada hitungan, jalur, dan alternatif. Tidak menggantikan pembacaan konsep habitat."""
from itertools import combinations,product
checks=[]
def ck(n,condition,detail):
 assert condition,(n,detail)
 checks.append((n,detail))
def subsets(xs):
 for n in range(len(xs)+1):yield from combinations(xs,n)
def routes(edges,start,goal):
 out=[]
 def visit(a,path):
  if a==goal:out.append(path);return
  for x,b in edges:
   if x==a and b not in path:visit(b,path+[b])
 visit(start,[start]);return out
E={('T','U'),('T','B'),('U','R'),('B','K'),('K','R')}
alloc=[]
for xU,yU,xB,yB in product(range(6),range(3),range(6),range(3)):
 if yU==0 and xU==4 and xB+yB==3 and xU+xB<=5 and yB<=2:alloc.append((xU,yU,xB,yB))
ck(63,alloc==[(4,0,1,2)],str(alloc))
cut=[]
for removed in subsets(list(E)):
 remain=E-set(removed)
 if not routes(remain,'T','R') and ('T','B') in remain and ('B','K') in remain:cut.append(removed)
ck(66,min(map(len,cut))==2,'Dua panah minimum sambil menjagaT-B-K.')
# Sore memiliki K/L dan dua individu lain, yang dapat memuatM.
possible={len(set('KLM')|{'K','L',*s}) for s in combinations('MNOP',2)}
ck(72,possible=={4,5},str(possible))
plans={'P':({'food','water'},4),'Q':({'water','shelter'},3),'R':({'food','shelter'},5)}
valid=[]
for ss in subsets(list(plans)):
 coverage=set().union(*(plans[k][0] for k in ss))
 if coverage=={'food','water','shelter'}:valid.append((sum(plans[k][1] for k in ss),ss))
ck(74,min(valid)==(7,('P','Q')),str(sorted(valid)))
plans={'X':({'B'},1),'Y':({'C'},2),'Z':({'B','C'},3)}
valid=[]
for ss in subsets(list(plans)):
 if set().union(*(plans[k][0] for k in ss))=={'B','C'}:valid.append((sum(plans[k][1] for k in ss),ss))
best=min(v for v,_ in valid);opts=[s for v,s in valid if v==best]
ck(80,best==3 and set(opts)=={('Z',),('X','Y')},str(opts))
plants={'P':{'nectar_day'},'Q':{'leafX'},'R':{'leafX','nectar_night'}}
valid=[ss for ss in subsets(list(plants)) if {'nectar_day','leafX'}<=set().union(*(plants[k] for k in ss))]
n=min(map(len,valid));best={ss for ss in valid if len(ss)==n}
ck(85,n==2 and best=={('P','Q'),('P','R')},str(best))
needs=[2*n for n in range(1,4)]
ck(87,max(needs)==6,'Jumlah ulat1..3 memberi kebutuhanX2/4/6; jaminanminimum6.')
new=E|{('U','K'),('B','R')};paths=routes(new,'T','R')
ck(95,len(paths)==4,str(paths))
base={frozenset(x) for x in [('A','D'),('D','B'),('D','C')]}
def reachable(edges):
 seen={'A'}
 for _ in range(4):
  for e in edges:
   if seen&e:seen|=e
 return seen
valid=[]
for edge in [('B','C'),('A','B'),('A','C'),('A','D')]:
 if all({'B','C'}<=reachable((base-{frozenset(closed)})|{frozenset(edge)}) for closed in [('D','B'),('D','C')]):valid.append(edge)
ck(98,valid==[('B','C')],str(valid))
missing={'P':{'water'},'Q':{'shelter'},'R':{'food','water'}}
possible=[]
for ss in combinations(missing,2):possible.append((sum(len(missing[x]) for x in ss),ss))
ck(100,min(possible)==(2,('P','Q')),str(possible))
for n,d in checks:print(f'{n}: PASS — {d}')
print(f'{len(checks)}/{len(checks)} pemeriksaan terarah lulus.')
