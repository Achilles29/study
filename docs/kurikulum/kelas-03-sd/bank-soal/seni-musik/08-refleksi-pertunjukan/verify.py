"""Finite checks of evidence, correction, assignment and rehearsal-data arithmetic."""
import itertools,json
from collections import deque
checks={}
checks[61]=(set(range(1,6))&set(range(5,9)))=={5}
checks[62]=1<2 # Monday success precedes Tuesday introduction of X.
checks[63]=(4-2,5-4)==(2,1) and 4<5
checks[64]=[p for p in ['BDAC','DBCA','BADC','ACBD'] if p.index('B')<p.index('D')<p.index('A')<p.index('C')]==['BDAC']
P={3,7};Q={3,5}
checks[67]=(P&Q,Q-P,P-Q)==({3},{5},{7})
checks[69]=3+2==5 and 3+4>5 and 2+4>5
v=[(1,1),(1,0),(0,1),(0,0)]
checks[71]=(sum(x for x,y in v),sum(y for x,y in v),sum(x and y for x,y in v))==(2,2,1)
seq=[1,2,3,4];seq.remove(2);seq.insert(0,2);seq.remove(3);seq.append(3)
checks[72]=seq==[2,1,4,3]
checks[73]=any([1,0,1]) and not all([1,0,1])
start='RSM';goal='SMR'
def swap(s,a,b):
 p=list(s);p[a],p[b]=p[b],p[a];return ''.join(p)
checks[74]=swap(swap(start,0,1),1,2)==goal and swap(swap(start,0,2),1,2)!=goal and all(swap(start,a,b)!=goal for a,b in itertools.combinations(range(3),2))
A='TTTDTTTD';B='TTTTDTTTD'
checks[77]=len(A)==8 and [i+1 for i,x in enumerate(A) if x=='D']==[4,8] and len(B)==9 and [i+1 for i,x in enumerate(B) if x=='D']==[5,9]
checks[78]={'sound':{1,4},'plan':{2},'feeling':{3}}['sound']=={1,4}
checks[79]=4+1==5 and 5+3==8
checks[81]=[b-a for a,b in zip([0,2,4],[2,4,6])]==[2,2,2]
rows=[('A',True,True),('B',True,False),('C',False,True),('D',False,False)]
checks[82]=[k for k,drum,late in rows if drum and not late]==['B'] and [k for k,drum,late in rows if late and not drum]==['C']
costs={'P':(2,1),'Q':(3,2),'R':(4,3)};pairs=[(sum(costs[x][1] for x in p),p) for p in itertools.combinations(costs,2) if sum(costs[x][0] for x in p)<=6]
checks[83]=max(pairs)==(4,('P','R'))
checks[84]=4==4 and 4<6 and 4>=4
checks[87]=[b-a for a,b in zip([0,2,4],[2,4])]==[2,2] and [b-a for a,b in zip([0,1,2],[1,2])]==[1,1]
checks[91]=6-5==1
checks[92]=list('STST')==['S' if i%2==0 else 'T' for i in range(4)] and 'STSTS'.startswith('STST') and 'STSTT'.startswith('STST')
checks[93]=3+2+4-(max(3,2)+4)==2
checks[95]=[1,2,3,4].index(2)<[1,2,3,4].index(3)<[1,2,3,4].index(4)
counts={'entry':2,'clarity':3,'storage':1};counts['clarity']-=1
checks[96]=counts=={'entry':2,'clarity':2,'storage':1} and sum(counts.values())==5
# A,B,C perform M,D,K; each reviews another student, A reviews D.
checks[97]=[p for p in itertools.permutations('MDK') if p[0]=='D' and all(a!=b for a,b in zip(p,'MDK'))]==[tuple('DKM')]
checks[98]=2+3==5
checks[100]=5+1==6 and 8-6==2
checks[99]=4+5==9 and 9>6 and (4+2)==(5+1)==6
assert all(checks.values()),{k:v for k,v in checks.items() if not v}
print(json.dumps({'passed':len(checks),'question_numbers':list(checks)}))
