"""Model terbatas koordinasi menurut aturan tiap soal; bukan pemeriksaan praktik nyata."""
from itertools import product,permutations,combinations
from functools import lru_cache
checks=0
def ck(n,x,y):
 global checks
 assert x==y,(n,x,y)
 checks+=1
ck(55,(2+2,len({1,2,3})),(4,3))
ck(61,6*1-4*1,2)
ck(62,[s for s in permutations('ABC')if s[0]!='A'and s.index('B')<s.index('C')and s.index('C')!=s.index('A')+1],[tuple('BCA')])
ck(64,[s for s in product('ABC',repeat=6)if s.count('A')==3 and s.count('B')==2 and s.count('C')==1 and all(i%2==0for i,c in enumerate(s)if c=='A')and s.index('C')>max(i for i,c in enumerate(s)if c=='B')],[tuple('ABABAC')])
A={1,3};B={2,4};valid=[]
for who in'AB':
 for t in range(1,5):
  a=A|{t}if who=='A'else A;b=B|{t}if who=='B'else B
  if t not in(A if who=='A'else B)and len(a&b)==1:valid.append((who,t))
ck(66,valid,[('A',2),('A',4),('B',1),('B',3)])
def starts_valid(seq):
 ready=False
 for command in seq:
  if command=='R':ready=True
  elif command=='G':ready=False
  elif command=='S':
   if not ready:return False
   ready=False
 return True
ck(68,[pos for pos in [0,1,3,4]if starts_valid('RSGS'[:pos]+'R'+'RSGS'[pos:])],[3])
A={1,3,5};B={2,4,5}
ck(70,[(x,y)for x in[None,1,3,5]for y in[None,2,4,5]if not((a:=A-({x}if x else set()))&(b:=B-({y}if y else set())))and 5in a|b],[(None,5),(1,5),(3,5),(5,None),(5,2),(5,4)])
ck(71,((2+1+3)*2,(2+1+3)+1),(12,7))
ck(72,[s for s in permutations('ABC')if s.index('A')<s.index('B')and s.index('C')<s.index('B')],[tuple('ACB'),tuple('CAB')])
ck(73,[(s,sum(a!=b for a,b in zip(s,s[1:])))for s in['AABB','ABAB']],[('AABB',1),('ABAB',3)])
ck(75,len([s for s in permutations('ABCD')if abs(s.index('A')-s.index('B'))==1 and abs(s.index('C')-s.index('D'))==1]),8)
ck(77,[s for s in product([0,1],repeat=3)if all(int(t in{1,2})+int(t in{2,3})+s[t-1]==2for t in range(1,4))],[(1,0,1)])
old=('V','K','S')
ck(78,[s for s in permutations('VKS')if all(a!=b for a,b in zip(s,old))],[tuple('KSV'),tuple('SVK')])
ability={'P':'KV','Q':'K','R':'V'}
ck(80,[(pair,assigned)for pair in[('P','Q'),('P','R')]for assigned in permutations('KV')if all(role in ability[who]for who,role in zip(pair,assigned))],[(('P','Q'),tuple('VK')),(('P','R'),tuple('KV'))])
initial={'P':{'K'},'Q':{'K'},'R':{'V'}}
def can_staff(ability,people):
 return any(all(role in ability[who]for who,role in zip(order,'KV'))for order in permutations(people,2))
works=[]
for learner in'PQR':
 skill='V'if learner in'PQ'else'K';trained={k:set(v)for k,v in initial.items()};trained[learner].add(skill)
 if all(can_staff(trained,set('PQR')-{absent})for absent in'PQR'):works.append(learner)
ck(81,works,['P','Q'])
old={'A':{1,3,5},'B':{2,4,5},'C':{3,6}};possible=[]
for who in'ABC':
 for bits in product([0,1],repeat=6):
  d=old.copy();d[who]={i+1for i,v in enumerate(bits)if v}
  if all(sum(t in d[k]for k in'ABC')==1for t in range(1,7)):possible.append((who,d[who]))
ck(82,possible,[('A',{1})])
commands={(1,0):'prepare',(0,1):'start',(1,1):'stop'}
ck(83,{v for(k,v)in commands.items()if k[0]==1},{'prepare','stop'})
ck(84,6-(2+2+1-(3-1)),3)
choices=[(1,2,3),(2,3,4)]
ck(85,min((sum(a!=b for a,b in zip([1,3,4],s)),s)for s in choices), (1,(2,3,4)))
ck(86,2+3+1+3+1,10)
scores={'P':(4,2,3),'Q':(3,3,3),'R':(2,4,4),'S':(4,4,1)}
ck(87,max(scores,key=lambda k:min(scores[k])),'Q')
plan=None
for cue in[1,2]:plan=cue+2
ck(88,plan,4)
s='AB'+'BA'+'AB';ck(89,sum(a==b for a,b in zip(s,s[1:])),2)
A={1,2};B={2,3};poss=[]
for who in'AB':
 for before,after in product(range(1,5),repeat=2):
  a=A.copy();b=B.copy();sel=a if who=='A'else b
  if before not in sel or after in sel:continue
  sel.remove(before);sel.add(after)
  if all(int(t in a)+int(t in b)==1for t in range(1,5)):poss.append((who,before,after))
ck(90,poss,[('A',2,4),('B',2,4)])
s='ABACBC';subs=[s[i:j]for i in range(len(s))for j in range(i+1,len(s)+1)if set(s[i:j])==set('ABC')];n=min(map(len,subs))
ck(91,(n,{x for x in subs if len(x)==n}),(3,{'BAC','ACB'}))
ck(92,(sum([2,3,1]),sum([3,2,3]),[b>a for a,b in zip([2,3,1],[3,2,3])]),(6,8,[True,False,True]))
ck(93,2+1+2+2,7)
code={'P':{'circle':'prepare','triangle':'start'},'Q':{'circle':'start','triangle':'prepare'}}
ck(94,[c for c in code if code[c]['circle']=='prepare'],['P'])
valid=[]
for tail in permutations('BCD'):
 s=('A',)+tail
 def near(a,b):return (s.index(a)-s.index(b))%4in[1,3]
 if near('A','B')and near('A','C')and not near('D','B'):valid.append(s)
ck(95,valid,[])
sets=[set(s)for s in combinations('ABCDE',3)];worlds=[(a,b)for a,b in product(sets,repeat=2)if a|b==set('ABCDE')]
ck(96,({len(a&b)for a,b in worlds},set().union(*(a&b for a,b in worlds))),({1},set('ABCDE')))
pairs=['AB','AC','AB','AC','BC'];ck(97,tuple(sum(c in p for p in pairs)for c in'ABC'),(4,3,3))
@lru_cache(None)
def queries(ws,single):
 if len(ws)<=1:return 0
 best=99
 tests=[set(s)for k in([1]if single else range(1,4))for s in combinations('ABCD',k)]
 for muted in tests:
  a=ws&frozenset(muted);b=ws-a
  if a and b:best=min(best,1+max(queries(a,single),queries(b,single)))
 return best
ck(98,(queries(frozenset('ABCD'),True),queries(frozenset('ABCD'),False)),(3,2))
ck(99,[(a,b)for a,b in product(range(1,9),repeat=2)if sum([a==4,b==4,a==b])==2],[])
occupied={1,2,5,6}|{2,3,7,8}
ck(100,[t for t in range(1,10)if t not in occupied and t+1not in occupied],[9])
print(f'{checks} pemeriksaan model terbatas lulus')
