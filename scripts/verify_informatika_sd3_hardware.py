import csv,pathlib,itertools,collections,json
p=pathlib.Path('/www/wwwroot/study/docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/informatika-dan-literasi-digital/01-sistem-komputer-dan-periferal')
r=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));checks={}
def check(n,value,expected,answer):
 assert value==expected,(n,value,expected)
 q=r[n-1];assert q[q['kunci'].lower()]==answer,(n,'CSV differs',q[q['kunci'].lower()],answer)
 checks[n]={'result':value,'expected':expected}
def subsets(a):
 for k in range(len(a)+1):yield from itertools.combinations(a,k)
# Enumerate all purchases, including dominated choices.
dev=[(set('f'),2),(set('m'),2),(set('o'),2),(set('fm'),3),(set('mo'),3)]
cover=[sum(dev[i][1] for i in sub) for sub in subsets(range(5)) if set().union(*(dev[i][0] for i in sub))>=set('fmo')]
check(61,min(cover),5,'5 keping')
# One broken output branch under complete observations.
check(62,[f for f in ['X','Y','S'] if (f!='X' and f!='S' and f=='Y')],['Y'],'cabang Y')
valid=[]
for n in range(1,4):
 for boxes in itertools.combinations_with_replacement([(1,1),(2,0),(0,2)],n):
  if sum(a for a,b in boxes)>=3 and sum(b for a,b in boxes)>=3:valid.append(n)
check(63,min(valid),3,'3 kotak: P, Q, dan R')
# Enumerate stage schedules on an integer-minute grid, all jobs identical.
def two_stage_min(jobs,t1,t2,servers=1):
 best=999
 # First machine may run without delay because stage one never needs stage two resources.
 arrivals=[t1*(i+1) for i in range(jobs)]
 for assignment in itertools.product(range(servers),repeat=jobs):
  ends=[0]*servers
  for arrive,s in zip(arrivals,assignment):ends[s]=max(ends[s],arrive)+t2
  best=min(best,max(ends))
 return best
check(64,two_stage_min(3,3,2),11,'menit 11')
# Logical device identification from partial cable observations.
types=[(1,0),(0,1),(1,1)] # power,data
worlds=[w for w in itertools.permutations(types) if w[0][0] and not w[1][1] and w[2][1]]
check(66,worlds,[((1,1),(1,0),(0,1))],'A')
roles=[(True,False),(False,True),(True,True)]
worlds=[w for w in itertools.permutations(roles) if w[0][0] and w[1][1] and w[1][0] and w[2][1] and not(w[2][0] and w[0][1])]
check(67,[w.index((True,True)) for w in worlds],[1],'B')
check(68,3+2*4+3*3,20,'tepat muat tanpa ruang sisa')
check(69,two_stage_min(2,2,3)+1,9,'9')
stream=['depan P','belakang P','depan Q','depan R','belakang R']
check(70,stream[1::2],['belakang P','depan R'],'belakang P dan depan R')
# Decision tree lower bound and explicit signatures for P,Q,R.
sigs=[(1,0),(0,1),(1,1)]
check(71,len(set(sigs)),3,'2 uji')
worlds=[]
for badmic in ['A','B']:
 for badcable in ['X','Y']:
  obs=[(m!=badmic and c!=badcable) for m,c in [('A','X'),('B','X'),('A','Y'),('B','Y')]]
  if obs==[True,False,False,False]:worlds.append((badmic,badcable))
check(73,worlds,[('B','Y')],'mikrofon B dan kabel Y')
check(74,4>3,True,'paling banyak tiga hasil berbeda tidak dapat memberi tanda unik untuk empat kemungkinan')
old=[set('c'),set('m'),set('l')];new=[set('cm'),set('ml')]
solutions=[]
for t in new:
 for s in subsets(range(3)):
  if set().union(t,*(old[i] for i in s))>=set('cml'):solutions.append(1+len(s))
check(75,min(solutions),2,'2 tempat, memakai X+C atau A+Y')
cost={'camera':2,'cpu':3,'store':2,'screen':2,'speaker':2}
check(77,sum(cost[k] for k in ['camera','cpu','store','screen']),9,'aktifkan kamera, pemroses, penyimpanan, layar; total 9')
a,b=0,1;a=(a+1)%4;a,b=b,a;b=(b+2)%4
check(78,(a,b),(1,3),'timur dan barat')
check(79,(2+3,2+3*2),(5,8),'perlu lima lembar dan delapan sisi cetak; kurang satu lembar')
check(80,two_stage_min(3,2,4,2),10,'10')
check(81,[(dark,dark and not dark) for dark in [0,1]],[(0,0),(1,False)],'dua keluaran bersama itu tidak sesuai satu masukan sah pada aturan program baru')
T={'A':'old','B':'b'};S={};S['A']=T['A'];T['A']='new';S['B']=T['B'];del T['B'];T.clear()
check(82,S,{'A':'old','B':'b'},'A versi sebelum perubahan dan B')
g={'A':['B','layar'],'B':['S'],'tombol':['B']};todo=['tombol'];reach=set()
while todo:
 node=todo.pop()
 if node not in reach:reach.add(node);todo.extend(g.get(node,[]))
check(83,('S' in reach,'layar' in reach),(True,False),'mengirim datanya ke penyimpanan, tetapi tidak ke layar melalui peta ini')
store=collections.deque(maxlen=3)
for x in 'ABCD':store.append(x)
removed=store[0];check(84,(list(store),removed),(['B','C','D'],'B'),'B, C, D; berikutnya B terhapus')
check(86,[x for x in range(1,7) if x%2==0 and not x>=4],[2],'2')
check(87,(3-1+2,1+1+1),(4,3),'empat alat terpisah dapat memakai H, atau tiga alat termasuk gabungan dapat langsung ke papan')
# Two stations cannot share a box, enumerate disjoint allocations.
cap=[set('sp'),set('cs'),set('po')];alloc=[]
for left in subsets(range(3)):
 for right in subsets(range(3)):
  if set(left)&set(right):continue
  if set().union(*(cap[i] for i in left))>=set('sp') and set().union(*(cap[i] for i in right))>=set('co'):alloc.append(len(left)+len(right))
check(89,min(alloc),3,'3 alat: P untuk pos pertama, Q serta R untuk pos kedua')
# Loss of any one function must leave input and output.
funcs=[('keyboard','i'),('touch','i'),('screen','o'),('printer','o')];counts=[]
for sub in subsets(range(4)):
 if sub and all({'i','o'}<={funcs[i][1] for i in sub if i!=bad} for bad in sub):counts.append(len(sub))
check(91,min(counts),4,'keempatnya')
adj={'P':['Q'],'Q':['R'],'R':['P']};queue=collections.deque([('P',0)]);seen=set();distance=None
while queue:
 node,d=queue.popleft()
 if node=='R':distance=d;break
 if node in seen:continue
 seen.add(node);queue.extend((x,d+1) for x in adj[node])
check(92,distance,2,'P→Q lalu Q→R, dua penyambung')
q=['B','C','D'];q.remove('C');q.remove('D');q.insert(0,'D');q.insert(q.index('B'),'E');q.remove('B');q.append('C')
check(93,['A']+q,['A','D','E','C'],'A, D, E, C')
slots=[(max(a,2),min(b,8)) for a,b in [(0,4),(6,10)]]
check(94,max(b-a for a,b in slots),2,'belum ada; selang bersama terpanjang hanya 2 menit')
check(95,[dark and False for dark in [False,True]],[False,False],'laporan tidak cocok dengan aturan pada kedua kemungkinan P; nilai P saja tidak dapat membenarkannya')
F={'photo':True};T=F.copy();J=F|{'title':True};S=J.copy();S.clear();J.clear();F.clear()
check(96,T,{'photo':True},'foto tanpa judul dari T; judul perlu dimasukkan lagi')
check(98,len(list(itertools.product('PQ',repeat=3))),8,'8')
ports=['camera','keyboard','mic'];ports[0],ports[1]=ports[1],ports[0];ports[1],ports[2]=ports[2],ports[1]
check(99,ports,['keyboard','mic','camera'],'suara melalui 2 dan foto melalui 3, tanpa teks baru dari keyboard')
print(json.dumps({'models':len(checks),'question_numbers':list(checks),'scope':'Finite scenarios only; remaining semantic items read separately'},ensure_ascii=False))
