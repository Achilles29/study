"""Pemeriksaan aspek terhingga; bukan kalibrasi bahasa/usia atau jaminan seluruh semantik."""
from itertools import product,permutations
from collections import deque
checks=[]
def check(n,ok):
 assert ok,n
 checks.append(n)
A={'bag_colour':'red','bag_place':None,'pencil_colour':None,'pencil_count':3}
B={'bag_colour':None,'bag_place':'on the chair','pencil_colour':'blue','pencil_count':None}
truth={k:A[k]if A[k]is not None else B[k]for k in A}
#61 canonicalise a possessive in utterances with known speaker/listener.
def poss(word,speaker,listener,third=None):return speaker if word in ['my','mine']else listener if word in ['your','yours']else third
first=(poss('your','Lila','Rafi'),poss('my','Lila','Rafi'));second=(poss('my','Rafi','Seno'),poss('her','Rafi','Seno','Lila'));check(61,first==second==('Rafi','Lila'))
book={'owner':'A','colour':'red','place':'on table'};book.update(colour='blue',place='under table');check(64,book=={'owner':'A','colour':'blue','place':'under table'})
check(65,B['bag_colour']is None and B['pencil_colour']=='blue'and truth['bag_colour']=='red')
#66 rejected red does not re-enter when preferred blue missing, green present.
def choose(available):return 'blue'if'blue'in available else'green'if'green'in available else None
check(66,{choose({'green'}|({'red'}if r else set()))for r in [False,True]}=={'green'})
startplans=[s for s in range(14*60,15*60+1)if s>14*60+30 and s>=14*60+45 and s+10<=15*60 and s+10<=14*60+55];check(67,startplans==[14*60+45])
#69 enumerate alternating turns. One turn can answer pending other + ask once.
# state=(askedA,askedB,answeredA,answeredB,pendingFromA,pendingFromB,nextSpeaker).
initial=(False,False,False,False,False,False,0);q=deque([(initial,0)]);seen={initial};minimum=None
while q:
 s,n=q.popleft();qa,qb,aa,ab,pa,pb,who=s
 if all(s[:4]):minimum=n;break
 if n>=5:continue
 for ask,answer in [(1,0),(0,1),(1,1)]:
  if answer and not(pb if who==0 else pa):continue
  v=list(s)
  if answer:v[2+who]=True;v[5 if who==0 else 4]=False
  if ask:v[who]=True;v[4+who]=True
  v[6]=1-who;t=tuple(v)
  if t not in seen:seen.add(t);q.append((t,n+1))
check(69,minimum==3)
#70 capacity counterexample vs sequential schedule, no assumption of consent.
simultaneous={'A':0,'B':0};sequential={'A':0,'B':1};capacity=1
check(70,max(sum(t==s for t in simultaneous.values())for s in set(simultaneous.values()))>capacity and max(sum(t==s for t in sequential.values())for s in set(sequential.values()))==capacity)
worlds=[w for w in product(['red','blue'],repeat=2)if not all(c=='red'for c in w)and w[0]=='blue'];check(71,len(worlds)==2 and {w[1]for w in worlds}=={'red','blue'})
missing={'colour','place','owner'}-{'owner'};candidates=[{'colour','place'},{'owner','colour'},{'owner','place'},{'age','friends'}];check(75,[i for i,vs in enumerate(candidates)if vs==missing]==[0])
summary={'bag_colour':'blue','bag_place':'on the chair','pencil_count':3,'pencil_colour':'blue'};bad=[k for k in truth if truth[k]!=summary[k]];check(78,bad==['bag_colour']and A[bad[0]]=='red'and B[bad[0]]is None)
plans=[{'time':'before','picture':'old','name':True},{'time':'after','picture':'new','name':True},{'time':'before','picture':'old','name':False},{'time':'before','picture':'new','name':True}]
valid=[i for i,p in enumerate(plans)if p['time']=='before'and p['name']and p['picture']=='old'];check(79,valid==[0])
orders=[p for p in permutations('PQRS')if p.index('P')<p.index('Q')<p.index('R')<p.index('S')];check(80,orders==[('P','Q','R','S')])
check(81,set(['red','blue'])-{'red'}=={'blue'}and set(['red','blue','green'])-{'red'}=={'blue','green'})
worlds=[(book,pencil)for book,pencil in product(['red','blue'],repeat=2)if not(book==pencil=='red')and book=='red'];check(83,worlds==[('red','blue')])
replies={'K':'owner','L':'place','M':'count'};goals={'Dita':'colour','Rani':'place','Oki':'count'};matches={n:[r for r,v in replies.items()if v==goal]for n,goal in goals.items()};check(85,matches=={'Dita':[],'Rani':['L'],'Oki':['M']})
totals=[2+1+extra for extra in range(3)];check(90,totals==[3,4,5]and min(totals)==3 and not all(n>=4 for n in totals)and any(n>=4 for n in totals))
#93 knowledge transfer adds only transmitted field; B does not learn A's count.
a=dict(A);b=dict(B);a['pencil_colour']=b['pencil_colour'];check(93,a['pencil_colour']=='blue'and a['pencil_count']==3 and b['pencil_count']is None)
#96 this shown book is for Mila; other three destinations unconstrained.
counts={1+sum(w)for w in product([False,True],repeat=3)};check(96,counts=={1,2,3,4})
#97 yes/no existence of other pencils is not injective; asking number is.
counts=list(range(6));yn={n:n>0 for n in counts};check(97,len({n+1 for n in counts})==6 and yn[1]==yn[4]and 1+1!=4+1 and all(n+1>=1 for n in counts))
#99 reply is yes to A's ownership; possessive in B's reply still must name A.
choices=[('yes','yours'),('no','mine'),('yes','hers'),('no','yours')];owner='A';valid=[]
for i,(response,word)in enumerate(choices):
 referent=poss(word,'B','A','C')
 if response=='yes'and referent==owner:valid.append(i)
check(99,valid==[0])
places=['library','garden'];latest_time='before lunch';preferred=places[0];check(100,(latest_time,preferred)==('before lunch','library')and preferred!=places[1])
print('PASS',len(checks),'bounded aspects',checks)
