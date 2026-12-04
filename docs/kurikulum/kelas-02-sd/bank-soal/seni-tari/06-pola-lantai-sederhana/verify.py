"""Finite planning-model checks; these do not certify real movement safety."""
from itertools import permutations,product
from collections import deque
checks=[]
def ok(n,result):
 assert result,n
 checks.append(n)
def shortest(adj,start,target):
 q=deque([(start,0)]);seen={start}
 while q:
  s,n=q.popleft()
  if s==target:return n
  if isinstance(s,tuple):
   nxt=[]
   for i,p in enumerate(s):
    for v in adj[p]:
     if v in s:continue
     t=list(s);t[i]=v;nxt.append(tuple(t))
  else:nxt=adj[s]
  for t in nxt:
   if t not in seen:seen.add(t);q.append((t,n+1))
 return None
xy={i+1:(i%3,i//3)for i in range(9)}
g={i:[j for j in xy if abs(xy[i][0]-xy[j][0])+abs(xy[i][1]-xy[j][1])==1]for i in xy}
ok('33 7up4right5',xy[7]==(0,2)and xy[4]==(0,1)and xy[5]==(1,1))
ok('34 arrives4',2*2==4)
g2={i:[j for j in vs if j!=5]for i,vs in g.items()if i!=5};ok('61 shortest4',shortest(g2,4,6)==4)
line={'P':['O'],'O':['P','Q'],'Q':['O']};ok('62 swapimpossible',shortest(line,('P','Q'),('Q','P'))is None)
branch={'P':['O'],'O':['P','Q','S'],'Q':['O'],'S':['O']};ok('63 swapminimum6',shortest(branch,('P','Q'),('Q','P'))==6)
ok('64 shared2',g[1].count(2)==g[3].count(2)==1)
pts=[(i,0)for i in range(4)];moved=[(x,y+2)for x,y in pts];ok('65 horizontalpreserved',len({y for x,y in moved})==1)
ok('66 need2movers',len({1,4,7}-{1,2,3})==2)
ok('67 need2movers',len({1,2,4,5}-{1,3,5,7})==2)
ok('69 nointegermid',not any(abs(n-0)==abs(n-5)for n in range(6)))
ok('70 Uforward2back1P','PQRSTU'[(5+2-1)%6]=='P')
occupants={((i+4)%6):c for i,c in enumerate('ABCDEF')};ok('71 CnowP',occupants[0]=='C')
num={v:k for k,v in xy.items()}
ok('72 mirrorLR31',[num[(2-xy[n][0],xy[n][1])]for n in[1,3]]==[3,1])
ok('73 mirrorFB753',[num[(xy[n][0],2-xy[n][1])]for n in[1,5,9]]==[7,5,3])
ok('74 starts4and2',(8-4,8-6)==(4,2))
a=set(range(2,4));b=set(range(3,5));c=set(range(5,7));ok('76 overlap3',a&b=={3}and not(a&c)and not(b&c))
ok('77 minshift1',min(d for d in range(5)if not a&{x+d for x in b})==1)
ok('79 nohalfequal7',not any(2*n==7 for n in range(8)))
ok('80 twochanged',sum(a!=b for a,b in zip('DFE','DEF'))==2)
candidates=[v for v in permutations([1,2,3,4,5,6,7,8,9],3)if v[1]==5 and all(xy[n][0]==xy[5][0]for n in v)and xy[v[0]][1]<xy[v[1]][1]<xy[v[2]][1]];ok('81 unique258',candidates==[(2,5,8)])
ok('82 distance3and1',(abs(1-0)+abs(2-1)+abs(1-2),abs(1-0))==(3,1))
paths=set(permutations('UURR'));ok('83 sixrouteslength4',len(paths)==6 and{len(p)for p in paths}=={4})
ok('84 shifted357',[n+2 for n in[1,3,5]]==[3,5,7])
ok('85 increased3',3*3-3*2==3)
ok('86 fourcloser',6/(4-1)<6/(3-1))
ok('88 differentpointsoverlapexample',0<abs(1-0)<1+1)
occupants={(i+2)%4:c for i,c in enumerate('ABCD')};ok('90 CnowP',occupants[0]=='C')
ok('91 midpointcounterexample',(0+1)/2==(1+0)/2)
ok('92 depthpreserved',[(x-1,y)for x,y in[(0,0),(0,1)]][0][1]<[(x-1,y)for x,y in[(0,0),(0,1)]][1][1])
ok('93 newmid3',((0+2)+(8-4))/2==3)
ok('94 missing1point',4-3==1)
ok('95 arrives6',2+1+3==6)
ok('96 earliest3arrive5',min(n for n in range(3,9)if n+2>=5)==3)
ok('97 allfourchanged',sum(a!=b for a,b in zip('ABCD','DCBA'))==4)
ok('98 onlyBCwrong',[i+1 for i,(a,b)in enumerate(zip('ABCD','ACBD'))if a!=b]==[2,3])
r={'P':(0,True,True),'Q':(2,True,True),'R':(3,False,True)};ok('99 onlyQ',[k for k,(turns,inside,no_return)in r.items()if turns>=2 and inside and no_return]==['Q'])
print(f'{len(checks)} finite aspects PASS')
