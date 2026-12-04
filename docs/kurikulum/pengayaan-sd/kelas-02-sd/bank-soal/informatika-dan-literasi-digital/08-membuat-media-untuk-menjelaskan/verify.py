"""Selected finite aspects; no claim to certify all prose or difficulty."""
from itertools import permutations, combinations,product
from functools import lru_cache
checks=[]
def ok(n,p):
 assert p,n
 checks.append(n)
orders=[x for x in permutations('PQRS') if x[0]=='S' and x[-1]=='P' and x.index('Q')<x.index('R') and x.index('P')==x.index('R')+1];ok(62,orders==[tuple('SQRP')])
parts={'P':{'activity','day'},'Q':{'place'},'R':{'activity'},'S':{'color'}};target={'activity','day','place'};ok(63,[x for x in combinations(parts,2) if target<=set().union(*(parts[z]for z in x))]==[('P','Q')])
ok(64,12-sum([2,4,5,1])==0)
ok(66,3*2-2*2==2)
ok(67,2*2>3*1 and 2*2==4 and 3*1==3)
original={'P':'Q','Q':'R','R':'Q'}
def path(graph):
 seen=[];at='P'
 while at not in seen:
  seen.append(at)
  if at=='S':return seen
  at=graph[at]
 return seen
candidates=[('R','S'),('P','S'),('Q','P'),('R','P')];good=[]
for a,b in candidates:
 g=original.copy();g[a]=b
 if path(g)==list('PQRS'):good.append((a,b))
ok(68,good==[('R','S')])
labels=('tools','steps','result');worlds=[x for x in permutations(labels) if x[0]=='result' and all(a!=b for a,b in zip(x,labels))];ok(69,worlds==[('result','tools','steps')])
worlds=[len(set(a)&set(b)) for a in combinations(range(6),4) for b in combinations(range(6),3) if len(set(a)|set(b))==5];ok(72,set(worlds)=={2})
ok(73,12-5-6==1)
ok(78,4-3==1 and 3>4-3)
orders=[x for x in permutations('PQRS') if x[0]=='P' and x[-1]=='S'];ok(79,orders==[tuple('PQRS'),tuple('PRQS')])
ok(80,(4+2+1)*2==14)
ok(84,sum([1,3,3,1,1])==9 and sum([1,3,3,1,1])+1>9)
orders=[x for x in permutations('PQR') if x.index('P')<x.index('Q')<x.index('R')<x.index('P')];ok(85,orders==[])
worlds=[len(set(b)-set(a)) for a in combinations(range(6),4)for b in combinations(range(6),5)if len(set(a)&set(b))==3];ok(87,set(worlds)=={2})
x=list('RQP');x[1],x[2]=x[2],x[1];ok(88,x==list('RPQ'))
mandatory={'title','place','time','message','source'};optional={'dA','dB'};whole=mandatory|optional
plans=[set(x)for n in range(8)for x in combinations(whole,n)if len(whole-set(x))<=5 and mandatory<=whole-set(x)];ok(91,plans==[{'dA','dB'}])
ok(92,set(product('AB','CD'))=={('A','C'),('A','D'),('B','C'),('B','D')})
ok(93,len('Jumat membaca di perpustakaan'.split())==4)
orders=[x for x in permutations('PQR') if x[0]!='P' and x[-1]!='R' and x.index('P')==x.index('Q')+1];ok(94,orders==[tuple('RQP')])
ok(95,4*1==2*2==4)
worlds=[x for x in permutations('XYZ')if x[2]=='X' and x[0]!='Y'];ok(98,worlds==[tuple('ZYX')])
# Minimax identification among 18 possible sets of three erroneous boxes.
worlds=tuple(tuple(int(i in a or i in b)for i in range(7))for a in combinations(range(4),2)for b in combinations(range(4,7),1))
@lru_cache(None)
def worst(ws):
 if len(ws)<=1:return 0
 best=100
 for i in range(7):
  groups=[tuple(w for w in ws if w[i]==v)for v in [0,1]]
  if any(not g for g in groups):continue
  best=min(best,1+max(worst(g)for g in groups))
 return best
ok(99,len(worlds)==18 and worst(worlds)==5)
print(f'{len(checks)} finite aspects passed: '+','.join(map(str,checks)))
