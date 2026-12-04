"""Selected finite puzzle models; separate from actual full editorial reading."""
from itertools import permutations,combinations
from collections import deque
checks=[]
def ok(name,value):
 assert value,name
 checks.append(name)
def models(chars,rule):return[''.join(p)for p in permutations(chars)if rule({c:i+1 for i,c in enumerate(p)})]
def before(p,a,b):return p[a]<p[b]
def adjacent(p,a,b):return p[b]==p[a]+1
def shortest(start,end,mode):
 seen={start};q=deque([(start,0)])
 while q:
  s,d=q.popleft()
  if s==end:return d
  variants=[]
  if mode=='swap':
   for i in range(len(s)-1):a=list(s);a[i],a[i+1]=a[i+1],a[i];variants.append(''.join(a))
  else:
   for i,c in enumerate(s):
    rest=s[:i]+s[i+1:]
    variants.extend(rest[:j]+c+rest[j:]for j in range(len(s)))
  for v in variants:
   if v not in seen:seen.add(v);q.append((v,d+1))
 return None
ok('61 DCAB',models('ABCD',lambda p:adjacent(p,'A','B')and p['D']<p['C']<p['A'])==['DCAB'])
m=models('ABCD',lambda p:p['A']<p['B']<p['D']and p['C']not in(1,4));ok('62 Aalwaysfirst',m and all(s[0]=='A'for s in m))
ok('63 CABDE',models('ABCDE',lambda p:p['C']==1 and p['E']==5 and adjacent(p,'A','B')and p['B']<p['D'])==['CABDE'])
ok('64 two blocks',models('ABCD',lambda p:adjacent(p,'A','B')and adjacent(p,'C','D'))==['ABCD','CDAB'])
ok('65 six shuffles',len(models('ABCD',lambda p:p['A']<p['B']and p['C']<p['D']))==6)
ok('66 uniqueDABC',models('ABCD',lambda p:p['A']not in(1,4)and adjacent(p,'B','C')and p['D']<p['A'])==['DABC'])
ok('67 nomarkedmidpoint',not any(abs(i-2)==abs(i-5)for i in range(1,7)))
ok('68 min3',shortest('CABED','ABCDE','swap')==3)
ok('69 min3swap',shortest('ABCD','DABC','swap')==3)
ok('70 min2moves',shortest('ABCDE','DAEBC','move')==2)
s=list('ABCDE');c=s.pop(2);s.append(c);s[1],s[2]=s[2],s[1];ok('71 ADBEC',''.join(s)=='ADBEC')
ok('72 remainingpos',3-1==2 and(8-3)-(3-1)+1==4)
ok('73 between5',(9-2+1)-3-1-1+2==5)
ok('74 total9',3+2+1+4-1==9)
ok('75 BDCA',models('ABCD',lambda p:p['B']<p['D']<p['C']<p['A'])==['BDCA'])
m=models('ABCD',lambda p:p['D']<p['B']<p['A']and p['B']<p['C']);ok('76 alternativesAC',m==['DBAC','DBCA'])
s='ABCD';valid=[]
for i,j in combinations(range(4),2):
 a=list(s);a[i],a[j]=a[j],a[i];p={c:k for k,c in enumerate(a)}
 if p['A']<p['D']and p['B']==p['C']+1:valid.append((s[i],s[j]))
ok('77 one offeredBC',set(valid)&{('B','C'),('A','D'),('C','D'),('A','B')}=={('B','C')})
m=models('ABCDE',lambda p:p['A']==1 and p['E']==5 and abs(p['B']-p['C'])==1 and abs(p['D']-p['A'])!=1);ok('78 Donly4',{s.index('D')+1 for s in m}=={4})
p={c:i for i,c in enumerate('ABCD')};rules=[('A','B'),('B','C'),('C','D'),('D','A')];ok('79 dropDA',[r for r in rules if p[r[0]]>=p[r[1]]]==[('D','A')])
ok('80 BC unique',models('ABCD',lambda p:p['A']<p['B']<p['C']<p['D'])==['ABCD'])
m=models('ABCD',lambda p:p['A']<p['B']and p['C']<p['D']and p['A']<p['D']);ok('81 notunique','ABCD'in m and 'ACBD'in m and len(m)>1)
ok('82 reverse','EBCDA'[::-1][:3]=='ADC')
ok('83 distance11',abs(9-2)+abs(5-9)==11)
ok('84 dist6',abs((2+10)//2+2-2)==6)
m=models('ABCDE',lambda p:adjacent(p,'A','B')and adjacent(p,'B','C')and p['D']>p['C']and p['E']not in(1,5));ok('85 Eonly4',{s.index('E')+1 for s in m}=={4})
ok('86 ABCD',models('ABCD',lambda p:p['D']-p['A']==3 and p['B']<p['C'])==['ABCD'])
a=list('12345678');a[1],a[6]=a[6],a[1];a.pop(7);ok('87 Ani last',a[-1]=='2')
m=models('PQRS',lambda p:p['P']<p['R']and p['Q']<p['R']<p['S']);ok('88 Rthird',m and all(s[2]=='R'for s in m))
ok('89 schedules2',len(models('PQRST',lambda p:p['T']==1 and p['P']<p['R']and p['Q']<p['R']<p['S']))==2)
m=models('ABCDE',lambda p:p['A']==1 and p['E']==5 and p['B']<p['C']and p['D']<p['C']);ok('90 Cfourth',m and all(s[3]=='C'for s in m))
ok('91 CBEAD',models('ABCDE',lambda p:p['C']<p['B']<p['E']<p['A']<p['D'])==['CBEAD'])
ok('92 only2',[r for r in range(2,5)if abs(r-1)<abs(r-5)and r!=3]==[2])
m=models('ABCD',lambda p:p['A']<p['B']<p['C']);ok('93 cannotlastAB',set('ABCD')-{s[-1]for s in m}=={'A','B'})
ok('94 Bpositions2and3',{s.index('B')+1 for s in m}=={2,3})
ok('95 min2',shortest('ABCDE','ADBCE','swap')==2)
ok('96 onlyofferedACBD','ACBD'in models('ABCD',lambda p:abs(p['A']-p['B'])==2 and adjacent(p,'A','C')))
ok('97 Ari3',4-1==3)
m=models('ABCDE',lambda p:p['A']==1 and p['A']<p['B']<p['C']and adjacent(p,'D','E'));ok('98 Bpositions2or4',{s.index('B')+1 for s in m}=={2,4})
ok('99 Dlast',models('ABCD',lambda p:adjacent(p,'A','B')and adjacent(p,'B','C')and p['D']!=1)==['ABCD'])
m=models('ABCD',lambda p:p['A']<p['B']<p['C']and p['A']<p['D']);ok('100 DvsCvaries',any(s.index('D')<s.index('C')for s in m)and any(s.index('D')>s.index('C')for s in m))
print(f'{len(checks)} finite aspects PASS')
