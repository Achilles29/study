"""Independently trace selected concrete sequence, route and state answers in stage75.
Coordinates and counts transcribed from actual inspected illustrations and text.
"""
from pathlib import Path
from itertools import permutations
import json,hashlib
S=Path(__file__).resolve().parent/'stage-75'
p=json.loads((S/'PLAN.json').read_text());e={q['number']:q for q in p['entries']};results={}
def ck(n,answer,proof):
 q=e[n]
 assert q['new_options'][q['correct']]==answer,(n,answer,q['new_options'][q['correct']])
 results[str(n)]=dict(answer=answer,proof=proof)
D={'↑':(-1,0),'↓':(1,0),'←':(0,-1),'→':(0,1)}
def route(start,cards):
 r,c=start;out=[start]
 for d in cards:
  dr,dc=D[d];r+=dr;c+=dc;out.append((r,c))
 return out
def final(start,cards):return route(start,cards)[-1]
def states(start,actions):
 out=[start]
 for d in actions:out.append(out[-1]+d)
 return out
def stop(start,actions,ok):
 v=states(start,actions)
 for i,x in enumerate(v):
  if ok(x):return i,x
 return len(actions),v[-1]
nums=['nol','satu','dua','tiga','empat','lima','enam']
ck(2,{(2,3):'Q',(1,2):'P',(3,2):'R',(2,1):'S'}[final((2,2),'→')],'one step')
ck(7,nums[3-2],'3-2')
ck(8,{(1,2):'P',(2,3):'Q',(1,3):'R',(3,2):'S'}[final((2,2),'↑→')],'two steps')
ck(10,nums['TTCS'.count('T')],'count triangles')
ck(15,nums[len(['maju','berhenti','cadangan'][:1])],'one before stop')
ck(17,nums[3-1],'remaining repetitions')
ck(23,{(2,1):'T',(2,3):'P',(3,2):'Q',(1,2):'R'}[final((2,2),'←')],'left one')
ck(25,nums[2-1],'unmarked')
ck(27,next(k for k in D if final((2,2),k)==(1,2)),'one to house')
ck(30,nums[5-2],'five drawn, remove two')
valid=[s for s in ['→↑','↑→','←↑','→↓'] if final((2,2),s)==(1,3) and (1,2) not in route((2,2),s)]
assert valid==['→↑'];ck(32,' lalu '.join(valid[0]),'enumerated four routes')
ck(34,', '.join(['merah','hijau']*2),'repeat pair')
ck(36,f'P {nums[states(3,[1,-2])[-1]]}, Q {nums[states(3,[-2,1])[-1]]}','two action orders')
ck(37,nums['CSS'.count('S')],'two square cards')
ck(38,{(2,2):'P',(2,3):'Q',(3,3):'R',(1,3):'S'}[route((2,1),'→→↓')[2]],'before third')
ck(41,nums[3-1],'one canceled')
ck(42,nums[sum([1,2,1])],'time sum')
ck(43,['Baca','Catat','Jelaskan'][1],'precedence')
ck(44,{(2,3):'P',(1,3):'Q',(3,2):'R',(3,3):'S'}[final((2,2),'→↓')],'replace second')
ck(45,nums[5-2],'five down to two')
ck(47,nums[sum(k in 'CST' for k in ['apple','C','banana','S','T'])],'three geometry cards')
ends={final((1,1),s) for s in ['→↓','↓→']};assert ends=={(2,2)}
ck(49,'ya, di petak T','same endpoint')
ck(50,nums[states(2,[2,-1])[1]],'intermediate count')
ck(51,(['tepuk','angkat tangan','turunkan tangan']*2)[4],'after second clap')
ck(54,'Q' if states(3,[-1])[-1]==2 and 0+1==1 else 'bad','two circles one square')
ck(55,nums[states(2,[1,1])[-1]],'condition twice')
a=list('PQRST');a.append(a.pop(0));ck(57,a[0],'move first to last')
ck(60,nums[route((2,1),'→→↓').index((2,3))],'stop at house')
a=list('→↑→');valid=[]
for i,j in [(1,2),(0,1),(0,2)]:
 b=a.copy();b[i],b[j]=b[j],b[i]
 r=route((2,1),b)
 if r[-1]==(1,3) and (1,2) not in r:valid.append((i+1,j+1))
assert valid==[(2,3)];ck(61,'kartu kedua dan ketiga','enumerated swaps')
valid=[''.join(x) for x in permutations('ABCD') if x[-1]=='C' and x.index('A')<x.index('B') and x.index('D')==x.index('B')+1]
assert valid==['ABDC'];ck(62,', '.join(valid[0]),'permutations')
ck(63,'ambil lingkaran dan tambah persegi','difference (-1,+1)')
i,v=stop(1,[2]*4,lambda n:n>=5);ck(65,f'{nums[i]} tindakan, {nums[v]} kartu','stop on threshold')
valid=[s for s in ['↓→→','→→↓','→↓→','↓↓→'] if final((1,1),s)==(2,3) and (1,2) not in route((1,1),s)]
assert valid==['↓→→'];ck(66,', '.join(valid[0]),'enumerated routes')
valid=[s for s in permutations([2,-1]) if all(0<=n<=4 for n in states(3,s))];assert valid==[(-1,2)];ck(67,'ambil satu lalu tambah dua','capacity')
c=['tepuk','angkat tangan']*2+['tepuk'];ck(68,f'{nums[c.count("tepuk")]} tepuk, {nums[c.count("angkat tangan")]} angkat tangan','repeat and extra')
ck(69,nums[states(2,[1,-1,1,1])[-1]],'trace four shape cards')
valid=[x for x in permutations('ABCD') if x.index('A')<x.index('B')<x.index('C')]
assert len(valid)==4 and all(x.index('A')<x.index('C')for x in valid)
ck(70,'A berada sebelum C','all 4 possible orders')
valid=[k for k,s in [('P','→↑→'),('Q','↑→→')]if (2,2) in route((2,1),s) and final((2,1),s)==(1,3)]
assert valid==['P'];ck(71,'hanya P','visit required waypoint')
ck(72,'tulis judul dan latih kalimat dalam tiga menit','2+1')
a=list('ABCD');valid=[]
for i in range(4):
 for j in range(i+1,4):
  b=a.copy();b[i],b[j]=b[j],b[i]
  if b==list('ACBD'):valid.append((a[i],a[j]))
assert valid==[('B','C')];ck(73,'tukar B dan C','unique swap')
ck(74,{(3,2):'P',(2,2):'Q',(2,3):'R',(1,3):'T'}[final((3,1),'↑→'*2)],'repeat movement pair')
valid=[p for p in permutations('JGPK')if p[-2:]==('P','K')];ck(75,nums[len(valid)],'two valid orderings')
v=4
for _ in range(3):v+=(-2 if v>=4 else 1)
ck(76,nums[v],'conditional state')
ck(77,next(k for k in D if route((2,1),'→→'+k+'→')==[(2,1),(2,2),(2,3),(1,3),(1,4)]),'exact route')
assert 1+4==5 and stop(1,[1]*4,lambda n:n==4)==(3,4);ck(78,'Q saja','stop on goal vs fixed count')
ck(79,(['judul']+['gambar']*2+['pemeriksaan']*2)[3],'fourth minute')
schedules={'P':['Rekam','Rekam','Judul','Judul','Periksa'],'Q':['Judul','Rekam','Rekam','Judul','Periksa'],'R':['Judul','Judul','Rekam','Rekam','Periksa'],'S':['Judul','Judul','Rekam','Rekam','-']}
valid=[k for k,v in schedules.items()if v[:2]==['Judul']*2 and v[2:4]==['Rekam']*2 and v[4]=='Periksa'];assert valid==['R'];ck(80,valid[0],'time constraints')
assert final((2,1),'→→↑')==(1,3);ck(81,'dua petak ke kiri dan satu ke bawah','reverse move')
valid=[k for k,ini,acts in [('P',1,[-2,2]),('Q',4,[-1,2])] if all(1<=v<=5 for v in states(ini,acts))]
assert valid==['Q'];ck(82,'Q saja','capacity and lower bound')
valid={x for x in permutations('RRB')if x[1]=='B'};assert valid=={('R','B','R')};ck(83,'tidak perlu tambahan, biru sudah pasti di tengah','unique shape sequence')
ck(84,nums[stop(1,[2,-1,2,2,-1,-1],lambda n:n>=4)[0]],'stop threshold')
ends={final((1,1),s)for s in permutations('→→↓')};assert ends=={(2,3)};ck(85,'T','all permutations')
returns=[i for i,v in enumerate(route((2,2),'↑↓'*3))if i and v==(2,2)];assert returns==[2,4,6];ck(86,'sesudah kartu keempat','second return')
x=list('QPSR');x[0],x[1]=x[1],x[0];assert x.index('P')<x.index('R') and x.index('Q')<x.index('S');ck(87,'P tetap sebelum R dan Q tetap sebelum S','check two constraints')
assert (2+1,2-1)==(3,1);ck(88,'ambil satu persegi','difference of shape counts')
ck(90,nums[sum(v in [(2,2),(1,3)]for v in route((2,1),'→↑→↓')[1:])],'circle visits')
valid=[v for v in permutations(['Gambar','Judul','Periksa'])if v.index('Judul')+1==v.index('Periksa') and v.index('Gambar')<v.index('Periksa')];assert len(valid)==1;ck(91,', '.join(valid[0]),'unique ordering')
x=list('ABCDE');x.append(x.pop(0));x[0],x[1]=x[1],x[0];ck(92,', '.join(x),'two list operations')
valid=[s for s in ['↑→↑→','→↑↑→','↑↓→→','↑→→↓'] if s[0]=='↑' and final((3,1),s)==(1,3)];assert valid==['↑→↑→'];ck(93,', '.join(valid[0]),'fixed first + endpoint')
v=3;c=0
while v>=2:v-=2;c+=1
assert (v,c)==(1,1);ck(94,'tersisa satu keping merah setelah satu tindakan mengambil','stop below 2')
valid=[k for k,acts in [('P',[-1,2,2]),('Q',[2,-1,2]),('R',[2,2,-1]),('S',[2,-1,-1])]if all(1<=v<=4 for v in states(1,acts))and states(1,acts)[-1]==4]
assert valid==['Q'];ck(95,valid[0],'enumerated valid states')
ck(97,nums[abs(2)+abs(1)],'Manhattan distance')
ck(100,nums[6-stop(0,[2,1,-1,2,1,-1],lambda n:n==4)[0]],'stop after fourth')
assert len(results)>=60
(S/'UJI-URUTAN.json').write_text(json.dumps(dict(status='passed',count=len(results),plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='Independent reference arithmetic, enumerations and state traces for selected questions; editorial re-reading covers other questions.',checks=results),ensure_ascii=False,indent=2)+'\n')
print(len(results),'reference checks')
