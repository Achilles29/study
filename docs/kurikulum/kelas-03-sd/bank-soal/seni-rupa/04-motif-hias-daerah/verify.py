"""Limited independent models for placement, symmetry, production and finite arrangements."""
from itertools import product,permutations,combinations
import json
checks={}
checks[61]=[n for n in range(1,10) if 4*n+2*(n-1)+6==34]==[5]
checks[62]='DB'+'T'+'DBT'=='DBTDBT'
def cw(p):x,y=p;return y,-x
def lr(p):x,y=p;return -x,y
unit={(0,1),(1,0),(0,-1),(-1,0)}
checks[63]={cw(cw(cw(p))) for p in unit}==unit
pattern=[1,-1,1,1,1,-1];turned=[-x for x in pattern[::-1]]
checks[64]=any(a==b for a,b in zip(pattern,pattern[1:])) and any(a==b for a,b in zip(turned,turned[1:]))
initial={(-1,0),(0,1)};target={(-1,0),(0,-1)}
checks[65]={lr(cw(cw(p))) for p in initial}==target
checks[68]=(4/2>=1) and not(1/2>=1)
perimeter=set([(x,y) for x in range(6) for y in [0,3]]+[(x,y) for x in [0,5] for y in range(4)])
checks[69]=len(perimeter)==16
old=[(0,4),(6,10),(12,16)]
checks[71]=not any(all(x+4+1<=a or b+1<=x for a,b in old) for x in range(13))
checks[73]={lr(lr(p)) for p in initial}==initial
checks[75]=[g for g in range(10) if 3+5+3+2*g==15]==[2]
marked=[set(q) for q in combinations(range(8),4)]
half=[s for s in marked if {(i+4)%8 for i in s}==s]
quarter=[s for s in half if {(i+2)%8 for i in s}==s]
checks[76]=len(half)==6 and len(quarter)==2 and len([s for s in half if s not in quarter])==4
checks[77]=len({cw(p) for p in [(0,1)]})==1 and cw((0,1))!=(0,1)
features={'P':('pointed','left'),'Q':('pointed','right'),'R':('round','right')}
checks[78]=[(a,b) for a,b in combinations(features,2) if features[a][0]==features[b][0] and features[a][1]!=features[b][1]]==[('P','Q')]
checks[81]=cw(cw(cw(cw((1,0)))))==(1,0)
checks[82]=lr((1,1))==(-1,1) and cw(cw((1,1)))==(-1,-1)
short='DT'*6;long='DTDTDTB'*2
checks[83]=[i for i in range(4,7) if short[i]!=long[i]]==[6]
def ok_line(s):return s[0]==s[-1]=='B' and s.count('D')==3 and 'DD' not in s
poss=[''.join(q) for n in range(3,9) for q in product('BD',repeat=n) if ok_line(''.join(q))]
checks[84]=min(s.count('B') for s in poss)==4
checks[85]=(cw((1,-1)),cw(cw((1,-1))))==((-1,-1),(-1,1))
checks[87]=(2-3,8-7)==(-1,1) and len({2-3,8-7})==2
checks[88]=((24-(4*4+3*2))/2,(24-(5*4+4*1))/2)==(1,0)
checks[91]=[(a,b) for a,b in product(range(4),repeat=2) if a+b==3 and a+2*b==5 and 2*a+b==4]==[(1,2)]
checks[92]=len([q for q in permutations('ABCD') if q.index('A')<q.index('B')<q.index('D') and q.index('C')<q.index('D')])==3
checks[93]=min(d for d in range(-8,9) if 1+d>=2 and 12-(7+d)>=2)==1
triple={(0,1):'flower',(-1,0):'leaf',(1,0):'dot'}
checks[94]={cw(cw(p)):s for p,s in triple.items()}=={(0,-1):'flower',(1,0):'leaf',(-1,0):'dot'}
matches=[q for q in permutations(['cloud','ovals','diagonal']) if q[0]!='diagonal' and q[1]!='cloud' and q[2] not in ['cloud','ovals']]
checks[95]=matches==[('cloud','ovals','diagonal')]
checks[96]=not any(all(q[i]!=q[(i+1)%9] for i in range(9)) for q in product('BD',repeat=9))
cells={(r,c) for r,c in product(range(3),repeat=2)}-{(0,0)}
def symmetric(s):return {(r,2-c) for r,c in s}==s and {(2-r,c) for r,c in s}==s
fixes=[s for n in range(9) for s in combinations(cells,n) if symmetric(cells-set(s))]
checks[97]=min(map(len,fixes))==3 and set(next(s for s in fixes if len(s)==3))=={(0,2),(2,0),(2,2)}
checks[98]='DB'*12=='DBDB'*6
arrow={(0,2),(-1,0),(1,0),(0,-1)}
checks[99]={lr(p) for p in arrow}==arrow and {(x,-y) for x,y in arrow}!=arrow
assert all(checks.values()),{k:v for k,v in checks.items() if not v}
print(json.dumps({'passed':len(checks),'question_numbers':list(checks)}))
