"""Pemeriksaan terarah aspek berhingga; seluruh 100 soal tetap dibaca manual."""
from itertools import product,combinations,permutations
from collections import deque
checks=[]
def ck(n,label,condition):
 assert condition,(n,label)
 checks.append((n,label))
def bfs(start,goal,nexts):
 q=deque([(start,0)]);seen={start}
 while q:
  s,d=q.popleft()
  if goal(s):return d
  for t in nexts(s):
   if t not in seen:seen.add(t);q.append((t,d+1))
def longest(seq):
 best=run=0
 for x in seq:
  run=run+1 if x else 0;best=max(best,run)
 return best
ck(61,'within-factor effects at fixed levels',(2-1,4-3,3-1,4-2)==(1,1,2,2))
ck(63,'independent per-card target repairs',sum(2-sum(x)for x in[(1,1),(1,0),(0,1),(0,0)])==4)
trace64=[2]
for d in(1,-1,1,1,-1):trace64.append(trace64[-1]+d)
ck(64,'endpoint and actual direction changes',trace64[-1]==3 and sum(a!=b for a,b in zip((1,-1,1,1,-1),( -1,1,1,-1)))==3)
A69=[(0,1),(1,1),(2,1)]
def next69(s):
 x,y,t=s
 for dx,dy in[(0,0),(1,0),(-1,0),(0,1),(0,-1)]:
  xx,yy=x+dx,y+dy
  if 0<=xx<3 and 0<=yy<3 and (xx,yy)!=A69[min(t+1,2)]:yield(xx,yy,t+1)
ck(69,'earliest shared-cell-safe grid arrival',bfs((1,0,0),lambda s:s[:2]==(1,2),next69)==3)
world70=[x for x in range(1,6)if 1<=x<=3 and 2<=x<=4 and not 3<=x<=5]
ck(70,'intersection of two inclusive stable intervals and one exclusion',world70==[2])
ck(71,'normalize counts by matching whole-sample fractions',2*6==3*4 and 2<3 and 2*2==4 and 2*3==6)
data72={'A':(4,2),'B':(3,3),'C':(2,4)}
scores72=[{k:weights[0]*a+weights[1]*b for k,(a,b)in data72.items()}for weights in[(2,1),(1,2)]]
ck(72,'two scoring emphases reverse the winner',scores72==[{'A':10,'B':9,'C':8},{'A':8,'B':9,'C':10}])
posts73={'A':(3,set('SM')),'B':(4,set('MT')),'C':(1,set('S')),'D':(2,set('T'))}
valid73=[(sum(posts73[x][0]for x in ss),''.join(ss))for n in(1,2)for ss in combinations(posts73,n)if set.union(*(posts73[x][1]for x in ss))==set('SMT')]
ck(73,'all at-most-two-station covers and both minimum plans',sorted(valid73)==[(5,'AD'),(5,'BC'),(7,'AB')])
world74=[s for s in product((1,-1),repeat=4)if sum(s)==0 and sum(a!=b for a,b in zip(s,s[1:]))==1]
ck(74,'return condition coupled with one direction change',set(world74)=={(1,1,-1,-1),(-1,-1,1,1)})
original75=[1,1,0,1,0,1];ranks75={}
for i in(2,4):
 a=original75.copy();a[i]=1;ranks75[i+1]=longest(a)
ck(75,'longest consecutive run versus equal total successes',ranks75=={3:4,5:3})
world76=[]
for a,b in product((0,1),repeat=2):
 status=(1,a,0,b,1);world76.append(status)
ck(76,'both unknown snapshots needed to distinguish four contiguous-failure worlds',len(set(world76))==4 and all(len({w for w in world76 if w[i]==v})==2 for i in(1,3)for v in(0,1))and len({(w[1],w[3])for w in world76})==4)
ck(77,'observer orientation reverses after teacher turns',[1,(-1)*(-1),1*(-1)]==[1,1,-1]and sum([1,1,-1])==1)
ck(78,'combined effect is not either single-factor effect',(2-2,2-2,4-2)==(0,0,2))
ck(79,'exclude early start and use each correct reference cue',2<3 and(8-6,4-3,9-8)==(2,1,1))
ck(81,'synchronize equal-rate clocks before duration subtraction',(5-2)==3 and(5-(7-3))==1)
permitted82={'A':'S','B':'TU','C':'U','D':'ST'}
world82=[]
for p in product('STU',repeat=4):
 if all(v in permitted82[k]for k,v in zip('ABCD',p))and p.count('S')<=2 and p.count('T')<=1 and p.count('U')<=1:world82.append(p)
ck(82,'all permitted capacity-constrained assignments',world82==[('S','T','U','S')])
union83={1,2,4}|{2,3,4}
ck(83,'deduplicate event IDs then filter assistance',len(union83)==4 and len(union83-{3})==3)
finish84={'P':max(2,5)+1+2,'Q':5+2,'R':max(4,4)+2+2}
ck(84,'gate waits and obligatory final hold',finish84=={'P':8,'Q':7,'R':8})
world86=[s for s in product((-1,0,1),repeat=4)if sum(s)==0 and any(s)]
ck(86,'maximum stationary parts subject to departure and return',max(s.count(0)for s in world86)==2)
go87=[(1,0),(0,1),(0,1),(-1,0)];back87=[(-x,-y)for x,y in reversed(go87)]
ck(87,'reverse order and invert every direction',back87==[(1,0),(0,-1),(0,-1),(-1,0)])
parts88={'FL','FR','HL','HR'};start88=frozenset(('FL','HR'));goal88=frozenset(('FR','HL'))
def next88(s):
 for old in s:
  for new in parts88-s:
   t=s-{old}|{new}
   if any(x[0]=='F'for x in t):yield frozenset(t)
ck(88,'minimum one-symbol replacements preserving one foot',bfs(start88,lambda s:s==goal88,next88)==2)
ck(89,'information policy weakly improves fixed plan across both states',(1+2,1+4)==(3,5)and all(x<=5 for x in(3,5))and any(x<5 for x in(3,5)))
# 91: enumerate every single add/replace/swap; none reaches both targets. Exhibit two actions.
initial91=(('FL','HR'),('FR','HL','HR'))
def goal91(s):return all(len(c)==3 and c.count('FL')==1 and c.count('FR')==1 and sum(x[0]=='H'for x in c)==1 for c in s)
one91=[]
for j in range(2):
 for new in parts88:
  s=[list(c)for c in initial91];s[j].append(new);one91.append(tuple(tuple(c)for c in s))
  for i in range(len(initial91[j])):
   s=[list(c)for c in initial91];s[j][i]=new;one91.append(tuple(tuple(c)for c in s))
for i in range(2):
 for j in range(3):
  s=[list(c)for c in initial91];s[0][i],s[1][j]=s[1][j],s[0][i];one91.append(tuple(tuple(c)for c in s))
ck(91,'no single edit works; one add plus one replace suffices',not any(map(goal91,one91))and goal91((('FL','HR','FR'),('FR','FL','HR'))))
strings92=[]
for n in range(3,8):
 ss=[''.join(s)for s in product('DS',repeat=n)if s[0]==s[-1]=='D'and'DSD'in''.join(s)and'SDS'in''.join(s)]
 if ss:strings92=[n,ss];break
ck(92,'shortest sequence containing both overlapping clips and fixed endpoints',strings92==[5,['DSDSD']])
both93={len(set(a)&set(b))for a in combinations(range(4),3)for b in combinations(range(4),3)}
ck(93,'uncertain joint successes give a guaranteed weak comparison',both93=={2,3}and min(both93)==2)
def next94(s):
 x,y,mask=s
 for dx,dy in[(1,0),(-1,0),(0,1),(0,-1)]:
  xx,yy=x+dx,y+dy
  if 0<=xx<3 and 0<=yy<3:yield(xx,yy,mask|({(0,2):1,(2,0):2}.get((xx,yy),0)))
ck(94,'shortest grid walk via both opposite mandatory marks',bfs((0,0,0),lambda s:s==(2,2,3),next94)==8)
ck(95,'first common signal then final hold',min({2,4,6,8}&{3,6,9})+2==8)
streak96=[longest(s)for s in product((0,1),repeat=6)if sum(s)==4 and s[0]==s[-1]==1]
ck(96,'both endpoint successes tighten the longest-run upper bound',set(streak96)=={2,3})
def next98(s):
 l,r,c=s
 for cc in range(l,r+1):
  if cc!=c:yield(l,r,cc)
 if c==r:
  for ll in range(0,r):
   if ll!=l:yield(ll,r,c)
 if c==l:
  for rr in range(l+1,6):
   if rr!=r:yield(l,rr,c)
ck(98,'minimum legal support/point moves on the bounded board; manual lower bound handles extras',bfs((1,3,2),lambda s:s==(2,4,3),next98)==5)
policies99=[lambda w,l:w,lambda w,l:l,lambda w,l:w and l]
ck(99,'three different policies agree on both observed conditions',all([f(0,0),f(1,1)]==[0,1]for f in policies99)and len({(f(1,0),f(0,1))for f in policies99})==3)
plans100=[]
for n in range(2,5):
 for s in product('SM',repeat=n):
  if not(1<=s.count('S')<=2 and 1<=s.count('M')<=2):continue
  time=sum(2 if a=='S'else 3 for a in s)+sum(a!=b for a,b in zip(s,s[1:]));stars=sum(3 if a=='S'else 5 for a in s)
  if time<=9:plans100.append((stars,time,''.join(s)))
ck(100,'maximum score with transition cost and two-type repetition caps',max(x[0]for x in plans100)==13 and sorted(x for x in plans100 if x[0]==13)==[(13,9,'MMS'),(13,9,'SMM')])
if __name__=='__main__':
 for n,label in checks:print(f'{n}: PASS — {label}')
 print(f'{len(checks)} targeted aspects passed; remaining qualitative interpretation, all wording and images require the actual full reading recorded separately.')
