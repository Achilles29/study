"""Model terbatas. Pembuktian bagian terhingga bukan pengganti kurasi bahasa atau usia."""
from itertools import combinations, permutations, product
checks=[]
def check(n,ok):
 assert ok,n
 checks.append(n)
cards={'A':('small','red','circle'),'B':('big','red','circle'),'C':('small','blue','circle'),'D':('small','red','square'),'E':('big','blue','square'),'F':('big','blue','circle')}
check(61,[p for p in combinations(cards,2)if cards[p[0]][2]==cards[p[1]][2]=='circle'and cards[p[0]][0]==cards[p[1]][0]and cards[p[0]][1]!=cards[p[1]][1]]==[('A','C'),('B','F')])
lengths=[v for v in permutations(range(1,6),3)if v[0]>v[1]and v[2]<v[1]];check(62,len(lengths)>0 and all(v[2]<v[0]for v in lengths))
actual=('small','red','blue');target=('small','blue','red');check(63,sum(a!=b for a,b in zip(actual,target))==2 and actual[0]==target[0])
# Ika/Luni size and colour permutations, different colour from big bag.
worlds=[]
for sizes in permutations(['small','big']):
 for colours in permutations(['red','blue']):
  big_owner=sizes.index('big')
  if colours[0]!=colours[big_owner]:worlds.append((sizes,colours))
check(64,len(worlds)==2 and {w[0]for w in worlds}=={('small','big')}and len({w[1]for w in worlds})==2)
#66 planar half-turn maps top-left coordinate to bottom-right.
check(66,tuple(-x for x in (-1,-1))==(1,1))
worlds=[w for w in product(['red','blue'],repeat=3)if w[0]!=w[1]and w[1]==w[2]and sum([w[0]=='red',w[2]=='red'])==1]
check(68,len(worlds)==2 and all(w[0]!=w[2]for w in worlds)and {w[0]for w in worlds}=={'red','blue'})
start=[('small','green','square'),('big','green','square')];goal=[('small','green','square')]*2
fixed=[start[0],('small',start[1][1],start[1][2])];check(69,fixed==goal and len(start+[goal[0]])!=2 and len(start[:1])!=2)
check(70,cards['B'][1]=='red'and cards['B'][0]!='small'and cards['C'][2]=='circle'and cards['C'][1]!='red')
copied=('small','red','circle');original=[x for x in product(['small','big'],['red','blue'],['circle','square'])if x[1]=='blue'and x[2]=='square'and sum(a!=b for a,b in zip(x,copied))==2];check(71,original==[('small','blue','square')])
items={'P':('red','square'),'Q':('blue','circle'),'R':('red','circle')};check(72,[k for k,(c,s)in items.items()if not(c=='red'and s=='circle')]==['P','Q'])
#73 counterexamples for invalid photo/origin assumptions; aligned actual origin works.
# Photo A6,B4 can be actual A3,B8 at scales2,.5: screen ordering opposite to actual.
actual=(3,8);scale=(2,.5);screen=tuple(x*s for x,s in zip(actual,scale));origins=(10,0);ends=tuple(x+o for x,o in zip(actual,origins))
check(73,screen==(6,4)and screen[0]>screen[1]and actual[0]<actual[1]and ends[0]>ends[1])
boxes={'K':('red',True),'L':('red',False),'M':('blue',True)};check(74,[k for k,v in boxes.items()if v[0]=='red'and v[1]]==['K'])
state={'P':'open','Q':'closed'};state['P']='closed';check(76,state=={'P':'closed','Q':'closed'})
assign=[v for v in permutations(['red','blue','green'])if v[0]not in['red','green']and v[2]!='green'];check(77,assign==[('blue','green','red')])
target=('small',cards['E'][1],cards['E'][2]);check(78,target==('small','blue','square')and target not in cards.values()and cards['C'][2]!=target[2])
check(79,2<5<20)
worlds=[w for w in product(['small','big'],repeat=2)if (w[0]=='big'and w[1]=='small'or w[0]=='small'and w[1]=='big')and w[1]!='small'];check(81,worlds==[('small','big')])
worlds=[w for w in product(['soft','hard'],repeat=4)if w[0]==w[1]and w[2]!=w[3]and w.count('soft')==3];check(82,len(worlds)==2 and all(w[:2]==('soft','soft')for w in worlds)and {w[2:]for w in worlds}=={('soft','hard'),('hard','soft')})
check(83,len('BIG')==3 and len('LARGE')==len('SMALL')==5)
lengths={'P':3,'Q':2,'R':1};colours={'P':'red','Q':'blue'}
def general_claim(rc):
 c=dict(colours,R=rc);return all(lengths[r]>lengths[b]for r in c for b in c if c[r]=='red'and c[b]=='blue')
check(84,not general_claim('red')and general_claim('blue'))
bags={'A':{'size':'small','colour':'blue','ribbon':'red'},'B':{'size':'big','colour':'blue','ribbon':'yellow'}}
bags['A']['ribbon'],bags['B']['ribbon']=bags['B']['ribbon'],bags['A']['ribbon'];check(85,bags['A']['size']=='small'and bags['A']['ribbon']=='yellow'and[k for k,v in bags.items()if v['ribbon']=='red']==['B'])
check(86,10>7 and 10-4<7)
def step(s):return ['open','mark']if s=='closed'else['mark']
check(87,step('open')==['mark']and step('closed')==['open','mark'])
worlds=[w for w in product(list(product(['red','blue'],['circle','square'])),repeat=2)if w[0][0]==w[1][0]and w[0][1]!=w[1][1]and w[0][0]!='red'];check(88,len(worlds)==2 and all(x[0][0]==x[1][0]=='blue'for x in worlds)and{x[0][1]for x in worlds}=={'circle','square'})
result=[('long'if 9-cut>=8 else'short')for cut in range(1,4)];check(89,result==['long','short','short'])
worlds=[('small','red','square'),('big','red','circle')];after=[('small','blue',w[2])for w in worlds];check(92,{w[:2]for w in after}=={('small','blue')}and{w[2]for w in after}=={'circle','square'})
locations={'A':-1,'B':1};mirror={k:-v for k,v in locations.items()};check(93,9>6 and mirror['B']==-1)
#95 enumerate all permissible tool sequences of length0..2.
def apply(s,t):return('small','red',s[2])if t=='P'else(s[0],'blue',s[2])
solutions=[]
for n in range(3):
 for ts in permutations('PQ',n):
  s=('big','red','circle')
  for t in ts:s=apply(s,t)
  if s==('small','blue','circle'):solutions.append(ts)
check(95,solutions==[('P','Q')])
words=['red','blue','green','yellow'];check(96,[w for w in words if 3<len(w)<6 and w[0]=='ruler'[0]]==[])
worlds=[(c,s)for c,s in product(['red','blue'],['circle','square'])if sum([c=='red',s=='circle'])==1 and s!='square'];check(98,worlds==[('blue','circle')])
words=['OLD','DESK','KEY','YELLOW','WHITE'];chains=[w for w in permutations(words)if w[0]=='OLD'and all(a[-1]==b[0]for a,b in zip(w,w[1:]))];check(99,chains==[tuple(words)])
profiles={'P':('small','red','square'),'Q':('big','red','square'),'R':('small','blue','square'),'S':('small','red','circle')}
keys=[i for i in range(3)];valid=[]
for n in range(4):
 for cs in combinations(keys,n):
  matches=[k for k,w in profiles.items()if all(w[i]==profiles['P'][i]for i in cs)]
  if matches==['P']:valid.append(cs)
check(100,valid==[(0,1,2)])
print('PASS',len(checks),'bounded aspects',checks)
