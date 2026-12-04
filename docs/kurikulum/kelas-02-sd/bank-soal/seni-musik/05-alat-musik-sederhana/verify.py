"""Model terbatas pemilihan, persediaan, giliran; tidak memprediksi akustik alat nyata."""
from itertools import product,permutations,combinations
from functools import lru_cache
checks=0
def ck(n,x,y):
 global checks
 assert x==y,(n,x,y)
 checks+=1
ck(61,[s for s in permutations('SM')if s[0]in'SM'and s[1]=='M'],[tuple('SM')])
ck(62,[(m,r)for m in range(5)for r in range(5)if m+r==4 and m>r and r>0],[(3,1)])
initial=('marakas','rebana');current=[initial[1],initial[0]];current[1]=initial[1]
ck(63,tuple(current),('rebana','rebana'))
# Comparison-query decision tree: permutations from soft to loud with P above Q.
worlds=frozenset(s for s in permutations('PQR')if s.index('P')>s.index('Q'))
@lru_cache(None)
def comparisons(ws):
 if len(ws)<=1:return 0
 best=9
 for a,b in combinations('PQR',2):
  yes=frozenset(s for s in ws if s.index(a)>s.index(b));no=ws-yes
  if yes and no:best=min(best,1+max(comparisons(yes),comparisons(no)))
 return best
ck(64,comparisons(worlds),2)
methods={'A':set('P'),'B':set('G'),'C':set('PG')}
ck(65,{s[1]for s in permutations('ABC')if all(t in methods[a]for t,a in zip('GPG',s))},{'A'})
ck(66,(5+4-2,8-(5+4-2)),(7,1))
conflict=[(0,1),(1,2),(0,2)]
ck(67,[k for k in range(1,4)if any(all(s[a]!=s[b]for a,b in conflict)for s in product(range(k),repeat=3))],[3])
ck(68,({'material':'wood','method':'hit'}['material'],{'material':'plastic','method':'shake'}['method']),('wood','shake'))
ck(69,[s for s in permutations('PQR')if s.index('Q')<s.index('R')<s.index('P')],[tuple('QRP')])
ck(70,max(len(s)for k in range(5)for s in set(permutations('RRBB',k))if s.count('R')<=1 and s.count('B')<=1)+1,3)
ck(71,(min(3,5//2),3-2,5-2*2),(2,1,1))
card={'A':('plastic','shake'),'B':('wood','shake'),'C':('wood','hit'),'D':('plastic','hit')}
ck(73,[p for p in combinations('ABCD',2)if card[p[0]][0]==card[p[1]][0]=='wood'and card[p[0]][1]!=card[p[1]][1]],[('B','C')])
ck(74,[(a,b)for a,b in product(range(3),repeat=2)if a+b==2 and 2+a<=3 and 1+b<=2],[(1,1)])
# During one count, only the idle child may exchange its instrument with the table.
def min_changes():
 dp={('d','m'):0}
 for required in'dmsd':
  nxt={}
  for held,cost in dp.items():
   for player in range(2):
    if held[player]!=required:continue
    idle=1-player
    for new in'dms':
     if new==held[player]:continue
     state=list(held);state[idle]=new;state=tuple(state)
     value=cost+(new!=held[idle]);nxt[state]=min(nxt.get(state,999),value)
  dp=nxt
 return min(dp.values())
ck(75,min_changes(),2)
labels=['M','R','X'];valid=[]
for contents in permutations(labels):
 if any(a==b for a,b in zip(labels,contents)):continue
 if contents[2]=='M':valid.append(contents)
ck(76,valid,[('R','X','M')])
ck(78,(2+1,3),(3,3))
boxes={'1':['A'],'2':['B'],'3':['C']};boxes['2'].append(boxes['1'].pop());boxes['3']+=boxes['2'];boxes['2']=[]
ck(80,(boxes['1'],boxes['2'],set(boxes['3'])),([],[],{'A','B','C'}))
features={'A':('wood','hit'),'B':('plastic','hit'),'C':('wood','shake'),'D':('plastic','shake')}
ck(81,[p for p in combinations('ABCD',2)if all(features[p[0]][i]!=features[p[1]][i]for i in [0,1])],[('A','D'),('B','C')])
ck(83,[k for k in range(1,4)if any(all(a!=b for a,b in zip(s,s[1:]))for s in product(range(k),repeat=3))],[2,3])
ck(84,[extra for extra in['M','R']if all(('MMR'+extra).count(t)-(lost==t)>=1for lost in set('MMR'+extra)for t in'MR')],['R'])
ck(86,len([s for s in permutations('abcd')if s.index('a')<s.index('b')and s.index('c')<s.index('d')]),6)
ck(87,[s for s in permutations('ABC')if s[-1]=='B'and sum({'A':2,'B':1,'C':2}[k]for k in s)==5],[tuple('ACB'),tuple('CAB')])
ck(89,[(r,m)for r,m in product(range(4),repeat=2)if r==3-r and m==3-m],[])
p={'R':1,'M':2};q={'R':2,'M':1};valid=[]
for x,y in product('RM',repeat=2):
 a=p.copy();b=q.copy();a[x]-=1;b[x]+=1;b[y]-=1;a[y]+=1
 if a=={'R':2,'M':1}and b=={'R':1,'M':2}:valid.append((x,y))
ck(90,valid,[('M','R')])
from collections import Counter
p=Counter('MMR');q=Counter('MRR');p['M']-=1;q['M']+=1;q['R']-=1;p['R']+=1
ck(91,(sum(p.values()),sum(q.values()),p==Counter('MMR')),(3,3,False))
ck(92,[t for t in'MR'if {'M':3-(t=='M'),'R':1-(t=='R')}=={'M':2,'R':1}and {'M':1+(t=='M'),'R':1+(t=='R')}=={'M':2,'R':1}],['M'])
ability={'A':'KG','B':'K','C':'GM'}
ck(94,[s for s in permutations('KGM')if all(t in ability[k]for k,t in zip('ABC',s))],[tuple('GKM')])
blow={1,3};press={2,4};possible=[]
for actor,delta in product(['N','O'],[-1,1]):
 b={x+delta for x in blow}if actor=='N'else blow
 p={x+delta for x in press}if actor=='O'else press
 if b&p=={1,3}:possible.append((actor,delta))
ck(95,possible,[('O',-1)])
ck(96,[s for s in set(permutations('ABB'))if not any(a==b=='B'for a,b in zip(s,s[1:]))],[tuple('BAB')])
ck(97,[s for s in permutations('ABC')if s[0]!='A'and s.index('C')!=2],[tuple('BCA'),tuple('CAB'),tuple('CBA')])
ck(98,[1if m=='blow'else 2if material=='wood'else 3for m,material in[('blow','wood'),('hit','wood'),('shake','plastic')]],[1,2,3])
ck(99,[s for s in combinations('ABCD',3)if'A'not in s and set('CD')<=set(s)],[tuple('BCD')])
m={'A':set('T'),'B':set('P'),'C':set('G'),'D':set('PG')}
sequential=min(k for k in range(1,5)if any(set().union(*(m[i]for i in s))==set('TPG')for s in combinations('ABCD',k)))
concurrent=min(k for k in range(1,5)if any(any(all(role in m[tool]for role,tool in zip('TPG',assigned))for assigned in permutations(s,3))for s in combinations('ABCD',k)))
ck(100,(sequential,concurrent),(2,3))
print(f'{checks} pemeriksaan model terbatas lulus')
