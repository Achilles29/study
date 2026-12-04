"""Finite support for coverage, scheduling, masks, folds, weave and material records."""
from itertools import product,permutations,combinations
import json
checks={}
visible={x:None for x in range(14)}
for name,a,b in [('R',0,8),('G',3,11),('B',6,14)]:
 for x in range(a,b):visible[x]=name
checks[61]=(list(visible.values()).count('R'),list(visible.values()).count('G'))==(3,3)
# An explicit four-piece cover, not area arithmetic alone.
placements=[{(r,c) for r in range(a,a+h) for c in range(b,b+w)} for a,b,h,w in [(0,0,2,2),(0,2,2,4),(2,0,2,4),(2,4,2,2)]]
checks[64]=len(set.union(*placements))==24 and sum(map(len,placements))==24 and [(a,b) for a,b in product(range(5),repeat=2) if a+b==4 and 4*a+8*b==24]==[(2,2)]
color={x:'white' for x in 'ABC'}
for covered,ink in [(set('AB'),'blue'),(set('BC'),'red')]:
 for x in color:
  if x not in covered:color[x]=ink
checks[65]=tuple(color[x] for x in 'ABC')==('red','white','blue')
left=set(range(7));right=set(range(4,10));checks[67]=len(left&right)==3 and len(left|right)==10
schedules=[]
for order in permutations(['paint','cut']):
 t=2;ends={}
 for action in order:t+=dict(paint=2,cut=3)[action];ends[action]=t
 schedules.append(max(ends['paint']+5,ends['cut'])+4+3)
checks[68]=min(schedules)==16
props={'P':(True,False,False),'Q':(False,True,False),'R':(True,True,True),'S':(True,True,False)}
checks[71]=[n for n,(light,strong,letters) in props.items() if light and strong]==['R','S']
alloc=[[(6,0),(3,3)],[(5,1),(5,1)],[(4,2),(4,2)],[(6,0),(6,0)]]
materials={'P':('smooth',True),'Q':('rough',True),'R':('smooth',False)}
checks[79]=[q for q in permutations(materials) if materials[q[0]][1] and materials[q[1]][0]=='smooth' and materials[q[2]][0]=='rough']==[('P','R','Q')]
checks[74]=[all(a+b==6 for a,b in q) and sum(a for a,b in q)<=9 and sum(b for a,b in q)<=3 for q in alloc]==[True,False,False,False]
sequence='CCFCCFCC';checks[76]=sequence.count('C')==6 and sequence.count('F')==2 and min(n for n in range(1,6) if 2*n>=6 and n>=2)==3
# Mirror orbits after two perpendicular folds of an 8x8 sheet.
def orbit(p):
 x,y=p;return {(x,y),(8-x,y),(x,8-y),(8-x,8-y)}
a,b,c=orbit((2,2)),orbit((4,2)),orbit((4,4));checks[80]=(len(a),len(b),len(c),len(a|b|c))==(4,2,1,7)
outer={(r,c) for r,c in product(range(4),repeat=2) if not(r in (1,2) and c in (1,2))}
dominoes=[{(0,0),(0,1)},{(0,2),(0,3)},{(3,0),(3,1)},{(3,2),(3,3)},{(1,0),(2,0)},{(1,3),(2,3)}]
checks[82]=set.union(*dominoes)==outer and sum(map(len,dominoes))==len(outer)==12
paint={p:'white' for p in product(range(3),repeat=2)}
for p in paint:
 if p[0]==0:paint[p]='red'
 if p[1]==0:paint[p]='blue'
checks[83]=[list(paint.values()).count(k) for k in ['red','blue','white']]==[2,3,4]
weave={(r,c):('T' if (r+c)%2==0 else 'M') for r,c in product(range(3),range(4))}
checks[85]=list(weave.values()).count('T')==6 and weave[(2,3)]=='M'
colors=['red' if i==1 else 'blue' for i in range(3)];initial_view=[['tree','cloud'],['pond','house']];photo=[['house','pond'],['tree','cloud']]
fixed=[row[::-1] for row in photo[::-1]]
checks[88]=fixed==[['cloud','tree'],['pond','house']]
checks[89]=colors==['blue','red','blue']
flower=set(range(5));capA=flower-{0};capB=flower-{3};new=capB-capA
def swap(s,a,b):
 s=list(s);i=s.index(a);j=s.index(b);s[i],s[j]=s[j],s[i];return tuple(s)
start=('rock','bubble','fish');target=('bubble','fish','rock')
plans=[(('fish','bubble'),('bubble','rock')),(('fish','rock'),),(('bubble','rock'),('fish','bubble')),(('rock','fish'),('rock','bubble'))]
ends=[]
for plan in plans:
 s0=start
 for x,y in plan:s0=swap(s0,x,y)
 ends.append(s0)
checks[87]=[e==target for e in ends]==[True,False,False,False]
checks[90]=len(capA&capB)==3 and new=={0} and capA|new==flower and not(capA&new)
options=[('window','sky','body'),('body','window','sky'),('sky','body','window'),('window','body','sky')]
checks[92]=[q.index('window')<q.index('body') and q.index('sky')<q.index('body') for q in options]==[True,False,False,False]
joints={'P':set('ABC'),'Q':set('CDE'),'R':set('ADF'),'S':set('BEF')}
checks[93]=all(len(joints[a]|joints[b])==5 for a,b in combinations(joints,2)) and min(n for n in range(1,5) if any(len(set.union(*(joints[x] for x in q)))==6 for q in combinations(joints,n)))==3
def lr(p):x,y=p;return -x,y
def half(p):x,y=p;return -x,-y
original={'leaf':(-1,0),'dot':(0,1)}
p={n:lr(x) for n,x in original.items()};q={n:lr(half(lr(x))) for n,x in original.items()}
checks[94]=p=={'leaf':(1,0),'dot':(0,1)} and q=={'leaf':(1,0),'dot':(0,-1)}
upgrades=[min([2+(i==0)*2,3+(i==1)*2,4+(i==2)*2]) for i in range(3)]
checks[95]=upgrades==[3,2,2]
trials={'P':('light','thin'),'Q':('light','medium'),'R':('heavy','medium'),'S':('heavy','thin')}
checks[98]=all(trials[a][1]==trials[b][1] and trials[a][0]!=trials[b][0] for a,b in [('P','S'),('Q','R')])
valid=[]
reports=[(4,False),(3,True),(4,True)]
for n,cloth in product([3,4],[False,True]):
 scores=[int(a==n)+int(b==cloth) for a,b in reports]
 if sorted(scores)==[1,1,2]:valid.append((n,cloth))
checks[99]=valid==[(4,True)]
# Fixed orientation: 3-high rectangles cannot be stacked twice within height4.
checks[100]=6//2==3 and 4//3==1 and min(n for n in range(1,9) if n*3>=8)==3
assert all(checks.values()),{k:v for k,v in checks.items() if not v}
print(json.dumps({'passed':len(checks),'question_numbers':list(checks)}))
