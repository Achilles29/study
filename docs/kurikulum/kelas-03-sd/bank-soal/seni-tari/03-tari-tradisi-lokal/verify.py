"""Independent finite checks of stated classroom scenarios, not tests of artistic merit."""
from itertools import product,permutations,combinations
from collections import deque
import json
checks={}
checks[64]=[(i,3+i+2) for i in range(1,7) if 3+i+2<=8][-1]==(3,8)
checks[69]=len(set('PQR')|set('QRS'))==4 and (4+1)//2==2
versions={'L':('A','B','C'),'M':('A','D','C'),'N':('A','B','F'),'O':('E','D','C')}
valid={k:v for k,v in versions.items() if v[0]=='A' and v[2]=='C'}
checks[70]=set(valid)=={'L','M'} and valid['L'][1]!=valid['M'][1]
valid=[s for s in permutations('SPGY') if s.index('G')+1==s.index('Y') and s[-1]=='S' and s[0]!='P']
checks[71]=valid==[tuple('GYPS')]
rangeA={len(set(a)&set(b)) for a in combinations(range(9),6) for b in combinations(range(9),4)}
rangeB={len(set(a)&set(b)) for a in combinations(range(6),4) for b in combinations(range(6),5)}
checks[72]=rangeA=={1,2,3,4} and rangeB=={3,4} and {('less' if a<b else 'equal' if a==b else 'greater') for a in rangeA for b in rangeB}=={'less','equal','greater'}
origins=['Gayo/Aceh','Minang/Sumbar','Surakarta/Jateng','Papua'];moved=origins[-1:]+origins[:-1]
moved[0],moved[1]=moved[1],moved[0]
moved[1],moved[3]=moved[3],moved[1]
checks[74]=moved==[origins[0],origins[2],origins[1],origins[3]]
repaired=moved[:];repaired[1],repaired[2]=repaired[2],repaired[1]
checks[74]=checks[74] and repaired==origins
# Construct individual profiles, then count the required child/task follow-ups.
profiles=[(1,1)]*4+[(1,0)]*2+[(0,1),(0,0)]
checks[77]=sum(a for a,b in profiles)==6 and sum(b for a,b in profiles)==5 and (sum(not(a and b) for a,b in profiles),sum(2-a-b for a,b in profiles))==(4,5)
fields={'N':set('GL'),'M':set('GI'),'P':set('IL'),'Q':set('G')}
checks[78]=[pair for pair in combinations(fields,2) if set.union(*(fields[k] for k in pair))==set('GIL')]==[('N','M'),('N','P'),('M','P'),('P','Q')]
availability={'A':{1,4},'B':{3},'C':{3}}
checks[80]=not any(all(day in availability[k] for k,day in zip(availability,days)) for days in permutations([1,3,4]))
row=list(range(1,12));row=row[2:-1];before=row.index(6)+1
possible=[]
for i in range(len(row)+1):
 new=row[:i]+[0]+row[i:]
 if new.index(6)==len(new)//2:possible.append(i)
checks[81]=before==4 and possible==list(range(4))
records={'P':('L',10,'live','out'),'Q':('L',10,'recorded','out'),'R':('M',10,'recorded','out'),'S':('M',10,'recorded','inside')}
valid=[]
for a,b in [('P','Q'),('P','R'),('Q','S'),('R','S')]:
 x,y=records[a],records[b]
 if all(x[i]==y[i] for i in [0,1,3]) and x[2]!=y[2]:valid.append((a,b))
checks[82]=valid==[('P','Q')]
lengths={'P':2,'Q':3,'R':4,'S':1};subsets=[set(s) for n in range(5) for s in combinations(lengths,n)]
valid=[s for s in subsets if {'P','S'}<=s and bool(s&{'Q','R'}) and sum(lengths[k] for k in s)<=6]
checks[84]=valid==[set('PQS')]
ready=9*60+5;windowend=9*60+10;end=ready+5+10+5
checks[85]=ready+5<=windowend and end==9*60+25
checks[87]=(4>6/2,5>10/2,5-4)==(True,False,1)
valid=[s for s in permutations('SPGY') if abs(s.index('S')-s.index('P'))>1]
checks[88]=len(valid)==12
visits={'K':set('SP'),'L':set('PG'),'M':set('GY'),'N':set('SY')}
robust=[]
for n in range(1,5):
 for plan in combinations(visits,n):
  if all(set().union(*(visits[k] for k in plan if k!=cancel))==set('SPGY') for cancel in plan):robust.append(plan)
checks[90]=robust==[('K','L','M','N')]
base=[x for x in permutations('PQRS') if x.index('P')<x.index('Q') and x.index('R')<x.index('S')]
extra=[('Q','R'),('P','R'),('Q','S'),('R','Q')]
counts=[len([x for x in base if x.index(a)<x.index(b)]) for a,b in extra]
checks[92]=counts[0]==1 and all(n>1 for n in counts[1:])
checks[93]=[(a,b) for a,b in product((1,3),(2,4)) if a<b]==[(1,2),(1,4),(3,4)]
checks[96]=(2+1==0+3) and 2/4>0/1 and 1/1>3/4
# Singleton equality queries: after k distinct NO replies, 4-k candidates remain.
checks[95]=min(k for k in range(5) if 4-k<=1)==3
texts={'A':{'L'},'B':{'L','M'},'C':{'M'}}
plans=[(a,b) for a,b in permutations(texts,2) if 'L' in texts[a] and 'M' in texts[b]]
checks[98]=set(plans)=={('A','B'),('A','C'),('B','C')}
records={'A':('N','L','hall'),'B':('N','M','hall'),'C':('O','L','hall'),'D':('N','L','auditorium')};valid=[]
for n in range(1,4):
 for columns in combinations(range(3),n):
  matching=[k for k,v in records.items() if all(v[c]==records['A'][c] for c in columns)]
  if matching==['A']:valid.append(columns)
checks[99]=valid==[(0,1,2)]
# Gossip model: each selected pair receives the union of their card types.
start=(1,2,4);q=deque([(start,0)]);seen={start};minimum=None
while q:
 state,n=q.popleft()
 if state==(7,7,7):minimum=n;break
 for a,b in combinations(range(3),2):
  nxt=list(state);nxt[a]=nxt[b]=state[a]|state[b];nxt=tuple(nxt)
  if nxt not in seen:seen.add(nxt);q.append((nxt,n+1))
checks[100]=minimum==3
cases=[((1,1),(0,1)),((1,0),(0,1)),((1,1),(0,0)),((1,1),(1,1))]
sourceok=lambda pair:all((not scarf) or forward for scarf,forward in pair)
summaryok=lambda pair:all((not forward) or scarf for scarf,forward in pair)
checks[68]=[i for i,c in enumerate(cases) if sourceok(c) and not summaryok(c)]==[0]
checks[83]=[t for t in product('LM',repeat=3) if t[0]!=t[1] and t[1]==t[2] and t.count('L')<=1]==[('L','M','M')]
assert all(checks.values()),[n for n,ok in checks.items() if not ok]
print(json.dumps({'models':len(checks),'passed':len(checks),'questions':sorted(checks),'scope':'Finite stated scenarios only; no empirical difficulty or performance assessment.'}))
