"""Finite checks for selected visual constraints; not a difficulty or aesthetics certification."""
from itertools import product,permutations,combinations
checks=0
def check(n,got,want):
 global checks
 assert got==want,(n,got,want)
 checks+=1
# Grid adjacencies are shared sides, never diagonal corners.
side_edges=[(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)]
valid=[x for x in product('RB',repeat=6)if x[0]=='R'and all(x[a]!=x[b]for a,b in side_edges)]
check(61,[(x,[i+1 for i,(a,b)in enumerate(zip(x,'RRRBBB'))if a!=b])for x in valid],[(('R','B','R','B','R','B'),[2,5])])
check(62,{''.join(x)for x in product('RB',repeat=5)if x[0]==x[4]and x[1]==x[3]and x.count('R')==3},{'RBRBR','BRRRB'})
blend={frozenset('BY'):'green',frozenset('BR'):'purple',frozenset('RY'):'orange'}
check(63,[a for a in permutations('RYB')if blend[frozenset(a[:2])]=='green'and blend[frozenset((a[0],a[2]))]=='purple'],[('B','Y','R')])
edges=[('A','B'),('B','C'),('C','D'),('D','A'),('A','C')]
def trails(start,remaining):
 if not remaining:return[(start,)]
 out=[]
 for i,(a,b)in enumerate(remaining):
  if start not in(a,b):continue
  nxt=b if start==a else a
  for t in trails(nxt,remaining[:i]+remaining[i+1:]):out.append((start,)+t)
 return out
check(64,{t[-1]for t in trails('A',edges)},{'C'})
# Minimum one lift: impossible without one, concrete two strokes use each original edge once.
witness=[('B','A','C','B'),('C','D','A')]
used=[frozenset((a,b))for stroke in witness for a,b in zip(stroke,stroke[1:])]
check(69,(trails('B',edges),sorted(map(sorted,used))),([],sorted(map(sorted,[frozenset(e)for e in edges]))))
check(65,{''.join(x)for x in product('RB',repeat=6)if x.count('R')==3 and x[0]==x[-1]=='R'and all(a+b!='RR'for a,b in zip(x,x[1:]))},{'RBBRBR','RBRBBR'})
# 75: both phases of the desired alternation must be considered because the first may change.
old='BBSBS';targets=['BSBSB','SBSBS'];cost=[sum(a!=b for a,b in zip(old,t))for t in targets]
check(75,cost,[4,1])
check(77,[i+1 for i in range(1,6)if(0,i)not in side_edges],[3,5,6])
# 82: positions-only swap differs from reflecting positions and arrow directions.
orig=('R','O','L');swap=orig[::-1];mirror=tuple({'L':'R','R':'L','O':'O'}[x]for x in orig[::-1])
check(82,(swap,mirror),(('L','O','R'),orig))
# 84: enumerate every possible single deleted edge and all remaining closed trails.
possible=[]
for j,e in enumerate(edges):
 rem=edges[:j]+edges[j+1:]
 if any(t[-1]==s for s in'ABCD'for t in trails(s,rem)):possible.append(frozenset(e))
check(84,possible,[frozenset('AC')])
coverage={'R':set(range(1,5)),'Y':set(range(2,6)),'B':set(range(3,7))}
valid=[]
for order in permutations('RYB'):
 top={}
 for color in order:
  for i in coverage[color]:top[i]=color
 if top[2]=='Y'and top[3]=='B':valid.append(''.join(order))
check(85,valid,['RYB'])
features=[('straight','thin'),('curve','thin'),('straight','thick'),('curve','thick')];labels='PPPQ'
rules=[['P'if a=='straight'else'Q'for a,b in features],['P'if b=='thin'else'Q'for a,b in features]]
check(89,[(i,[j+1 for j,(a,b)in enumerate(zip(rule,labels))if a!=b])for i,rule in enumerate(rules)if rule[1]==labels[1]and sum(a!=b for a,b in zip(rule,labels))==1],[(1,[3])])
check(94,[s for s in combinations(range(6),3)if all(sum(i%3==c for i in s)==1 for c in range(3))and any(i<3 for i in s)and any(i>=3 for i in s)],[(0,1,5),(0,2,4),(0,4,5),(1,2,3),(1,3,5),(2,3,4)])
seq='RYB';sub={'R':'Y','Y':'B','B':'R'};history=[]
for _ in range(3):seq=''.join(sub[x]for x in seq[::-1]);history.append(seq)
check(95,history,['RBY','BRY','BYR'])
check(97,[x for x in product('CL',repeat=6)if x[:3]==('C',)*3 and x.count('C')==4 and x[4]==x[5]],[('C','C','C','C','L','L')])
check(99,[shift for shift in range(3)if{1+shift,4+shift}=={2,6}],[])
print(f'{checks}/{checks} targeted finite checks passed')
