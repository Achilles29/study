"""Finite composition checks, not empirical performance or difficulty validation."""
from itertools import product,permutations,combinations
from pathlib import Path
import csv,json
p=Path(__file__).parent
rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));checks=[]
def ck(n,result,expected,prefix,scope):
 assert result==expected,(n,result,expected)
 answer=rows[n-1][rows[n-1]['kunci'].lower()]
 assert answer.startswith(prefix),(n,answer,prefix)
 checks.append(n)
edges={'P':('U','V'),'Q':('V','U'),'R':('U','W'),'S':('W','U')}
def ends(seq,source,edges):
 node=source
 for k in seq:
  if edges[k][0]!=node:return None
  node=edges[k][1]
 return node
ck(61,[''.join(s) for s in permutations(edges) if ends(s,'U',edges)=='U'],['PQRS','RSPQ'],'2','All24 permutations with exact matching endpoint states.')
edges62={'A':('U','V',2),'B':('V','W',1),'C':('W','X',2),'D':('U','W',4),'E':('V','X',4),'F':('U','X',6)}
paths=[]
def walk62(node,cost,trail):
 if node=='X':paths.append((cost,trail));return
 for k,(a,b,d) in edges62.items():
  if a==node:walk62(b,cost+d,trail+k)
walk62('U',0,'')
ck(62,min(paths),(5,'ABC'),'U→V→W→X','All directed acyclic bridge paths; objective time, not number of cards.')
cards63={'P':(1,0),'Q':(-1,1),'R':(0,1),'S':(2,0),'T':(1,1)}
valid63=[''.join(s) for s in combinations(cards63,3) if sum(cards63[k][0] for k in s)%4==1 and sum(cards63[k][1] for k in s)%2==0]
ck(63,valid63,['PQT','QRS'],'P–Q–T','All10 card subsets, heading and support-foot parity, given abstract changes.')
sol64=[(a,b,b+a+b) for a,b in product(range(1,11),repeat=2) if a+b==7 and a+b+a==10]
ck(64,sol64,[(3,4,11)],'A 3','Two independently recorded hold totals, then a new order.')
head=[d for d in range(1,6) if 6-(2+d-1)>=0 and (6-5)+(6-(2+d-1))==3]
ck(65,(6,head),(6,[3]),'motif 6','Inclusive time intervals and sum of trailing holds across body parts.')
weights={'A':1,'B':2,'C':1};parts=['ABC','CBA']*3;merged=parts[0]
for nextpart in parts[1:]:
 assert merged[-1]==nextpart[0]
 merged+=nextpart[1:]
ck(66,(merged,sum(weights[k] for k in merged)),('ABCBABCBABCBA',19),'19','Six motifs, five identical boundary-pose mergers, weighted holds only.')
bridge67={'A':('U','W',5),'B':('V','W',3),'C':('U','V',1),'D':('V','U',2)}
def shortest67(source):
 found=[]
 def visit(node,used,time):
  if node=='W':found.append(time);return
  for k,(a,b,d) in bridge67.items():
   if a==node and k not in used:visit(b,used+k,time+d)
 visit(source,'',0)
 return min(found)
ck(67,(shortest67('U'),shortest67('V')),(4,3),'jika U gunakan C lalu B','Policy after observing uncertain start state; minimum worst-case4, no forced fixed bridge.')
original='ABC';prefix=lambda s:'D'+s;reverse=lambda s:s[::-1]
ck(69,(reverse(prefix(original)),prefix(reverse(original))),('CBAD','DCBA'),'X lalu Y','Prefix insertion versus reversal, exact order of operations.')
feasible70=[(a,b,a) for a in range(1,4) for b in range(1,5) if b>a and 2*a+b>=9]
min70=min(sum(s) for s in feasible70)
ck(70,(min70,[s for s in feasible70 if sum(s)==min70]),(10,[(3,4,3)]),'tambah 1','All permitted equal-end hold triples and smallest nonshortened duration.')
variants71=[s for s in product(range(2),range(3),range(3)) if sum(v!=0 for v in s)==2]
ck(71,len(variants71),8,'8','Exactly two changed attributes, with1/2/2 alternate values rather than all binary.')
from collections import deque
initial72='ABCDEF';target72='ADCEBF';queue=deque([(initial72,0)]);seen72={initial72};minimum72=None
while queue:
 state,depth=queue.popleft()
 if state==target72:minimum72=depth;break
 for i,letter in enumerate(state):
  remaining=state[:i]+state[i+1:]
  for j in range(len(state)):
   new=remaining[:j]+letter+remaining[j:]
   if new not in seen72:seen72.add(new);queue.append((new,depth+1))
ck(72,minimum72,2,'2','BFS whole-card cut/reinsert, not adjacent swaps, all relative orders of remaining cards preserved.')
seq73={'P':(1,1,-1,-1),'Q':(1,-1,1,-1),'R':(1,1,1,1)};traces={}
for k,s in seq73.items():
 head=0;trace=[]
 for turn in s:head=(head+turn)%4;trace.append(head)
 traces[k]=trace
ck(73,(all(v[-1]==0 for v in traces.values()),[k for k,v in traces.items() if 2 in v],[k for k,s in seq73.items() if all(v==1 for v in s)]),(True,['P','R'],['R']),'semua berakhir depan','Three cumulative heading traces; endpoints versus path and turn direction.')
P75=set(range(0,4));valid75=[]
for startQ in range(2,6):
 Q75=set(range(startQ,startQ+4))
 if startQ+4>8:continue
 for startR in range(0,6):
  R75=set(range(startR,startR+3))
  if P75&R75 and Q75&R75 and not P75&Q75&R75:valid75.append((startQ,startR))
weights74={'L':1,'T':2,'G':3}
words74=[''.join(seq)for seq in product('LTG',repeat=4)if seq.count('G')==1 and seq[0]=='L'and seq[-1]=='T'and sum(weights74[x]for x in seq)==7]
ck(74,set(words74),{'LLGT','LGLT'},'L–L–G–T','Four appearances, one G, duration7 and fixed first/final gestures; all81 words.')
ck(75,valid75,[(4,2),(4,3)],'undur Q 2','All integer starts: positive overlaps with each, no triple overlap, complete by8; minimum shift2.')
ck(76,min(t for t in range(1,50) if t%3==0 and t>=5 and (t-1)%4==0),9,'9','Phase offset1 between cycle lengths3/4; both have completed at least one.')
from fractions import Fraction
intervals77=[(Fraction(k,2),Fraction(k,2)+length)for length in (1,3)for k in range(-6,1)if -length<Fraction(k,2)<=0]
minimum77=min(n for n in range(1,6)if all(start>=-n and end<=n for start,end in intervals77))
ck(77,(minimum77,2*minimum77),(3,6),'masing-masing 3','Equal integer windows around an unknown interior photo; full entry/exit guaranteed for hold lengths1/3.')
words78=[''.join(s) for s in product('AB',repeat=5) if sum(4 if k=='A' else 3 for k in s)==17 and s[-1]=='A' and 'AA'not in ''.join(s)]
ck(78,words78,['ABBBA','BABBA','BBABA'],'3','Five motifs, exact hold sum, neutral end, no consecutive A.')
seq79=['ABAC','ABCA','ACBA']
ck(79,[i+1 for i in range(4) if len({s[i] for s in seq79})==3],[3],'posisi 3','One predetermined observation must distinguish all three candidate sequences.')
words81=[]
for s in set(permutations('PPQQRR')):
 if s[0]=='P' and s[-1]=='R' and all(i>0 and s[i-1]=='Q' for i,v in enumerate(s) if v=='R'):words81.append(''.join(s))
ck(81,sorted(words81),['PPQRQR','PQRPQR'],'2','Each R immediately paired with Q; fixed opening and final R.')
plans82=[lens for lens in product(range(2,5),repeat=3) if sum(lens)==8 and 4 not in (lens[0],lens[0]+lens[1])]
ck(82,plans82,[(2,3,3),(2,4,2),(3,2,3),(3,3,2)],'4','All bounded three-unit splits; no cut between protected pose4/5.')
steps83=[s for s in product((0,1),repeat=5) if 1<=sum(s)<=2 and sum(s)%2==0 and not s[1] and not s[3]]
ck(83,len(steps83),3,'3','Fixed five-pose hand channel, forbidden high poses, support-foot parity and1–2step bound.')
durations84=(1,2,3,4);times84=(1,2,3)
def observation84(d,t):return t<d
fixed84=min(k for k in range(1,4)if any(len({tuple(observation84(d,t)for t in subset)for d in durations84})==4 for subset in combinations(times84,k)))
from functools import lru_cache
@lru_cache(None)
def depth84(states):
 if len(states)==1:return 0
 alternatives=[]
 for t in times84:
  up=tuple(d for d in states if observation84(d,t));down=tuple(d for d in states if not observation84(d,t))
  if up and down:alternatives.append(1+max(depth84(up),depth84(down)))
 return min(alternatives)
ck(84,(fixed84,depth84(durations84)),(3,2),'3 foto','Predetermined monotone threshold photos versus adaptive choice after first result.')
reachable85={(0,0,0)}
while True:
 new=reachable85|{tuple(v^(i in pair)for i,v in enumerate(state)) for state in reachable85 for pair in combinations(range(3),2)}
 if new==reachable85:break
 reachable85=new
ck(85,(reachable85,(1,1,1)in reachable85),({(0,0,0),(1,1,0),(1,0,1),(0,1,1)},False),'Tidak','Complete finite closure of all allowed two-marker toggles; odd target unreachable.')
edges86={'A':('U','W',2),'B':('W','U',1),'C':('U','V',3),'D':('W','V',2),'E':('V','U',1)};paths86=[]
def walk86(node,used,cost):
 if node=='V':paths86.append((len(used),cost,used))
 for k,(a,b,d) in edges86.items():
  if a==node and k not in used and cost+d<=8:walk86(b,used+k,cost+d)
walk86('U','',0)
maxcards86=max(x[0] for x in paths86)
ck(86,(maxcards86,{cost for n,cost,s in paths86 if n==maxcards86},sorted(s for n,cost,s in paths86 if n==maxcards86)),(4,{8},['ADEC','CEAD']),'4 kartu','Enumerate all distinct-card paths, time budget8 and required final V; maximizing count.')
valid87=[]
for x,y in product(range(1,4),repeat=2):
 durations=(1,1,x,1,1,y,2,2);prefixes=[];total=0
 for value in durations:total+=value;prefixes.append(total)
 if total==12 and 4 in prefixes and 8 in prefixes:valid87.append(((x,y),(prefixes.index(4)+1,prefixes.index(8)+1)))
ck(87,valid87,[((1,3),(4,6)),((2,2),(3,6))],'(1, 3) dan (2, 2)','Unknown bounded holds, total12 and exact uncut cumulative boundaries4/8.')
units89={'P':'AB','Q':'ABA','R':'BA'}
ck(89,[''.join(s) for s in product(units89,repeat=2) if ''.join(units89[k] for k in s)=='ABABA'],['PQ','QR'],'P lalu Q','All nine two-unit parses, exact concatenation, unit boundaries distinguish.')
bridge90={('A','C'):2,('C','E'):2,('B','D'):1};plans90=[]
for middle in permutations('BCD'):
 seq=('A',)+middle+('E',);duration=10+sum(bridge90.get(pair,0)for pair in zip(seq,seq[1:]))
 if duration<=11:plans90.append((''.join(seq),duration))
ck(90,plans90,[('ABCDE',10),('ADCBE',10)],'A–B–C–D–E dan A–D–C–B–E','All six internal orders, three conditional bridge costs, shared budget11.')
clips91=[dict(enumerate('ABCDE',1)),dict(enumerate('DEF',4)),dict(enumerate('DEF',7))];timeline91={}
for clip in clips91:
 for t,pose in clip.items():
  assert t not in timeline91 or timeline91[t]==pose
  timeline91[t]=pose
full91=''.join(timeline91[t]for t in sorted(timeline91))
ck(91,(len(timeline91),full91,full91.count('D'),full91.count('E')),(9,'ABCDEFDEF',2,2),'9 kejadian','Event identity from shared timecodes; repeated same poses at new times retained.')
# Fixed stage headings N/E/S/W =0/1/2/3; right arm heading+1, left heading-1.
newN=(0+2)%4;newO=(2+2)%4
armsN=[name for name,d in [('kanan',1),('kiri',-1)] if (newN+d)%4==1]
armsO=[name for name,d in [('kanan',1),('kiri',-1)] if (newO+d)%4==1]
ck(93,(armsN,armsO),(['kiri'],['kanan']),'Nia lengan kiri','Body-local left/right after half-turn, fixed eastward final arm target.')
base94={'J':('X','W'),'K':('V','U'),'L':('X','U')}
add94={'A':('W','V'),'B':('V','W'),'C':('X','U'),'D':('W','U')};valid94=[]
for name,edge in add94.items():
 library={**base94,'N':edge}
 for length in range(1,5):
  for seq in permutations(library,length):
   node='X';states=[node];ok=True
   for card in seq:
    start,finish=library[card]
    if node!=start:ok=False;break
    node=finish;states.append(node)
   if ok and states==['X','W','V','U']:valid94.append((name,''.join(seq)))
ck(94,valid94,[('A','JNK')],'W→V','Reverse full state route; correct start/end and mandatory intermediate W/V, all candidate new edges.')
valid95=[]
for length in range(1,4):
 for seq in product('XY',repeat=length):
  endstates=[]
  for initial in (False,True):
   state=initial
   for action in seq:state=not state if action=='X'else False
   endstates.append(state)
  if all(endstates):valid95.append((''.join(seq),length))
 if valid95:break
ck(95,valid95,[('YX',2)],'Y lalu X','Fixed common strategy for both unobserved binary starting states, shortest synchronizing plan.')
s='A'
for _ in range(3):s=''.join('AB' if c=='A' else 'A' for c in s)
ck(96,(s,sum(weights[c] for c in s)),('ABAAB',7),'A–B–A–A–B','Three simultaneous whole-stage substitutions and card holds1/2.')
swap=lambda s:''.join('L' if c=='K' else 'K'for c in s)
examples=[s for n in range(1,7) for s in product('KL',repeat=n)]
ck(97,(swap('KLL')[::-1],swap('KLL'[::-1]),all(swap(s)[::-1]==swap(s[::-1]) for s in examples)),('KKL','KKL',True),'X mengganti isi','126 finite words confirm the two operations; per-event proof read manually for general claim.')
words98=[''.join(x) for x in product('AB',repeat=4)]
def dist(a,b):return sum(x!=y for x,y in zip(a,b))
def ball(s):return {t for t in words98 if dist(s,t)<=1}
partners=['ABBB','AAAB','AABB','BBBB'];valid98=[s for s in partners if not ball('AAAA')&ball(s)];mindist=min(dist('AAAA',s) for s in valid98)
ck(98,(valid98,mindist,[s for s in valid98 if dist('AAAA',s)==mindist]),(['ABBB','BBBB'],3,['ABBB']),'A–B–B–B','All possible at-most-one substitution transcripts; minimal changes among offered candidates.')
cards99={'P':(1,8,4),'Q':(1,4,8),'R':(1,6,6),'S':(2,5,5)};plans=[]
for pair in combinations(cards99,2):
 changes=sum(cards99[k][0]for k in pair)
 if changes<=2:
  times=tuple(sum(cards99[k][i]for k in pair)for i in (1,2));plans.append((max(times),''.join(pair),times))
ck(99,(plans,min(plans)),([(12,'PQ',(12,12)),(14,'PR',(14,10)),(14,'QR',(10,14))],(12,'PQ',(12,12))),'P dan Q','Pair feasibility by change budget, then minimize worst-case duration across two accompaniments.')
valid100=[s for s in product(range(1,4),repeat=4) if sum(s)==8 and s[1]==s[2] and s[-1]>s[0]]
ck(100,valid100,[(1,2,2,3)],'1–2–2–3','All81 bounded integer hold allocations, equal middles and strictly longer final.')
print(json.dumps({'models':len(checks),'passed':len(checks),'questions':checks,'scope':'Stated finite composition rules; not empirical difficulty, real-body safety or universal aesthetic judgment.'},ensure_ascii=False))
