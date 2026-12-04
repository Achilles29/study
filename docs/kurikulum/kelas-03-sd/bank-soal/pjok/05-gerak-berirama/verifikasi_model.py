"""Finite numeric/trace models independent of CSV serialization; not a semantic audit."""
from itertools import combinations,permutations,product
from collections import deque
# 61: cross two actual symbol streams.
feet=['R','L','-'];arms=['U','D','-','-']
assert [i for i in range(1,17) if feet[(i-1)%3]=='R' and arms[(i-1)%4]=='U']==[1,13]
# 62: expand every step and pause.
s=[1,1,0,-1,-1,0]*2
assert (sum(v!=0 for v in s),len(s),sum(s))==(8,12,0)
# 63: enumerate all permitted starts against the observation window.
a=set(range(1,17,4));win=set(range(4,9))
valid={start:sorted(a&set(range(start,17,3))&win) for start in range(1,5)}
assert [k for k,v in valid.items() if v]==[2] and valid[2]==[5]
# 64: first nonoverlapping eight-count interval after A's inclusive end.
starts=[x for x in range(6,20) if x>9]
start=min(starts);end=start+8-1
assert (start,end,start-6)==(10,17,4)
# 65 repeated displacement vs total movement.
s=[1,1,-1,0]*3+[-1,-1]
assert (sum(x!=0 for x in s),sum(s))==(11,1)
# 66 distinct active times, not summed actions.
f={i for i in range(1,13) if i%2};a={i for i in range(1,13) if i%3==0}
assert len(f|a)==8 and f&a=={3,9}
# 67 step/turn trace: N,E,S,W clockwise headings.
vectors=[(0,1),(1,0),(0,-1),(-1,0)]
x,y,h=0,0,0
x+=1;h=(h+1)%4
vx,vy=vectors[h];x+=vx;y+=vy
vx,vy=vectors[(h-1)%4];x+=vx;y+=vy
assert (x,y,h)==(2,1,1)
# 68 remove first pause, retain second.
s=['R','L','-','R','L','-','R','L'];s.pop(2)
assert len(s)==7 and sum(x!='-' for x in s)==6
# 69 phase advances during one waiting beat.
assert (1-1,-1-1)==(0,-2)
# 70 unions and complements.
assert (4,8-(6+5-4))==(4,1)
# 71: valid uniform shifts, preserving fixed feet and all eight bounds.
feet={1,3,5,7};arm=[1,3,5,7];target={2,4,6,8}
valid=[delta for delta in range(-8,9) if {x+delta for x in arm}==target and all(1<=x+delta<=8 for x in arm)]
assert valid==[1]
# 73 one observation distinguishes all three candidates.
patterns=[['step','step','rest','swing'],['step','rest','step','swing'],['step','step','swing','rest']]
assert min(i+1 for i in range(4) if len({p[i] for p in patterns})==3)==3
# 74 simultaneous movement counts once in time, twice by body part.
assert (4+4+8*2,4+4+8)==(24,16)
# 75 test each actual proposed place correction throughout whole path.
base=[1,5,9];options=[[1,5,8],[1,5,5],[2,5,9],[1,6,9]]
def valid_places(starts):
 for offset in [0,1,1,0,0]:
  occupied=[x+offset for x in starts]
  if any(x<1 or x>9 for x in occupied) or len(set(occupied))<3:return False
 return True
assert [valid_places(p) for p in options]==[True,False,False,False]
# 76 simulate one-time exchange after normal second rotation.
queue=deque('NTR');leaders=[]
for group in range(1,6):
 leaders.append(queue[0]);queue.rotate(-1)
 if group==2:
  a=list(queue);a[-1],a[-2]=a[-2],a[-1];queue=deque(a)
assert leaders==list('NTRTN') and leaders[-1]=='N' and leaders.count('N')==2
# 77 correction of two separate swaps.
s=['R','L','-','-','R','L','-','-']
s[1],s[2]=s[2],s[1];s[5],s[6]=s[6],s[5]
assert [i+1 for i,x in enumerate(s) if x=='L']==[3,7]
# 78 infer phase, independently checking both observations.
pat=['R','C','L','-']
starts=[phase for phase in range(4) if pat[(3+phase)%4]=='C' and pat[(6+phase)%4]=='R']
assert len(starts)==1
phase=starts[0];assert (pat[(2+phase)%4],pat[(9+phase)%4])==('R','-')
# 80 and92 durations vs completed actions.
assert 8*2+8*1==24 and (8//1,8//2)==(8,4)
# 81 exact prefix including the incomplete sixth group.
s=([1,-1,0]*6)[:17]
assert (sum(x!=0 for x in s),s.count(0),sum(s))==(12,5,0)
# 82 test every intermediate displacement.
p=[1,1,0,0,-1,-1,0,0];q=[1,-1,0,0,1,-1,0,0]
def positions(seq):
 out=[0]
 for dx in seq:out.append(out[-1]+dx)
 return out
assert max(map(abs,positions(p)))==2 and max(map(abs,positions(q)))==1
assert sum(p)==sum(q)==0
# 84 symmetric difference includes both extra and missing times.
target={1,2,4,5,7,8};observed={1,2,3,5,6,8}
assert target^observed=={3,4,6,7}
# 86 latest allowable inter-player distance.
gap=6;first_bad=None
for beat in [1,3,5,7]:
 if gap-2<2:first_bad=beat;break
 gap-=2
assert first_bad==5
# 87 declared dependencies, evaluate all listed candidates.
valid=lambda seq: seq.index('K')<seq.index('L') and seq.index('N')<seq.index('T') and seq.index('L')<seq.index('T')
assert [valid(p) for p in ['NKLT','KNTL','KLNT']]==[True,False,True]
# 89 union of errors vs exactly one.
assert (8-(3+4-2),(3-2)+(4-2))==(3,3)
# 90 and96 infer the unknown whole-group size before forward continuation.
assert ((24-4-2)//3,3*4)==(6,12)
assert ((20-2)//3,(20-2)//3-2)==(6,4)
# 93 changing rule evaluated at each global beat.
assert [i for i in range(1,9) if i%3==0 and (i<5 or i%2==1)]==[3]
# 94 exclusive score categories.
assert (4*3+2+1,4+2+1)==(15,7)
# 95 reverse path includes pause in correct reverse-time position.
out=[1,1,0,-1];back=[-x for x in reversed(out)]
assert back==[1,0,-1,-1]
assert positions(back)==[0,1,1,0,-1]
assert [v+sum(out) for v in positions(back)]==list(reversed(positions(out)))
# 97 active-time union rather than action count.
active=[set(range(4))|{4,5},set(range(4))|set(range(4)),set(range(4))|{0,1}]
assert [len(x) for x in active]==[6,4,4]
# 98: exhaustive shortest walk visiting both side cells, holding once in each and returning.
from collections import deque
q=deque([(3,frozenset(),False,False,0)])
seen=set();best=None
while q:
 pos,visited,hold2,hold4,time=q.popleft()
 state=(pos,visited,hold2,hold4)
 if state in seen:continue
 seen.add(state)
 if pos==3 and {2,4}<=visited and hold2 and hold4:best=time;break
 for nxt in [pos-1,pos+1]:
  if 1<=nxt<=5:q.append((nxt,visited|{nxt},hold2,hold4,time+1))
 if pos==2 and not hold2:q.append((pos,visited,True,hold4,time+1))
 if pos==4 and not hold4:q.append((pos,visited,hold2,True,time+1))
assert best==6 and best-4==2
# 99 alternating roles in complete vs partial groups.
leaders=['N','T']*3
assert leaders[(18-1)//4]=='N' and 18//4==4
# 100 capacity lower bound plus feasible allocation.
needed=3*2
assert needed-4==2 and needed>5
schedule=[0,0,1,1,2,2]
assert all(schedule.count(team)==2 for team in range(3))
print('Numeric/trace models passed, including61/63/64/73/75/76/78/82/86/95/100.')
