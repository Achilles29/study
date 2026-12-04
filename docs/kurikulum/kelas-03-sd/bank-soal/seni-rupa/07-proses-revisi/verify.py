"""Finite independent checks of the explicit revision games, geometry and version histories."""
from itertools import product, permutations, combinations
from fractions import Fraction
from collections import deque
import json
checks={}
# Minimum swaps of adjacent pieces, without relying on the explanation's particular trace.
start='MMMBBB';goal='MBMBMB';q=deque([(start,0)]);seen={start}
while q:
 s,d=q.popleft()
 if s==goal:break
 for i in range(5):
  a=list(s);a[i],a[i+1]=a[i+1],a[i];t=''.join(a)
  if t not in seen:seen.add(t);q.append((t,d+1))
checks[61]=d==3
mirror=lambda p:(-p[0],-p[1]);shift=lambda p:(p[0]+2,p[1])
checks[62]=(mirror(shift((-1,1))),shift(mirror((-1,1))))==((-1,-1),(3,-1))
checks[63]=(3*3+2<=16-2 and not 4*3+3<=16-2)
ops=[(0,1),(2,3),(0,2),(1,3)];seen={(0,0,0,0)};q=deque(seen)
while q:
 s=q.popleft()
 for op in ops:
  t=tuple(1-v if i in op else v for i,v in enumerate(s))
  if t not in seen:seen.add(t);q.append(t)
checks[64]=(1,0,0,0) not in seen and all(sum(s)%2==0 for s in seen)
spots={(0,0),(0,4),(2,2)};star=(0,2);covers=[]
for r1,r2,c1,c2 in product(range(3),range(3),range(5),range(5)):
 if r1<=r2 and c1<=c2:
  rect={(r,c) for r in range(r1,r2+1) for c in range(c1,c2+1)}
  if star not in rect:covers.append(rect&spots)
checks[65]=min(k for k in range(1,4) if any(set.union(*z)==spots for z in combinations(covers,k)))==3
checks[66]=Fraction(4,5)*10==8 and Fraction(6,10)*10==6
checks[67]=not any(s==s[::-1] and s[2]=='B' for s in set(permutations('RRRBB')))
eyes=[(a,b) for a,b in product(range(2,9),repeat=2) if a+b==10 and b-a>=5]
checks[69]=eyes==[(2,8)] and min(abs(a-4)+abs(b-6) for a,b in eyes)==4
width=lambda n,letter=2,gap=1:n*letter+(n-1)*gap
checks[71]=(width(8),width(4))==(23,11) and width(8,1)>14
centres=(2,5,8)
validdiameters=[d for d in [2,3,1,4] if d>=2 and all(b-a-d>=1 for a,b in zip(centres,centres[1:]))]
checks[73]=validdiameters==[2]
checks[74]=[(s,g) for s,g in [(2,1),(3,1),(4,1),(1,2)] if s+width(4,2,g)-1<=12]==[(2,1)]
# State contains circle location, colour and star presence. Enumerate allowed undo-count + add-star choices.
states=[('left','red',False),('right','red',False),('right','blue',False),('right','blue',True)]
plans=[]
for undos in range(4):
 for add in (0,1):
  state=list(states[3-undos]);state[2]=state[2] or bool(add)
  if tuple(state)==('right','red',True):plans.append((undos+add,undos,add))
checks[77]=min(plans)==(3,2,1)
orders=[p for p in permutations('ABCD') if p.index('A')<p.index('C') and p.index('B')<p.index('C')<p.index('D')]
checks[80]=orders==[('A','B','C','D'),('B','A','C','D')]
a={'birds':2,'title':'red'};b=dict(a,birds=a['birds']+1);c=dict(b,title='blue');d=dict(a,title='blue')
checks[81]=c=={'birds':3,'title':'blue'} and dict(d,birds=d['birds']+1)==c
checks[83]=[label for label,(h,w) in {'P':(4,5),'Q':(5,7)}.items() if h<=4 and w<=6]==['P']
yellow=2*3;red=2*1
checks[84]=[extra for extra in range(9) if yellow==red+extra]==[4]
checks[85]=Fraction(12,16)*12==9
# An uncut cap can precede the cut but the cut state cannot regenerate its old nick.
initial={'A':['red',False],'B':['blue',False],'C':['red',False]}
def apply(s,act):
 t={k:list(v) for k,v in s.items()}
 for k,(colour,dot) in t.items():
  if act=='paint' and colour=='red':t[k][0]='blue'
  if act=='dot' and colour=='blue':t[k][1]=True
 return t
out={p:apply(apply(initial,p[0]),p[1]) for p in permutations(('paint','dot'))}
checks[88]=[p for p,s in out.items() if all(c=='blue' for c,d in s.values()) and {k for k,(c,d) in s.items() if d}=={'B'}]==[('dot','paint')]
checks[89]=(2-1,1-1,4+1+1)==(1,0,6)
# Contrast under a constrained one-action repair, with monochrome letters.
background=['white']*3+['black']*3;outcomes=[]
for start in range(4):
 bg=background[:];bg[start:start+3]=['white']*3
 if all(c!='black' for c in bg):outcomes.append(start+1)
checks[90]=outcomes==[4] and not all(c!='white' for c in background)
# Part categories allow only replacing one leaf with an intact single-layer match.
# Recover covered areas by removing the last mask only; earlier mask remains.
maskbird={'tree'};maskfence={'wing'};checks[92]=('wing' not in (maskbird|set()) and 'tree' in maskbird)
# Topologically equivalent square-corner counter diagram: restore left boundary, then erase divider.
def holes(black):
 white={(x,y) for x in range(-1,6) for y in range(-1,8)}-black;outside=set();q=deque([(-1,-1)])
 while q:
  p=q.popleft()
  if p in outside or p not in white:continue
  outside.add(p)
  q.extend([(p[0]+dx,p[1]+dy) for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]])
 inside=white-outside;n=0
 while inside:
  n+=1;q=deque([inside.pop()])
  while q:
   x,y=q.popleft()
   for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
    z=(x+dx,y+dy)
    if z in inside:inside.remove(z);q.append(z)
 return n
initial={(x,y) for x in range(5) for y in (0,3,6)}|{(4,y) for y in range(7)}
restored=initial|{(0,y) for y in range(7)};merged=restored-{(x,3) for x in range(1,4)}
checks[93]=(holes(initial),holes(restored),holes(merged))==(0,2,1)
pairs=[set(p) for p in combinations('ABCD',2)]
valid=[p for p in pairs if ('A' not in p or 'B' in p) and not {'C','D'}<=p]
checks[94]=valid==[set('AB'),set('BC'),set('BD')]
old=[('red','circle')]*2+[('blue','triangle')]*3+[('green','circle')]
solutions=set()
for i in range(6):
 for replacement in product(('red','blue','green'),('circle','triangle')):
  new=old[:];new[i]=replacement
  colours=[c for c,s in new];shapes=[s for c,s in new]
  if (colours.count('red'),colours.count('blue'),colours.count('green'),shapes.count('circle'),shapes.count('triangle'))==(3,2,1,3,3):solutions.add((old[i],replacement))
checks[95]=solutions=={(('blue','triangle'),('red','triangle'))}
current={'body':'thick','left':'thick','right':'thin','pattern1':'thick','pattern2':'thick'}
target={'body':'thick','left':'thick','right':'thick','pattern1':'thin','pattern2':'thin'}
checks[96]={k for k in current if current[k]!=target[k]}=={'right','pattern1','pattern2'}
checks[97]=max(d for d in range(1,10) if 2*d+1+1+2<=18//2)==2
# Linked colours: BFS all detach/recolour actions, seeking different A/B colours.
q=deque([(('red','red','blue',True),0)]);seen={q[0][0]}
while q:
 state,steps=q.popleft();a,b,c,linked=state
 if (a,b,c)==('blue','red','blue'):break
 nextstates=[]
 if linked:nextstates.append((a,b,c,False))
 for target in ('red','blue'):
  nextstates.extend([(target,target if linked else b,c,linked),(target if linked else a,target,c,linked),(a,b,target,linked)])
 for t in nextstates:
  if t not in seen:seen.add(t);q.append((t,steps+1))
checks[98]=steps==2
rows=[['circle','square','square'],['triangle','triangle','circle']];validswaps=[]
for a,b in product((1,2),repeat=2):
 r=[s[:] for s in rows];r[0][a],r[1][b]=r[1][b],r[0][a]
 if all(set(row)=={'circle','square','triangle'} for row in r):validswaps.append((a+1,b+1))
checks[99]=validswaps==[(2,2),(3,2)]
versions={'A':('short','red'),'B':('long','red'),'C':('short','blue'),'D':('long','blue')}
checks[100]=[v for v,s in versions.items() if sum(x!=y for x,y in zip(s,('short','red')))==1 and s[1]=='blue']==['C']
flowerstages=[0,3,1,4];increases=sum(max(0,b-a) for a,b in zip(flowerstages,flowerstages[1:]));falls=sum(max(0,a-b) for a,b in zip(flowerstages,flowerstages[1:]))
checks[75]=(increases,falls,increases-falls)==(6,2,4)
oldpetals=set(range(6));newpetals={6,7};covered={0,6};attached=oldpetals|newpetals
checks[79]=(len(attached),len(newpetals-covered),len(attached-covered))==(8,1,6)
failed=[n for n,ok in checks.items() if not ok]
assert not failed,failed
print(json.dumps({'models_passed':len(checks),'question_numbers':list(checks),'scope':'explicit finite scenarios, not a psychometric or universal-art proof'},ensure_ascii=False))
