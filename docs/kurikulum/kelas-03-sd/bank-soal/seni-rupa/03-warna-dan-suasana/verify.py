"""Finite checks for recipes, palette constraints, layouts and colour roles."""
from itertools import permutations,product,combinations
import json
checks={}
checks[61]=3*2==6 and 6+3==9 and 9>8
checks[62]=(9-(6-2),3-1)==(5,2)
checks[63]=list('ABC')[::-1]==list('CBA') and 'ABC'[1]=='CBA'[1]=='B'
warm={'M','J','K'};cool={'B','H','U'}
choices=[['M','J','K','B','H'],['M','J','K','B','M'],['M','J','K','B'],['M','J','H','B','B']]
checks[64]=[i for i,p in enumerate(choices) if len(p)==5 and len(set(p))==5 and sum(x in warm for x in p)==3 and sum(x in cool for x in p)==2]==[0]
wheel=['M','J','K','H','B','U'];runs=[wheel[i:]+wheel[:i] for i in range(6)];runs=[x[:3] for x in runs]
checks[65]=[p for p in runs if 'B' in p and 'U' not in p]==[['K','H','B']]
pairs=[set('MH'),set('KU'),set('BJ')];base=set('MHK')
checks[66]=[c for c in ['U','B','J','M'] if sum(p<=(base|{c}) for p in pairs)==2]==['U']
checks[69]=(2*2+2*1,2*1,2*1)==(6,2,2)
checks[71]=[p for p in permutations('ARS') if p.index('A')<p.index('S')<p.index('R')]==[tuple('ASR')]
records={'P':('yellow','blue'),'Q':('white','blue'),'R':('yellow','red')}
checks[73]=[(a,b) for a,b in combinations(records,2) if records[a][0]==records[b][0]=='yellow' and records[a][1]!=records[b][1]]==[('P','R')]
checks[74]=(3-2,4-(2+2),2-2)==(1,0,0)
checks[75]=sum(x==('warm','dark') for x in [('cool','dark'),('warm','light'),('warm','dark')])==1
paint={'A':'blue','B':'red','C':'blue','D':'yellow'}
orders=[q for q in permutations(paint) if q.index('A')<q.index('B')<q.index('C')]
checks[76]=min(sum(paint[a]!=paint[b] for a,b in zip(q,q[1:])) for q in orders)==3
# A positive overlap plus exposed portions of both equal sheets gives three regions.
def region_types(a,b):
 result=set()
 for x in range(min(a[0],b[0]),max(a[1],b[1])):
  ya=a[0]<=x<a[1];bb=b[0]<=x<b[1]
  if ya and bb:result.add('green')
  elif ya:result.add('yellow')
  elif bb:result.add('blue')
 return result
checks[78]=region_types((0,110),(0,110))=={'green'} and region_types((0,110),(55,165))=={'green','yellow','blue'} and region_types((0,110),(125,235))=={'yellow','blue'} and region_types((0,110),(125-70,235-70))=={'green','yellow','blue'}
grid=list('MMBBKKKBM')
def repaired(a,b):
 g=grid[:];g[a],g[b]=g[b],g[a]
 return all(len({g[i] for i in ids})==3 for ids in [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8)])
checks[79]=[repaired(a,b) for a,b in [(1,4),(0,4),(1,5),(1,6)]]==[True,False,False,False]
valid=[p for p in set(permutations('MMBBKK')) if p[0]=='M' and p[-1]=='K' and all(a!=b for a,b in zip(p,p[1:]))]
checks[82]=len(valid)==4
checks[83]=all(w==b for w,b in [(1,1),(2,2),(3,3)])
checks[85]=[p for p in permutations('ABCD') if p.index('A')<p.index('B')<p.index('C')<p.index('D')]==[tuple('ABCD')]
colors={'M':('warm','primary'),'B':('cool','primary'),'J':('warm','secondary'),'H':('cool','secondary')}
valid=[]
for p in permutations(colors):
 if p[0]!='M':continue
 if any(colors[p[a]][0]==colors[p[b]][0] for a,b in [(0,1),(2,3)]):continue
 if any(colors[p[a]][1]==colors[p[b]][1] for a,b in [(0,2),(1,3)]):continue
 valid.append(p)
checks[86]=len(valid)==3
checks[88]=(2*2==4) and (2*1==2) and (4,1+1)==(4,2)
samples={'X':('yellow','light'),'Y':('blue','dark'),'Z':('yellow','dark')}
checks[89]=[(a,b) for a,b in product(samples,repeat=2) if samples[a][1]=='light' and samples[b][1]=='dark' and samples[a][0]!=samples[b][0]]==[('X','Y')]
# Mirror left-right, then a quarter-turn clockwise on a 2x2 grid.
initial=[[1,0],[0,1]];mirror=[row[::-1] for row in initial];turned=[list(row) for row in zip(*mirror[::-1])]
checks[91]=mirror==[[0,1],[1,0]] and turned==initial
checks[92]=min(5,7)==5 and 7-5==2
checks[94]=[(f,h,o) for f,h,o in product(range(1,6),repeat=3) if h==f+1 and o==f+2 and f!=1]==[(2,3,4),(3,4,5)]
checks[96]=max({'P':4,'Q':5,'R':3},key={'P':4,'Q':5,'R':3}.get)=='Q'
palettes=[set(p) for p in combinations('MJK B H U'.replace(' ',''),3) if sum(x in warm for x in p)==2 and sum(x in cool for x in p)==1 and sum(pair<=set(p) for pair in pairs)==1]
checks[97]=len(palettes)==6
checks[98]=(2+1,0+1)==(3,1)
assert all(checks.values()),{k:v for k,v in checks.items() if not v}
print(json.dumps({'passed':len(checks),'question_numbers':list(checks)}))
