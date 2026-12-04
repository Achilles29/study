"""Independent finite checks for explicitly specified design/observation models.
These checks do not assess artistic merit or validate all 100 items psychometrically.
"""
from itertools import permutations,product
from collections import Counter,deque
import json,csv
from pathlib import Path
checks={}
checks[61]=(4-2,3-1,1-2,3-4)==(2,2,-1,-1)
factors=[k for k in range(1,8) if max(k*x for x in (1,2,3))<=7]
checks[62]=max(factors)==2
checks[63]=min(n for n in range(1,7) if n>=5 and n>=1)==5
checks[64]=not any(sum(t)==5 and t[0]<t[1]<t[2] for t in product(range(1,6),repeat=3)) and min(sum(t) for t in product(range(1,5),repeat=3) if t[0]<t[1]<t[2])==6
cycles={'P':(1,2),'Q':(3,1),'R':(1,3),'S':(2,3)}
pairs=[('Q','R'),('Q','Q'),('R','R'),('P','S')]
checks[65]=[(a,b) for a,b in pairs if sum(cycles[a])+sum(cycles[b])==8 and cycles[a][0]+cycles[b][0]==cycles[a][1]+cycles[b][1]]==[('Q','R')]
reports=lambda s:(s=='leaf',s in ('leaf','water'),s!='bird')
checks[66]=[s for s in ('leaf','water','bird') if sum(reports(s))==2]==['water']
motifs={'P':(0,1,0),'Q':(1,0,1)}
choices=set(permutations('PPQ'));valid=[]
for s in choices:
 seq=sum((motifs[x] for x in s),())
 if all(a!=b for a,b in zip(seq,seq[1:])):valid.append(s)
checks[68]=valid==[('P','Q','P')]
cycle=[('move',2),('rest',1),('move',2),('rest',1),('move',2)]
checks[69]=(sum(t for _,t in cycle*2),sum(k=='rest' for k,_ in cycle*2))==(16,4)
a=[0,1,2];b=[2,1,0];joined=a+b[1:];checks[70]=(len(joined),2*len(joined))==(5,10)
# Source positions at three observation instants allow two distinct interpolations.
paths=((0,1,2,3,4),(0,1,2,1,4))
checks[72]=paths[0][::2]==paths[1][::2] and paths[0]!=paths[1]
sets=[set(t) for t in __import__('itertools').combinations(range(5),3)]
intersections=[len(set(a)&b) for a in __import__('itertools').combinations(range(5),4) for b in sets]
checks[73]=(min(intersections),max(intersections))==(2,3)
checks[74]=(-(-1),-1)==(1,-1) # observer's x reverses actor's anatomical left/right
valid=[s for s in permutations('KARE') if s.index('K')<s.index('R') and s.index('E')+1==s.index('A') and abs(s.index('A')-s.index('R'))>1]
checks[75]=set(valid)=={tuple('EAKR'),tuple('KREA')}
rows=[((4,2,2),(3,1,3)),((4,2,4),(3,1,3)),((4,2,2),(3,1,1)),((2,4,4),(3,1,3))]
checks[76]=[i for i,(t,w) in enumerate(rows) if t[0]>t[1]==t[2] and w[0]==w[2]>w[1]]==[0]
times=[0,2,5,9];dt=[b-a for a,b in zip(times,times[1:])]
checks[79]=(dt[::-1],sum(dt)*2)==([4,3,2],18)
checks[80]=tuple((x+1)*2 for x in (2,4))==(6,10) and tuple(x*2+1 for x in (2,4))!=(6,10)
# Trial design: brightness remains perfectly tied to display order after P/Q swap.
trials=[('P',1,1),('Q',2,0),('Q',1,1),('P',2,0)]
checks[81]=all((order==1)==bool(bright) for _,order,bright in trials) and {p for p,_,b in trials if b}=={'P','Q'}
checks[82]=[full for full in ('L','M') if sum((full=='L',full=='M',full!='L'))==1]==['L']
allowed={'A':set('BC'),'B':set('ACD'),'C':set('AB'),'D':set('B')}
partitions=[(('A','B'),('C','D')),(('A','C'),('B','D')),(('A','D'),('B','C'))]
checks[83]=[s for s in partitions if all(b in allowed[a] and a in allowed[b] for a,b in s)]==[partitions[1]]
checks[85]=(12//2,12-2-2)==(6,8)
ring=['up','right','down','left'];i=ring.index('down');checks[86]=ring[i:]+ring[:i]==['down','left','up','right']
slowed=[x*2 for x in [1,2,1]];checks[87]=slowed[0]+slowed[2]==4 and sum(slowed)==8
cards={'A':(0,0),'B':(0,1),'C':(1,1),'D':(1,0)}
diff=lambda a,b:sum(x!=y for x,y in zip(cards[a],cards[b]))
checks[88]=all(diff(a,b)==1 for a,b in [('A','B'),('B','C'),('C','D'),('D','A')]) and all(diff(a,b)==2 for a,b in [('A','C'),('B','D')])
source={'L':('wide','slow'),'M':('small','slow'),'N':('wide','fast')};valid=[]
for p,q,r in permutations(source):
 if source[p][1]=='fast' and source[p][0]!='small' and source[q][0]=='wide' and source[q][1]!='fast':valid.append((p,q,r))
checks[89]=valid==[('N','L','M')]
patterns=['ABCABC','ABACBC','ABCCAB','ABCACB']
checks[91]=[s for s in patterns if Counter(s)==Counter('AABBCC') and all(a!=b for a,b in zip(s,s[1:])) and sum((a,b)==('A','B') for a,b in zip(s,s[1:]))==2]==['ABCABC']
stages=set('AB');stages.remove('A');stages.add('C');stages.add('A');stages.remove('B');checks[92]=stages==set('AC')
slots={'D':{1,2},'A':{2,3},'B':{1}}
assignments=[dict(zip(slots,values)) for values in permutations((1,2,3)) if all(value in slots[k] for k,value in zip(slots,values))]
checks[93]=assignments==[{'D':2,'A':3,'B':1}] and not any(a['A']==2 for a in assignments)
checks[94]=list(reversed(['centre','left','centre','right','centre']))==['centre','right','centre','left','centre']
base=('large','fast');newtests=[('small','fast'),('large','slow'),('small','slow'),('large','fast')]
checks[95]=[s for s in newtests if s[0]!=base[0] and s[1]==base[1]]==[('small','fast')]
graph={'B':['T'],'T':['D','P'],'D':['T'],'P':[]};q=deque([('B',False,0)]);seen=set();best=None
while q:
 node,hasleaf,n=q.popleft()
 if (node,hasleaf) in seen:continue
 seen.add((node,hasleaf))
 if node=='P' and hasleaf:best=n;break
 q.extend((nxt,hasleaf or nxt=='D',n+1) for nxt in graph[node])
checks[96]=best==4
mirror={'left':'right','up':'up'}
checks[97]=[mirror[x] for x in reversed(['left','up'])]==['up','right']
actualA,actualB=8/2,9/3;checks[98]=actualA>actualB and actualA/4<actualB/1
parents={1:(),2:(1,),3:(),4:(2,3),5:(3,),6:()}
def originals(n):return {n} if not parents[n] else set.union(*(originals(v) for v in parents[n]))
checks[99]=set.union(*(originals(n) for n in (4,5,6)))=={1,3,6}
sequence='LR'*5;starts=[i for i in range(len(sequence)-2) if sequence[i:i+3]=='LRL']
from itertools import combinations
validpacks=[t for n in range(len(starts)+1) for t in combinations(starts,n) if all(b-a>=3 for a,b in zip(t,t[1:]))]
checks[100]=max(map(len,validpacks))==2 and (0,4) in validpacks and 10-2*3==4
# Compare the internally labelled branch configurations under rigid quarter-turns.
base=((0,0),(0,3),(1,1),(-2,2))
def rotate(point,n):
 x,y=point
 for _ in range(n):x,y=y,-x
 return x,y
rotations={tuple(rotate(v,n) for v in base) for n in range(4)}
figures={'A':tuple(rotate(v,1) for v in base),'B':tuple((-x,y) for x,y in base),'C':tuple(rotate(v,2) for v in base),'D':tuple(rotate(v,1) for v in ((0,0),(0,3),(-2,1),(1,2)))}
checks[77]=[k for k,v in figures.items() if v in rotations]==['A','C']
failed=[n for n,ok in checks.items() if not ok]
assert not failed,failed
print(json.dumps({'model_checks':len(checks),'passed':len(checks),'questions':sorted(checks),'scope':'Finite scenario checks; not empirical difficulty validation.'}))
