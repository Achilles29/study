"""Bounded finite cases. Does not certify prose, options or empirical difficulty."""
import json
actual={}
def put(n,*v):actual[int(n)]=v[0] if len(v)==1 else v
from itertools import permutations,product,combinations
P=lambda s:list(permutations(s))
# keys 61-70
put('61', [''.join(s) for s in P('ABCD') if s.index('A')<s.index('C') and abs(s.index('B')-s.index('D'))==1 and s.index('C')!=3 and s.index('D')!=0])
put('62',[''.join(s) for s in P('1234') if s[0] in '24' and abs(s.index('1')-s.index('3'))!=1])
put('63',[list(s) for s in P([2,4,6]) if s[0]!=2 and s[1]!=4 and s[0]>s[2]])
# slots for three visits A length2 B1 C1, places0..4 horizon5; atmostonce, B before C; A not0; full choices minimal finish
put('64',[(a,b,c) for a,b,c in product(range(4),range(5),range(5)) if b<c and a>=1 and len(set(range(a,a+2))|{b,c})==4 and max(a+2,b+1,c+1)<=4])
# all two selected 1-6 nonconsecutive,sumodd >6
put('65',[c for c in combinations(range(1,7),2) if c[1]-c[0]>1 and sum(c)%2 and sum(c)>6])
put('66',[(x,y,z) for x,y,z in product('AB','CD','EF') if not(x=='A' and y=='D') and not(y=='C' and z=='F')])
put('67',[10*a+b for a,b in permutations([0,2,4,6],2) if a!=0 and a+b==6 and a>b])
# 68 eachperson distinctcolor & shape; use peopleA,B,C; triangle ownercolorblue? B red; C nottriangle; roundnotred; squareA?
sol=[]
for colors in P('RBG'):
 for shapes in P('TSO'):
  if colors[1]=='R' and shapes[2]!='T' and all(not(s=='O') or c!='R' for c,s in zip(colors,shapes)) and shapes[0]!='S' and colors[shapes.index('T')]=='B':sol.append((''.join(colors),''.join(shapes)))
put('68',sol)
# 69 two schedule weeks ABC eachweek perm, samepos no, firstweekA beforeB, secondweekCnotfirst
put('69', [(''.join(x),''.join(y)) for x,y in product(P('ABC'),repeat=2) if x.index('A')<x.index('B') and all(a!=b for a,b in zip(x,y)) and y[0]!='C'])
# 70 min cover fourgroups from actions
sets={'P':set('AB'),'Q':set('BC'),'R':set('CD'),'S':set('AD'),'T':set('AC')}
put('70',[ss for ss in combinations(sets,2) if set.union(*(sets[x] for x in ss))==set('ABCD')])
# 71 circles rotations same fixAfirst; B nextC eitherdir; D notneighborA
put('71',[''.join(x) for x in P('BCDE') if abs((s:='A'+''.join(x)).index('B')-s.index('C')) in [1,4] and s.index('D') not in [1,4]])
# 72 capacities assign5differenttasks twopeopleA/B each2?3+2, forbidden
put('72',[''.join(x) for x in product('AB',repeat=5) if x.count('A')==3 and x[0]=='A' and x[4]=='B' and x[1]!=x[2]])
# 73 threeboxes values2,3,5 exactlyone cluefalse: A!=2 B!=3 C!=5
put('73',list(s for s in P([2,3,5]) if sum([s[0]!=2,s[1]!=3,s[2]!=5])==2))
# 74 steps1or2 sum6 noadjacent2
paths=[s for n in range(3,7) for s in product([1,2],repeat=n) if sum(s)==6 and not any(a==b==2 for a,b in zip(s,s[1:]))]
put('74',paths,len(paths))
# 75 countsA>B>C positive,total10,A<=5
put('75',[s for s in product(range(1,6),repeat=3) if sum(s)==10 and s[0]>s[1]>s[2]])
# 76 gridright3down2 block(1,1) checkpoint(2,1)? pathcount
paths=[]
for s in set(P('RRRDD')):
 pos=(0,0);good=True;seen=[]
 for t in s:
  pos=(pos[0]+(t=='R'),pos[1]+(t=='D'));seen.append(pos)
 if (1,1) not in seen and (2,1) in seen:paths.append(''.join(s))
put('76',paths)
#77 allclues4 Afirst BbeforeC Dlast AadjD ;exactonefalse
put('77',[(''.join(s),[s[0]=='A',s.index('B')<s.index('C'),s[-1]=='D',abs(s.index('A')-s.index('D'))==1]) for s in P('ABCD') if sum([s[0]=='A',s.index('B')<s.index('C'),s[-1]=='D',abs(s.index('A')-s.index('D'))==1])==3])
#78 3visits timesABC no earlierthan20 requires first A/B etc
#78 digit3sum9 unique1..5 middle odd lastgreaterfirst
put('78',[100*a+10*b+c for a,b,c in permutations(range(1,6),3) if a+b+c==9 and b%2 and c>a])
#79 threepossible lists intersection1 and pair intersections>1
X={1,2,3,4};Y={2,3,5};Z={3,4,5}
put('79',X&Y&Z,[X&Y,X&Z,Y&Z])
#80 choose two distinctrect taskcostbenefit, maximize2constraints
cards={'A':(2,3,4),'B':(3,2,5),'C':(1,4,3),'D':(4,1,6)}
put('80',[(s,sum(cards[k][2] for k in s)) for s in combinations(cards,2) if sum(cards[k][0] for k in s)<=5 and sum(cards[k][1] for k in s)<=6])
#81 5jobs A<B D<E with C beforeB? count ABCDE
put('81',[''.join(s) for s in P('ABCDE') if s.index('A')<s.index('B') and s.index('C')<s.index('B') and s.index('D')<s.index('E') and s.index('B')<s.index('E')])
#82 choosepairs5people forbiddenAB & CD; choose2pairs disjoint leavingone
pairs=list(combinations('ABCDE',2));plans=set()
for a,b in combinations(pairs,2):
 if not set(a)&set(b) and a!=('A','B') and b!=('A','B') and a!=('C','D') and b!=('C','D'):plans.add((a,b))
put('82',len(plans),sorted(plans))
#83 codebinarylength4 exactly2A noadjacent A first!=last
put('83',[''.join(s) for s in product('AB',repeat=4) if s.count('A')==2 and 'AA' not in ''.join(s) and s[0]!=s[-1]])
#84 conditional candidates giftA/B/C, exactlyone reports true(I AorB,II B,III notA)
put('84',[(loc,[loc in 'AB',loc=='B',loc!='A']) for loc in 'ABC'])
#85 hiddenobjectA-E yesquestions partitions eachpossible signatures
qs=[set('AB'),set('AC'),set('DE')]
put('85',[(x,tuple(x in q for q in qs)) for x in 'ABCDE'])
#86 3person distinctjob cookdrawread A!=cook B!=draw C!=read
valid86=[s for s in P('ABCD') if abs(s.index('A')-s.index('B'))==1 and s.index('C')<s.index('D') and s.index('B') not in [0,3]]
put('86',[[''.join(s) for s in valid86],[who for who in 'ABCD' if len({s.index(who) for s in valid86})==len(valid86)]])
#87 shortestcost graph route no repeat
edges={'S':{'A':2,'B':1},'A':{'C':2,'T':6},'B':{'A':1,'C':5},'C':{'T':2},'T':{}}
def routes(path,cost):
 v=path[-1]
 if v=='T':return [(path,cost)]
 return sum((routes(path+n,cost+w) for n,w in edges[v].items() if n not in path),[])
put('87',routes('S',0))
#88 assign4jobs lengths3,2,2,1 twoidenticalworkers optimalmakespan
put('88',[(s,max(sum(w for w,t in zip([3,2,2,1],s) if t==0),sum(w for w,t in zip([3,2,2,1],s) if t==1))) for s in product([0,1],repeat=4) if s[0]==0])
#89 reversal pairs codes 1,2,3 no repeats len3 rotation? sixorders pairreversal3
put('89',sorted({min(''.join(s),''.join(s)[::-1]) for s in P('123')}))
#90 A/B/C distances distinct1..5 A+B7 B+C6 A<C??? initialA>C fromequations1 always; C2? candidateA3B4C2;A4B3C3notdistinct;A5B2C4. Aodd yields3/5 both. B>A?only3,4,2 unique. needaskpossible sets
put('90',[s for s in permutations(range(1,6),3) if s[0]+s[1]==7 and s[1]+s[2]==6])
#91 shift threecalendar assignments eachday +one modulo4; first Aday2 BbeforeC Cnot4, chooseonefixedDday1
put('91',[''.join(s) for s in P('ABCD') if s[1]=='A' and s[3]=='D' and s.index('B')<s.index('C')])
#92 threeitems weights1..5 sum9 A<B C=3 ->A1/B5 orA2/B4; invariantA+C<B?4<5 vs5>4 no. askalloptions andA<Balways, product?
put('92',[s for s in permutations(range(1,6),3) if sum(s)==9 and s[2]==3 and s[0]<s[1]])
#93 code3binary =8, tests each asksfirst=1 second=1 third=1; toidentifyalways3; asktwo simultaneoustests custom partitions4 outcomes only4 impossible8 obvious buthardwithusablecombination5candidateandtests; reuse85?avoid93newinspectionminimumcover errors cases
#93 candidate square2x2color rows same colsdiff generates2; extraquestion locatecolorone enough, medium. instead8possible first2 digits1/2/3? triple tests descriptors andminselect3 full codes.
#94 choose3from1..7 total12,noadjacent
put('94',[s for s in combinations(range(1,8),3) if sum(s)==12 and all(b-a>1 for a,b in zip(s,s[1:]))])
#95 3people2colors, allpairdifferent impossible; eachpairfeasible. minremove1
#96 buybudget7,cost2,3,4 exactly2differentquantity?two types quantitiespositive,total3items cost7only2+2+3. total4budget10 combos budgetfixed
put('96',[(a,b,c) for a,b,c in product(range(5),repeat=3) if a+b+c==4 and 2*a+3*b+4*c==12 and sum(v>0 for v in [a,b,c])==2])
#97 cycle graph no pathsback allowed shortestS→A→D→T but greedysmallS→Bdeadend
#98 permutation1..4 exactlyone adjacentpair increasing consecutive labels target1before4 &2middle? compute
put('98',[''.join(s) for s in P('1234') if sum(int(b)==int(a)+1 for a,b in zip(s,s[1:]))==1 and s.index('1')<s.index('4') and s[1]=='3'])
#99 fourdayschoose2slotsnonadjacent morningno conflicts: use3rooms3sessionsbijective derangementtwochoicecycles number2, stronger4 derangements9 minusconstraint
put('99',[''.join(s) for s in P('ABCD') if all(a!=b for a,b in zip(s,'ABCD')) and s.index('A')<s.index('B')])
#100 4tokens exchange actions commutative? A swaps1/2 Bswaps2/3 Cswaps3/4; eachonce target? all6 orders yield5? 
out={}
for seq in P('ABC'):
 s=list('1234')
 for a in seq:
  i='ABC'.index(a);s[i],s[i+1]=s[i+1],s[i]
 out[''.join(seq)]=''.join(s)
put('100',out)

# Three further independent finite cases not in initial scratch enumeration.
put('93',[list(w) for w in combinations(range(1,5),2) if [sum(x in w for x in pair) for pair in [(1,2),(2,3),(3,4)]]==[1,1,1]])
def schedules(astarts,bstarts,bsize,cstart):
 return [(a,b,cstart) for a,b in product(astarts,bstarts) if len(set(range(a,a+2))|set(range(b,b+bsize))|{cstart})==3+bsize and max(a+1,b+bsize-1,cstart)<=5]
put('95',[schedules([1,2],[2,3],2,3),schedules([1,2],[2,3,4],2,3),schedules([1,2],[2,3],2,5),schedules([1,2],[2,3],1,3),schedules([1,2,4],[2,3],2,3)])
from collections import deque
base97={'S':['A','B'],'A':['C'],'B':['D'],'C':['T'],'D':['B'],'T':[]}
new97={'P':('D','A',2),'Q':('B','A',3),'R':('D','C',1),'U':('C','A',1)}
def shortest97(names):
 graph={k:v.copy() for k,v in base97.items()}
 for k in names:
  a,b,_=new97[k];graph[a].append(b)
 queue=deque([('S',False,False,0)]);seen=set()
 while queue:
  node,b,a,d=queue.popleft()
  if node=='T':
   if b and a:return d
   continue
  state=node,b,a
  if state in seen:continue
  seen.add(state)
  for nxt in graph[node]:queue.append((nxt,b or nxt=='B',a or (b and nxt=='A'),d+1))
 return None
possible97=[]
for n in range(5):
 for names in combinations(new97,n):
  steps=shortest97(names)
  if steps is not None:possible97.append((sum(new97[k][2] for k in names),steps,''.join(names)))
put('97',min(possible97))
expected={
61:['ACBD','ACDB'],
62:['2143','2341','4123','4321'],
63:[[4,6,2],[6,2,4]],
64:[(1,0,3),(2,0,1)],
65:[(1,6),(2,5),(3,6)],
66:[('A','C','E'),('B','C','E'),('B','D','E'),('B','D','F')],
67:[42,60],
68:[('BRG','TSO')],
69:[('ABC','BCA'),('ACB','BAC'),('CAB','ABC'),('CAB','BCA')],
70:[('P','R'),('Q','S')],
71:['BCDE','CBDE','EDBC','EDCB'],
72:['AABAB','ABAAB'],
73:[(2,5,3),(3,2,5),(5,3,2)],
74:([(1,2,1,2),(2,1,1,2),(2,1,2,1),(1,1,1,1,2),(1,1,1,2,1),(1,1,2,1,1),(1,2,1,1,1),(2,1,1,1,1),(1,1,1,1,1,1)],9),
75:[(5,3,2),(5,4,1)],
76:['RRDDR','RRDRD'],
77:[('ABCD',[True,True,True,False]),('ADBC',[True,True,False,True]),('BCAD',[False,True,True,True])],
78:[135,153,234,315],
79:({3},[{2,3},{3,4},{3,5}]),
80:[(('A','B'),9),(('B','C'),8),(('C','D'),9)],
81:['ACBDE','ACDBE','ADCBE','CABDE','CADBE','CDABE','DACBE','DCABE'],
82:(10,[(('A','C'),('B','D')),(('A','C'),('B','E')),(('A','C'),('D','E')),(('A','D'),('B','C')),(('A','D'),('B','E')),(('A','D'),('C','E')),(('A','E'),('B','C')),(('A','E'),('B','D')),(('B','C'),('D','E')),(('B','D'),('C','E'))]),
83:['ABAB','BABA'],
84:[('A',[True,False,False]),('B',[True,True,True]),('C',[False,False,True])],
85:[('A',(True,True,False)),('B',(True,False,False)),('C',(False,True,False)),('D',(False,False,True)),('E',(False,False,True))],
86:[['ABCD','CABD','CBAD','CDBA'],['A']],
87:[('SACT',6),('SAT',8),('SBACT',6),('SBAT',8),('SBCT',8)],
88:[((0,0,0,0),8),((0,0,0,1),7),((0,0,1,0),6),((0,0,1,1),5),((0,1,0,0),6),((0,1,0,1),5),((0,1,1,0),4),((0,1,1,1),5)],
89:['123','132','213'],
90:[(2,5,1),(3,4,2),(5,2,4)],
91:['BACD'],
92:[(1,5,3),(2,4,3)],
93:[[1,3],[2,4]],
94:[(1,4,7),(2,4,6)],
95:[[],[(1,4,3)],[(1,3,5)],[],[]],
96:[(2,0,2)],
97:(2,5,'P'),
98:['1342','2314'],
99:['CADB','CDAB','DABC','DCAB'],
100:{'ABC':'2341','ACB':'2413','BAC':'3142','BCA':'3142','CAB':'2413','CBA':'4123'}
}
actual[76]=sorted(actual[76])
assert set(actual)==set(range(61,101))
for n in range(61,101):assert actual[n]==expected[n],(n,actual[n],expected[n])
# Inspect all signatures: only D/E unresolved; an extra D probe separates them.
signatures={x:tuple(x in q for q in [{*'AB'},{*'AC'},{*'DE'}]) for x in 'ABCDE'}
assert len(set(signatures.values()))==4 and len({sig+(x=='D',) for x,sig in signatures.items()})==5
assert min(v for _,v in actual[88])==4
print(json.dumps({'checks':40,'results':[{'question':n,'finite_case':str(actual[n])} for n in range(61,101)]},ensure_ascii=False,indent=2))
