import csv,pathlib,itertools,json
p=(pathlib.Path(__file__).resolve().parents[1]/'docs/kurikulum/kelas-03-sd/bank-soal/matematika/05-pola-bilangan-dan-hubungan-operasi/impor.csv')
r=list(csv.DictReader(p.open(encoding='utf-8-sig')))
models={}
def check(n,expected):
 actual=r[n-1][r[n-1]['kunci'].lower()];assert actual==str(expected),(n,actual,expected);models[n]=actual
seq=[]
for k in range(1,10):seq += [k]*k
check(61,seq[22]);check(62,sum(v for v in seq[:23] if v%2))
v=2
for i in range(9):v += [3,5][i%2]
check(63,v)
v=20
for i in range(10):v += [-4,7][i%2]
check(64,v)
v=5
for i in range(9):v += [2,4,-1][i%3]
check(65,v)
v=0;count=0
while v<50:
 for x in [7,-3,2]:v+=x
 count+=1
check(66,count)
a=list(range(1,60,4));b=list(range(3,60,6));v=min(set(a)&set(b));check(67,f'urutan {a.index(v)+1} di A dan {b.index(v)+1} di B')
check(68,sum(set([2+5*i for i in range(8)])&set([1+3*i for i in range(8)])))
sol=[(x,y) for x in range(39) for y in range(39) if x+y==27 and 2*x+y==38];assert len(sol)==1;check(69,abs(sol[0][1]-sol[0][0]))
sol=[(a,b,c) for a,b,c in itertools.product(range(36),repeat=3) if a+b==35 and b+c==29 and a+c==32];assert len(sol)==1;check(70,sol[0][2])
sol=[(a,b) for a,b in itertools.product(range(53),repeat=2) if 2*a+b==52 and a+2*b==47];assert len(sol)==1;check(71,sum(sol[0]))
sol=[(a,b) for a,b in itertools.product(range(41),repeat=2) if a+b==40 and a-b==8];assert len(sol)==1;check(72,2*sol[0][1])
check(73,len([n for n in range(21) if n+9<25 and n-3>8]));check(74,len([n for n in range(31) if n+17<=40 and n-5>=12]));check(75,max(a+b-c+d for a,b,c,d in itertools.permutations([1,2,3,4])))
seq=[3+4*i for i in range(12)];seq=[v for i,v in enumerate(seq,1) if i not in [4,7]];check(76,seq[5])
seq=(['R','R','B','Y','B']*5)[:23];check(77,seq.count('R')-seq.count('B'))
seq=[5+3*i for i in range(32)];v=next(v for v in seq if v>40 and v%2==0);check(78,seq.index(v)+1)
v=3
for _ in range(7):
 for _ in range(4):v=1 if v==10 else v+1
check(79,v)
seq=list('ABCD'*9)[3:];seq=[s for s in seq if s!='B'];check(80,seq[9])
sol=[(x,y,z) for x,y,z in itertools.product(range(31),repeat=3) if 8+x+10==15+6+9==7+y+z==8+15+7==x+6+y==10+9+z==30];assert len(sol)==1;check(81,sol[0][2])
n=0
while 3+2*n+2+n<23:n+=1
assert 3+2*n+2+n==23;check(82,3+2*n)
check(83,next(2+3*i for i in range(30) if 2+3*i==5+2*i))
v=8
for _ in range(5):v=v+3 if v%2==0 else v-1
check(84,v)
sol=[n for n in range(1,21) if (n+5 if n%2==0 else n+2)==17];check(85,sum(sol))
seq=[]
for i in range(6):seq += [1+2*i,10+3*i]
check(86,sum(seq[10:12]));grid=[[2+3*c+4*row for c in range(3)] for row in range(3)];check(87,grid[0][0]+grid[0][-1]+grid[-1][0]+grid[-1][-1])
sol=[(a,b,c) for a,b,c in itertools.product(range(15),repeat=3) if a+b==9 and b+c==11 and a+c==14];assert len(sol)==1;check(88,max(sol[0]))
vals=[sum(range(1,i+1)) for i in range(1,11)];check(89,max(i for i,v in enumerate(vals,1) if v<=30))
seq=[2+3*i for i in range(8)];bad=[(a,b) for a,b in zip([2,5,8,12,14,17,21,23],seq) if a!=b];assert bad==[(12,11),(21,20)];check(90,'dua tindakan: 12 menjadi 11 dan 21 menjadi 20')
sol=[]
for n in range(29):
 v=n
 for _ in range(2):
  for op in [7,-3,7]:v+=op
 if v==28:sol.append(n)
assert len(sol)==1;check(91,sol[0]);check(92,len([i for i in range(12) if i%4<2 and i%3==0]))
v=2;i=1
while v<27:v += [2,3][(i-1)%2];i+=1
assert v==27;check(93,i)
check(94,sum(sum(range(2,i+2)) for i in range(1,5)))
seq=[9,12,15,18,21];seq=seq[1:]+[seq[-1]+3];check(95,sum(seq))
v=5
for i in range(6):v += [3,-1][i%2]
check(96,v);check(97,next(i+1 for i in range(10) if 3+2*i>20-(3+2*i)))
sol=[n for n in range(10,100) if n//10+n%10==9 and n-int(str(n)[::-1])==27];assert len(sol)==1;check(98,sol[0])
n=max(i for i in range(1,20) if 4+3*(i-1)<=30);check(99,f'{n} persegi dan {30-(4+3*(n-1))} stik')
check(100,next(i+1 for i in range(20) if 4+3*i>30-2*i))
print(json.dumps({'models':len(models),'all_passed':True,'answers':models},ensure_ascii=False,indent=2))
