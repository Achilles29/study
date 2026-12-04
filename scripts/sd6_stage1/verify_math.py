"""Independent recomputation: enumeration, exact fractions, grid unions, BFS and voxel faces.
No author module is imported. Certificates are compared to the separately calculated results.
"""
from fractions import Fraction as F
from itertools import product,combinations,permutations
from math import gcd,lcm,comb
from statistics import mean,median,multimode
from collections import deque,Counter
from pathlib import Path
import json,re
H=Path(__file__).resolve().parent
models={};details=[]
def M(n,c,*values):models[n,c]=values
pairs=[(a,b)for a in range(20,71)for b in range(a+1,71)if gcd(a,b)==6 and lcm(a,b)==180];assert len(pairs)==1
a,b=pairs[0];M(1,1,f'{a} dan {b}',a+b,a*b,gcd(a+b,a*b),sum(t%a==0 or t%b==0 for t in range(1,181)))
bells=[t for t in range(1000)if t%12==0 and t>=6 and(t-6)%18==0]
M(1,2,bells[0],next(t for t in bells if t>100),sum(t<=120 for t in bells),next(t for t in bells if t>24 and t%24==0),bells[2]//12+1)
g=gcd(gcd(72,96),120);M(1,3,g,'3 pensil, 4 penghapus, 5 penggaris',2*(72+96+120)//g,gcd(gcd(66,96),120),None)
ns=[v for v in range(201,400)if v%8==v%9==0 and sum(map(int,str(v)))==18];assert len(ns)==1
v=ns[0];M(1,4,v,int(str(v)[::-1])-v,v//24,v+lcm(8,9),max(t for t in range(201,1000)if t%72==0 and sum(map(int,str(t)))==18))
divs=[i for i in range(1,85)if 84%i==126%i==0];M(1,5,max(divs),84*126//max(divs)**2,max(i for i in divs if i<=20),len(divs),84*126//21**2)
sol=[v for v in range(101,300)if v%6==5 and v%8==7 and v%5==2];M(1,6,next(v for v in sol if v<200),1,gcd(sol[0]+1,120),len(sol),sol[1]-sol[0])
fives=[tuple(range(i,i+10,2))for i in range(1,226,2)if sum(range(i,i+10,2))==225];assert len(fives)==1
s=fives[0];M(1,7,max(s),sum(s[1:4]),gcd(*s),lcm(s[0],s[-1]),sum(range(s[-1]+2,s[-1]+12,2)))
pairs=[(a,b)for a in range(1,132)for b in range(a+1,132)if a+b==132 and gcd(a,b)==12];p=max(pairs,key=lambda t:lcm(*t));M(1,8,len(pairs),max(lcm(*p)for p in pairs),f'{p[0]} dan {p[1]}',min(lcm(*p)for p in pairs),None)
cap=F(24)/(F(2,3)*F(3,4));M(2,1,cap,cap/3,(cap*F(2,3))/4,F(1,2),(24+8)/cap)
p=200000*F(4,5)*F(9,10);M(2,2,p,(200000-p)/200000*100,200000*F(4,5),3*p-12000,p-200000*F(7,10))
M(2,3,500*F(2,5),500*F(3,5),F(500,1000),F(750,1000),750*F(3,5))
total=F(21)/(1-F(1,4)-F(2,5));M(2,4,total,total/4,total*F(2,5),F(1,4)/F(2,5),(total/4+2)/total)
a,b=F(3,5),F(7,8);mid=(a+b)/2;M(2,5,mid,b-a,'3/4',(b-a)/5,b+F(125,1000))
dana=F(18)/(F(3,5)*F(2,3)*F(3,4));M(2,6,dana,dana*F(2,5),dana*F(3,5)*F(1,3),dana*F(3,5)*F(2,3)*F(1,4),1-F(18)/dana)
from decimal import Decimal,ROUND_HALF_UP
round1=lambda s:F(Decimal(s).quantize(Decimal('.1'),rounding=ROUND_HALF_UP))
pitas=['1.21','1.22','1.23','1.24'];exact=sum(map(F,pitas));rounded=sum(map(round1,pitas));M(2,7,exact,rounded,exact-rounded,round1('1.25'),None)
p=(F(15,10)+F(3,10))/2;q=F(15,10)-p;M(2,8,p,q,p*q,p/q,100*p/F(15,10))
x,y=35*F(2,5),35*F(3,5);M(3,1,x,y-x,7*F(2,5),2*x-y,15*F(3,5))
M(3,2,F(32,10)*250,F(48,10)*250,(F(32,10)+F(48,10))*F(1,4),2+F(6,10),'1:12500')
packs=[(6*a+10*b,18*a+28*b)for a in range(25)for b in range(25)]
M(3,3,min(c for qty,c in packs if qty==30),min(c for qty,c in packs if qty>=20),min(c for qty,c in packs if qty>=16),max(qty for qty,c in packs if c<=60),F(28,10))
r1=F(6,2);r2=F(8,4);M(3,4,r1,r2,r1+r2-1,F(80)/(r1+r2-1),F(80)/(r1+r2))
L,W=5*400//100,3*400//100;M(3,5,L,L*W,2*(L+W),'10 cm × 6 cm',400**2)
M(3,6,'8:12:15',F(140,35)*12,F(140,35)*8,F(140,35)*15,(F(140,35)*15-F(140,35)*8)/2)
routes=list(set(permutations('EEENN')));through=0
for route in routes:
 a=b=0;seen=False
 for step in route:
  a+=step=='E';b+=step=='N';seen|=(a,b)==(1,1)
 through+=seen
M(3,7,5*50,len(routes),through,len(routes)-through,'1:5000')
M(3,8,next(n for n in range(100)if 10+2*n==3*n),min(10+2*8,3*8),min(10+2*15,3*15),max(n for n in range(100)if min(10+2*n,3*n)<=40),None)
M(4,1,next(n for n in range(100)if n*n>100),sum(n*n for n in range(1,8)),next(n for n in range(1,100)if n*n-(n-1)**2==17),10**2-7**2,sum(n*n for n in range(5,9)))
match=lambda n:4+3*(n-1)
M(4,2,match(12),max(n for n in range(1,50)if match(n)<=50),match(31),match(8)+match(12)-match(20),match(20)-match(7))
def machine(n,reversed=False):
 for i in range(3):n=(n+3)*2 if reversed else n*2+3
 return n
M(4,3,(2*2+3)*2+3,machine(2),next(n for n in range(30)if machine(n)==53),machine(2,True),machine(3)-machine(2))
def seq(v):
 out=[v]
 for i in range(1,10):out.append(out[-1]+4 if i%2 else out[-1]*2)
 return out
s=seq(3);M(4,4,s[6],s[8],next(i+1 for i,v in enumerate(s)if v>=100),sum(s[:5]),next(v for v in range(30)if seq(v)[4]==52))
k=F(39-3,4);M(4,5,k,7*k-2,25-2*k,6*k,abs(3*k+5-(2*k+14)))
def alternating(pos):return 2+3*((pos+1)//2-1)if pos%2 else 10*2**(pos//2-1)
M(4,6,alternating(9),alternating(10),alternating(7)+alternating(8),next(i for i in range(1,30)if alternating(i)==80),'17 dan 320')
s=('ABCCD'*500);M(4,7,s[2025],s[:2026].count('C'),s[:2030].count('D'),s[99:199].count('A'),next(i for i in range(1,200)if s[:i].count('C')==25))
chairs=[8+2*i for i in range(30)];M(4,8,chairs[11],sum(chairs[:10]),chairs.index(40)+1,sum(chairs[6:10])-sum(chairs[:4]),sum(chairs[:11]))
def rect(x,y,w,h):return{(i,j)for i in range(x,x+w)for j in range(y,y+h)}
def perimeter(cells):return sum((x+dx,y+dy)not in cells for x,y in cells for dx,dy in[(1,0),(-1,0),(0,1),(0,-1)])
L=rect(0,0,12,10)-rect(8,7,4,3);notch=rect(0,0,12,10)-rect(4,7,4,3)
M(5,1,len(L),perimeter(L),perimeter(notch),12*10+4*3,F(len(L),9))
outer=18*14;inner=14*10;M(5,2,outer-inner,2*(14+10),2*(18+14+14+10),outer-16*12,2*(outer-inner))
a=rect(0,0,8,6);b=rect(5,2,6,5);M(5,3,len(a|b),len(a&b),perimeter(a|b),len(a^b),len(a)+len(b)-len(a|b))
M(5,4,12*5+F(12*9,2),12+5+15+5+9,F(12*9,2),12*7+F(12*9,2),2*12)
M(5,5,100-36,(100-36)*5**2,4*10*5,4*6*5,4*(10+6)*5)
u=rect(0,0,14,10)-rect(4,3,6,7);M(5,6,len(u),perimeter(u),2*4*7,14*3,14*10-6*5)
sizes=[(a,18-a)for a in range(9,18)];areas=[a*b for a,b in sizes];M(5,7,max(areas),max(a*b for a,b in sizes if a!=b),min(areas),sum(a%3==b%3==0 for a,b in sizes),'12 cm dan 6 cm')
paths=20*2+16*3-2*3;M(5,8,paths,20*16-paths,F(paths)/F(1,4),2*3,paths-2*3)
M(6,1,12*10*6,F(5*4*3,12*10),6+F(5*4*3,120),F(720+120,120),12*10*12)
paint=Counter(sum(v in(0,4)for v in cell)for cell in product(range(5),repeat=3));M(6,2,paint[3],paint[2],paint[1],paint[0],paint[2]+paint[3])
va=4*6*10;M(6,3,va,F(va,8*5),2*va,(4//2)*(6//2)*(10//2),None)
M(6,4,sum(i*i for i in range(1,5)),sum(i*i for i in range(1,6)),5*5,sum(i*i for i in range(1,5))*2**3,4*2)
capacity=(12-2)*(10-2)*(8-1);M(6,5,capacity,12*10*8,12*10*8-capacity,F(capacity,2),capacity)
pieces=12//2*(8//2)*(6//2);surface=2*(12*8+12*6+8*6);M(6,6,pieces,12*8*6,gcd(12,8,6),pieces*6*2**2,pieces*6*2**2-surface)
water=30*20*15*F(4,5);cap=25*12*40;M(6,7,water,water/(25*12),cap,cap-water,25*12*30-water)
triples=[(a,b,c)for a in range(1,13)for b in range(1,a+1)for c in range(1,b+1)if a+b+c==12];M(6,8,max(a*b*c for a,b,c in triples),min(a*b*c for a,b,c in triples),max(a*b*c for a,b,c in triples if 2 in(a,b,c)),max(a*b*c for a,b,c in triples if len({a,b,c})==3),len(triples))
M(7,1,'(7,4)','(2,4)',2*(5+3),5*3,comb(8,3));M(7,2,'(7,2)','(5,5)','R','(9,1)','P saja')
# Fold the net by propagating 3-D face axes, independently of the author's opposite-face list.
net={'A':(0,1),'B':(1,1),'C':(2,1),'D':(3,1),'E':(1,0),'F':(1,2)};orient={'B':((1,0,0),(0,1,0),(0,0,1))};todo=['B'];neg=lambda v:tuple(-i for i in v)
while todo:
 label=todo.pop();x,y=net[label];right,up,normal=orient[label]
 for other,(xx,yy)in net.items():
  delta=xx-x,yy-y
  if other in orient or sum(map(abs,delta))!=1:continue
  axes={(1,0):(neg(normal),up,right),(-1,0):(normal,up,neg(right)),(0,1):(right,neg(normal),up),(0,-1):(right,normal,neg(up))}[delta]
  orient[other]=axes;todo.append(other)
opposite=lambda k:next(l for l in net if orient[l][2]==neg(orient[k][2]))
M(7,3,opposite('B'),opposite('A'),opposite('E'),None,7-3)
def vox_surface(cubes):return sum(tuple(p[i]+step[i]for i in range(3))not in cubes for p in cubes for step in[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)])
heights={(1,1):2,(2,1):1,(3,1):3,(1,2):1,(2,2):4,(3,2):2};cubes={(x,y,z)for(x,y),h in heights.items()for z in range(h)}
M(7,4,len(cubes),len(heights),'2,4,3','3 dan 4',vox_surface(cubes))
def bfs(start,end,blocked=set(),miny=0):
 dist={start:0};count={start:1};todo=deque([start])
 while todo:
  p=todo.popleft()
  for dx,dy in[(1,0),(-1,0),(0,1),(0,-1)]:
   v=p[0]+dx,p[1]+dy
   if not(0<=v[0]<=4 and miny<=v[1]<=4)or v in blocked:continue
   if v not in dist:dist[v]=dist[p]+1;count[v]=count[p];todo.append(v)
   elif dist[v]==dist[p]+1:count[v]+=count[p]
 return dist[end],count[end]
dist,cnt=bfs((1,1),(3,1),{(2,1)});M(7,5,dist,cnt,bfs((1,1),(3,1),{(2,1)},1)[1],bfs((1,1),(2,3),{(2,1)})[0]+bfs((2,3),(3,1),{(2,1)})[0],'2 petak utara')
layouts=[(a,b,c,d)for a,b,c,d in product(range(1,5),repeat=4)if max(a,c)==3 and max(b,d)==2 and max(a,b)==2 and max(c,d)==3];M(7,6,min(map(sum,layouts)),max(map(sum,layouts)),next(iter({v[2]for v in layouts})),next(sum(v)for v in layouts if v[1]==1),len(layouts))
M(7,7,'6 cm, 4 cm, 3 cm',6*4*3,4*(6+4+3),2*(24+18+12),None)
cubes=set(product(range(1,4),range(1,3),range(1,3)))-{(3,2,2)};M(7,8,len(cubes),len({(x,y)for x,y,z in cubes}),len({(x,z)for x,y,z in cubes}),len({(y,z)for x,y,z in cubes}),vox_surface(cubes))
M(8,1,4*7+6*12,F(4*7+6*12,10),11*11-100,None,F(6*12-17,5))
data=[2]*3+[4]*2+[6]*5;M(8,2,len(data),mean(data),median(data),multimode(data)[0],max(data)-min(data))
balls='RRRBBG';draws=[(balls[a],balls[b])for a in range(6)for b in range(6)if a!=b];prob=lambda test:F(sum(test(*x)for x in draws),len(draws));M(8,3,prob(lambda a,b:a==b=='R'),prob(lambda a,b:'B'in(a,b)),prob(lambda a,b:a!=b),prob(lambda a,b:'G'in(a,b)),F(3,6)**2)
draws=list(product(range(1,7),repeat=2));M(8,4,prob(lambda a,b:a+b==7),prob(lambda a,b:a*b%2==0),prob(lambda a,b:abs(a-b)==1),prob(lambda a,b:6 in(a,b)),prob(lambda a,b:(a+b)%2==1))
data=[4,5,5,6,30];M(8,5,mean(data),median(data),mean(data[:-1]),mean([4,5,5,6,10]),None)
M(8,6,50-40,F(50-40,40)*100,F(50-35,40-35),None,F(50-40,10));M(8,7,12+11-18,18-11,18-12,20-18,F(12+11-18,20))
p1=F(1,2)*F(1,2)+F(1,2)*F(3,4);p2=F(4,6);M(8,8,p1,p2,F(3,4),F(1,3)*F(1,2)+F(2,3)*F(3,4),p2-p1)
# Basic prerequisite calculations, independently solved from the printed questions.
B={3:{3:F(20,4),4:F(18,6),5:4*3,6:F(12,3),7:2*100,8:F(3*1000,100),9:F(15,5)*2,10:F(3,10),12:5,14:F(1,5)*100,15:F(6,2),16:F(200,100),18:F(6,2),19:4*2,20:F(30,5)*3,21:7*4,23:F(1,6),24:F(4*50,100),25:F(10,5),26:F(10,2)*5,31:F(64,8)*5,32:F(24,4)*10,33:F(28,4)*9,34:F(64,8)*5,35:F(81,9),36:F((24+16)*75000,10*100000),37:F(6*50000,100000),40:F(15)/F(15,10),41:10*F(25,10),42:min(3*20,2*24+6),43:F(10,2)*7,44:40-F(40,8)*5,45:F(28,4)*7,46:40*20,48:min(2+3*3,4*3),49:F(12,3)*7,52:2,53:2*3*60,54:F(84-12,6),57:F(54,10)*F(2500,5000)},5:{1:8*5+4*3,2:10*8-2*3,3:2*(4+4+6),4:7*6-3*2,5:20+18-6,6:100**2,7:F(6*4,2)+6*2,8:2*(14+4)-2,9:2*(12+10+10+8),11:2*(10+8)+2*3,12:2*(5+3+4),13:16*12-12*8,14:24*2+18*3-2*3,15:8*8-10*6},6:{1:4**3,2:3*5*2,3:2*1000,4:12*5,5:F(96,24),6:3*8,7:2**3,8:F(750,1000),9:20+36,10:5**3,11:48*1000,12:4*3*5,13:2**3,16:6*4*3-8,17:6*3*2,18:(6//3)**3,19:40*3,20:5+F(600,20*10),22:F(8*5*6,2),23:(10-2)*(8-2)*(6-1),24:next(v for v in range(1,20)if v**3==216),25:2*4*4*3,26:F(2400,6),27:F(45,9),28:3*4*5*2**3,29:8**3-6**3,30:F(30,15)},7:{3:6,6:6-1,7:7-1,13:4*5,20:(6-1)*(4-1),21:2*(6-1+4-1),22:7-3+5-2,26:2+1+3,27:(3+4)*2,28:6*3**2,30:max(1,3)+max(2,1),35:bfs((0,0),(2,0),{(1,0)})[0]}}
certs={(r['material'],r['case'],r['offset']):r for r in json.loads((H/'MATH-AUTHOR-CERTIFICATES.json').read_text())};basiccert={(r['material'],r['new_basic_index']):r for r in json.loads((H/'MATH-BASIC-CERTIFICATES.json').read_text())}
def norm(t):return re.sub(r'\s+','',t)
def num(t,unit):
 assert not unit or t.endswith(unit),(t,unit)
 t=t[:-len(unit)]if unit else t
 return F(t.strip().replace(',','.'))
checked_numeric=set();checked_text=0;manual_concepts=[]
for n in range(1,9):
 case=offset=0
 for line in(H/f'matematika-{n:02}.txt').read_text().splitlines():
  if line.startswith('@'):case+=1;offset=0;continue
  fields=line.split('|');offset+=1;v=models[n,case][offset-1];key=n,case,offset
  if key in certs:
   assert v is not None,(key,'missing independent numeric result')
   cert=certs[key];assert F(str(v))==F(cert['value']),(key,v,cert)
   unit=cert['unit'];ans=num(fields[2],unit);wrongs=[num(t,unit)for t in fields[3:6]]
   assert ans==F(str(v)) and len(set([ans,*wrongs]))==4,(key,v,fields)
   checked_numeric.add(key)
  elif v is not None:assert norm(fields[2])==norm(str(v)),(key,v,fields[2]);checked_text+=1
  else:manual_concepts.append({'material':n,'case':case,'offset':offset,'answer':fields[2],'explanation':fields[6]})
assert len(checked_numeric)==len(certs)
for(n,i),cert in basiccert.items():
 fields=(H/f'matematika-{n:02}-dasar.txt').read_text().splitlines()[i-1].split('|');v=B[n][i]
 assert F(v)==F(cert['value'])==num(fields[2],cert['unit']),(n,i,v,fields)
 assert len(set([F(v),*[num(t,cert['unit'])for t in fields[3:6]]]))==4,(n,i,'equivalent option')
report={'status':'passed','independent_advanced_case_models':len(models),'advanced_questions':320,'advanced_numeric_matches':len(certs),'advanced_text_model_matches':checked_text,'advanced_concept_questions_read_again':manual_concepts,'basic_numeric_matches':len(basiccert),'methods':['bounded integer enumeration','exact fractions','independent packet search','sequence tracing','unit conversion','cell-union area and boundary edge count','3-D voxel exposed faces','BFS shortest routes and route counts','net folding via 3-D face axes','all legal height layouts','finite equiprobable dice/ball outcomes','weighted statistics'],'errors':[]}
(H/'MATH-VERIFICATION.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items()if k!='advanced_concept_questions_read_again'}))
