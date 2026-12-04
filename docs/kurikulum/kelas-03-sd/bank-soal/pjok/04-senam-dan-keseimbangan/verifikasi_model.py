"""Independent finite models for selected numeric/relational questions; not a semantic audit."""
from itertools import combinations,permutations,product
# Q67: right-side step with fixed north heading, left quarter-turn, then forward.
x,y,heading=0,0,0
vectors=[(0,1),(1,0),(0,-1),(-1,0)]
x+=vectors[(heading+1)%4][0]; y+=vectors[(heading+1)%4][1]
heading=(heading-1)%4
x+=vectors[heading][0]; y+=vectors[heading][1]
assert (x,y,heading)==(0,0,3)
# Q68 category counts
assert (4-2,3-2)==(2,1)
# Q69 capacity lower bound and feasible allocation
needs=[2,1,2]
assert sum(needs)>2*2
assert [sum(i in slot for slot in [[0,2],[0,2],[1]]) for i in range(3)]==needs
# Q72 contacts remain after sequential lifting
assert {'LK','RK','LT','RT'}-{'LT','RK'}=={'LK','RT'}
# Q75 right+right, halfturn, bodyright
x=2;heading=2
x+=vectors[(heading+1)%4][0]
assert (x,heading)==(1,2)
# Q76 inclusive hold
assert len(range(2,6))==4
# Q78 minimum adjacent swaps equals inversion count
assert [sum(a>b for i,a in enumerate(seq) for b in seq[i+1:]) for seq in ['ADCB','CABD']]==[3,2]
# Q79 enumerate pairing possibilities, without assuming all old success persists
old={0,1,2,3}
possible=[set(c) for c in combinations(range(6),5)]
assert {len(new-old) for new in possible}=={1,2}
assert any(not old<=new for new in possible)
# Q82 coordinate walk + count of pass-through before requested stop
trace=[0,1,2,3,4,5,4,3,2,1,0]
assert len(trace)-1==10
assert trace[1:5].count(2)==1
# Q86 intersection
assert {1,3}&{2,3}=={3}
# Q88 single corrective swap
s=list('KKLL');s[1],s[2]=s[2],s[1];assert ''.join(s)=='KLKL'
# Q90 separated movement and hold segments
assert (2+3+4+2+1,2+2+4+4+2+1)==(12,15)
# Q93 enumerate additions and contiguous common availability
teacher={5,6,7,8};floor={7,8,9,10}
valid=[]
for add in [5,6,9,10]:
 common=teacher&(floor|{add})
 for start in range(5,9):
  if {start,start+1,start+2}<=common:valid.append((add,start))
assert valid==[(6,6)]
# Q94 two stations: independently verify missing requirements and feasible schedule.
missing={'A':{'support'},'B':{'support'},'C':{'order'},'D':{'order','support'},'E':set(),'F':set()}
assert sum('support' in req for req in missing.values())==3
for turn in [{'order':'C','support':'D'},{'order':'D','support':'A'},{'support':'B'}]:
 assert len(set(turn.values()))==len(turn)
 for attr,child in turn.items(): missing[child].remove(attr)
assert not any(missing.values())
# Q98 evaluate only declared dependencies
valid=lambda s: s.index('L')<s.index('B') and s.index('R')<s.index('T') and s.index('B')<s.index('T')
assert [valid(s) for s in ['RLBT','LRTB','LBRT']]==[True,False,True]
# Q100 lower/upper number of successful left-side trials
left={3,4,5}
counts={len(set(c)&left) for c in combinations(range(6),4)}
assert counts=={1,2,3}
print('Selected finite models passed: direction, contacts, capacity, swaps, data bounds, timing, ordering.')

# Q99 minimal cards with valid joins, movement coverage and final hold.
cards={'P':('A','B',{'walk'},False),'Q':('A','A',{'turn'},True),'R':('B','A',{'walk'},True),'S':('B','B',{'turn'},True)}
valid=[]
for n in range(1,4):
 for seq in permutations(cards,n):
  pos='A';seen=set();ok=True
  for card in seq:
   a,b,moves,hold=cards[card]
   if pos!=a:ok=False;break
   pos=b;seen|=moves
  if ok and pos=='B' and seen=={'walk','turn'} and cards[seq[-1]][3]:valid.append(seq)
assert min(map(len,valid))==2 and ('P','S') in valid
