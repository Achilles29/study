#!/usr/bin/env python3
"""Finite models of fictional cases; semantic scope and difficulty require actual reading."""
from itertools import product,combinations,permutations
from collections import Counter,deque
checks=[]
def ck(n,actual,expected):
 assert actual==expected,(n,actual,expected)
 checks.append(n);print(n,'OK',actual)
# 61. Compare all table dimensions; this does not itself establish any causal explanation.
table61={'P':(2010,'daun','orangtua','umum'),'Q':(2020,'daun','tetangga','umum'),'R':(2020,'kertas','tetangga','latihan')}
ck(61,({i for i,(a,b) in enumerate(zip(table61['P'],table61['Q'])) if a!=b},{i for i,(a,b) in enumerate(zip(table61['Q'],table61['R'])) if a!=b}),({0,2},{1,3}))
assign62=list(product('KW','WP','KP','K'))
min62=min(len(set(q)) for q in assign62);final62=[q for q in assign62 if len(set(q))==min62]
ck(62,(min62,len(final62)),(2,4))
worlds63=[]
for ps in product(list(product((0,1),repeat=2)),repeat=4):
 p,q,r,s=ps
 if p!=(0,0):continue
 if p[0]==q[0] and p[1]!=q[1] and q[0]!=r[0] and q[1]==r[1] and r[0]==s[0] and r[1]!=s[1]:worlds63.append(ps)
ck(63,worlds63,[((0,0),(0,1),(1,1),(1,0))])
parents64={mask:[mask^(1<<b) for b in range(3) if mask&(1<<b)] for mask in range(1,8)}
histories64=list(product(*(parents64[mask] for mask in range(1,8))))
ck(64,(len(histories64),len(set(histories64))),(24,24))
assert all(all(parent.bit_count()+1==child.bit_count() for child,parent in zip(range(1,8),world)) for world in histories64)
shapes65=['circle','circle','triangle','triangle','square'];sizes65=set()
for reds in combinations(range(5),3):
 if not {0,1}<=set(reds):continue
 represented={shapes65[i] for i in reds}
 sizes65.add(3+len(set(shapes65)-represented))
ck(65,sizes65,{4})
allowed66={0,2,3,5};target66={0,2,3};rectangles66=[]
for r1,r2 in combinations(range(3),2):
 for c1,c2 in combinations(range(4),2):
  cells={r*3+c for r in range(r1,r2) for c in range(c1,c2)}
  if cells<=allowed66:rectangles66.append(cells)
ck(66,min(n for n in range(1,5) if any(target66<=set.union(*q) for q in combinations(rectangles66,n))),2)
def one_swaps67(word):return {word[:i]+word[i+1]+word[i]+word[i+2:] for i in range(2)}
ck(67,{w for w in ['ACM','AMC','CAM','MAC'] if 'ACM' in one_swaps67(w)},{'AMC','CAM'})
coverage68={'P':(2,{'Ib','Ig'}),'Q':(3,{'Il','IIb'}),'R':(2,{'IIg','IIl'}),'S':(4,{'Ib','Ig','Il'})};needed68={'Ib','Ig','Il','IIb','IIg','IIl'}
plans68=[]
for n in range(1,5):
 for q in combinations(coverage68,n):
  if set.union(*(coverage68[x][1] for x in q))==needed68:plans68.append((sum(coverage68[x][0] for x in q),''.join(q)))
ck(68,min(plans68),(7,'PQR'))
opts69=[[('S','pagi'),('M','siang')],[('S','siang'),('M','sore')],[('S','sore'),('M','pagi')]]
ck(69,[q for q in product(*opts69) if len({x[0] for x in q})==2 and len({x[1] for x in q})==3],[])
records70=[('l','s','red','round'),('n','t','blue','square'),('k','p','yellow','triangle'),('l','t','red','triangle'),('k','s','yellow','round')];worlds70=[]
for colors,shapes in product(permutations(['red','blue','yellow']),permutations(['round','square','triangle'])):
 co=dict(zip('lnk',colors));sh=dict(zip('stp',shapes));bad=tuple(i+1 for i,(a,b,c,s) in enumerate(records70) if (co[a],sh[b])!=(c,s))
 if len(bad)==1:worlds70.append((bad,co['n'],sh['p']))
ck(70,worlds70,[((4,),'blue','triangle')])
objects71=[('red','round','P')]*3+[('red','triangle','Q')]+[('blue','round','Q')]*2+[('blue','triangle','P')]*2
one_errors71=[]
for dim in (0,1):
 values=sorted({q[dim] for q in objects71})
 for choices in product('PQ',repeat=2):
  mapping=dict(zip(values,choices));one_errors71.append(sum(mapping[q[dim]]!=q[2] for q in objects71))
values71=sorted({q[:2] for q in objects71});two_errors71=[]
for choices in product('PQ',repeat=4):
 mapping=dict(zip(values71,choices));two_errors71.append(sum(mapping[q[:2]]!=q[2] for q in objects71))
ck(71,(min(one_errors71),min(two_errors71)),(3,0))
def next72(state):
 know=(1,2,*state)
 actions=[(a,b,bit) for a in range(6) for b in range(2,6) if a!=b for bit in (1,2) if know[a]&bit and not know[b]&bit]
 outcomes=set()
 def build(start,used,following):
  if following!=state:outcomes.add(following)
  for at in range(start,len(actions)):
   teacher,learner,bit=actions[at]
   if teacher in used or learner in used:continue
   new=list(following);new[learner-2]|=bit
   build(at+1,used|{teacher,learner},tuple(new))
 build(0,set(),state)
 return outcomes
initial=(0,0,0,0);goal=(3,3,3,3);queue=deque([initial]);distance={initial:0}
while queue:
 state=queue.popleft()
 if state==goal:break
 for following in next72(state):
  if following not in distance:distance[following]=distance[state]+1;queue.append(following)
ck(72,distance[goal],3)
witness=[[(0,2,1),(1,3,2)],[(0,4,1),(1,2,2),(3,5,2)],[(0,3,1),(1,4,2),(2,5,1)]]
state=initial
for acts in witness:
 know=(1,2,*state);used=[];new=list(state)
 for teacher,learner,bit in acts:
  assert know[teacher]&bit and not know[learner]&bit
  used.extend([teacher,learner]);new[learner-2]|=bit
 assert len(used)==len(set(used));state=tuple(new)
assert state==goal
scores73={'P':(3,2,2),'Q':(2,3,2),'R':(3,2,1),'S':(2,2,3)}
kept73={a for a,v in scores73.items() if not any(all(x>=y for x,y in zip(w,v)) and w!=v for b,w in scores73.items() if a!=b)}
ck(73,kept73,set('PQS'))
checked74=set('ABCD');readies74=[]
for missing,expired in permutations('ABCDEF',2):readies74.append(len(checked74-{missing,expired}))
ck(74,(min(readies74),max(readies74),Counter(readies74)),(2,4,Counter({2:12,3:16,4:2})))
events75=[(s,t) for s in 'KLM' for t in 'DC'];orders75=[]
for seq in permutations(events75):
 if {i+1 for i,e in enumerate(seq) if e[1]=='D'}!={1,2,4}:continue
 if all(seq.index((s,'D'))<seq.index((s,'C')) for s in 'KLM'):orders75.append(seq)
ck(75,len(orders75),24)
# 76. Four nonnegative Venn regions for one group; content equivalence remains semantic.
intersections76=[]
for both in range(11):
 regions=(both,6-both,5-both,10-(6+5-both))
 if min(regions)>=0:intersections76.append(both)
ck(76,(min(intersections76),max(intersections76)),(1,5))
orders77=sorted({''.join(q) for q in permutations('AABBCC') if q[0]=='A' and q[-1]=='C' and all(q[i]!=q[i+1] for i in range(5))})
ck(77,orders77,['ABACBC','ABCABC','ABCBAC','ACBABC'])
worlds78=[]
for objects,materials in product(permutations('KFA'),permutations('DPB')):
 facts=(objects[0]!='F',materials[objects.index('K')]=='B',materials[1]=='P',objects[2]!='K',materials[objects.index('F')]=='D')
 worlds78.append((objects,materials,facts))
full78=[(a,b) for a,b,f in worlds78 if all(f)]
counts78=[sum(all(f[j] for j in range(5) if j!=removed) for a,b,f in worlds78) for removed in range(5)]
without14=sum(all(f[j] for j in [1,2,4]) for a,b,f in worlds78)
ck(78,(len(full78),counts78,without14),(1,[1,2,3,1,2],2))
worlds79=[q for q in product('BLC',repeat=6) if all(q.count(t)==2 for t in 'BLC') and q[0] in 'BL' and q[2]=='L' and q[4] in 'LC' and all(q[a]!=q[b] for a,b in [(0,1),(2,3),(4,5)])]
ck(79,len(worlds79),6)
assert [sum(q[0]=='L' for q in worlds79),sum(q[0]=='B' and q[4]=='L' for q in worlds79),sum(q[0]=='B' and q[4]=='C' for q in worlds79)]==[2,2,2]
worlds80=[(p,q) for p,q in product((False,True),repeat=2) if sum((p and q,not p,q))==2]
ck(80,worlds80,[(False,True),(True,True)])
# 81–90 models are added after independently reading accepted proposals.
skills91={'A':set('KL'),'B':set('LM'),'C':set('MN'),'D':set('NK')};good91=[]
for n in range(1,5):
 for q in combinations(skills91,n):
  covered=set.union(*(skills91[x] for x in q));shared=any(sum(s in skills91[x] for x in q)>=2 for s in 'KLMN')
  if covered==set('KLMN') and shared:good91.append(q)
ck(91,min(map(len,good91)),3)
worlds92=[v for v in product((0,1),repeat=3) if v[0]==v[1] and v[1]!=v[2] and sum((v[0]==v[2],all(x==0 for x in v)))==1]
ck(92,worlds92,[])
# 93 and 94 require provenance/meaning reading; date witnesses aren't empirical origin proof.
# 95. Every unordered three-section subset with contextual implication and exclusion.
subsets95=[''.join(q) for q in combinations('ABCDE',3) if ('A' not in q or 'E' in q) and not set('BD')<=set(q)]
ck(95,subsets95,['ABE','ACE','ADE','BCE','CDE'])
# 96 is a causal-confounding and further-evidence semantic case.
activities97={'A':(2,{1,2,3},{1,2,3}),'B':(1,{3,4,5},{4}),'C':(2,{4,5},{4,5}),'D':(2,{1,5},{2,3,5})};plans97=[]
for n in (1,2):
 for q in combinations(activities97,n):
  if sum(activities97[x][0] for x in q)>4:continue
  if all(set.union(*(activities97[x][state] for x in q))==set(range(1,6)) for state in (1,2)):plans97.append(''.join(q))
ck(97,plans97,['AC'])
worlds98=[]
for colors in product((0,1),repeat=6):
 if colors[-1]!=0:continue
 truths=[colors[0]==colors[1],colors[1]!=colors[2],colors[2]==colors[3],colors[3]!=colors[4],colors[4]==colors[5]]
 if truths.count(False)==2:worlds98.append(colors)
ck(98,(len(worlds98),sum(q[1]==q[4] for q in worlds98)),(10,4))
knows99={'A':set('bl'),'B':set('lm'),'C':set('ms'),'D':set('sb'),'E':{'m'}};assignments99=[]
for people in permutations('ABCDE',4):
 if people[2]!='E':continue
 if all(topic in knows99[person] for topic,person in zip('blms',people)):assignments99.append(people)
ck(99,len(assignments99),4)
knows100={person:set('KLMN')-{missing} for person,missing in zip('ABCD','KLMN')}
def robust100(selected,needed):
 return all(all(sum(topic in knows100[p] for p in selected if p!=absent)>=needed for topic in 'KLMN') for absent in selected)
mins100=[]
for required in (1,2):mins100.append(min(n for n in range(1,5) if any(robust100(q,required) for q in combinations(knows100,n))))
ck(100,mins100,[3,4])
# Independent proposal models were read before integration; no CSV answer extraction.
p81=(('A','B'),('C','D'))
def rotate81(m):return tuple(tuple(m[1-c][r] for c in range(2)) for r in range(2))
orbit81=[]
for _ in range(4):orbit81.append(p81);p81=rotate81(p81)
variants81={'Q':(('C','A'),('D','B')),'R':(('B','A'),('D','C')),'S':(('D','C'),('B','A'))}
ck(81,{k for k,v in variants81.items() if v in orbit81},{'Q','S'})
def meaning(source,lifted):
 if source=='P':return 'start'if lifted else'test'
 return 'end_turn'if lifted else'not_specified'
worlds83=[]
for sources in permutations('PQ'):
 for card_x,card_y in product((False,True),repeat=2):
  if card_y and meaning(sources[1],card_y)=='end_turn':worlds83.append((sources[0],card_x,meaning(sources[0],card_x)))
assert worlds83==[('P',False,'test'),('P',True,'start')]
assert all(w[0]=='P'for w in worlds83)
assert {w[2]for w in worlds83}=={'start','test'}
ck(83,worlds83,[('P',False,'test'),('P',True,'start')])
parts85={'A':'MS','B':'LS','C':'ML','D':'S','E':'L'}
ck(85,[''.join(q) for q in combinations(parts85,2) if Counter(''.join(parts85[k] for k in q))==Counter('MLS')],['AE','CD'])
weights86=[(source,meaning_points)for source,meaning_points in product(range(1,5),repeat=2)if 2*source>meaning_points and source<meaning_points]
assert weights86==[(2,3),(3,4)]
results86=[(3*s,2*m)for s,m in weights86]
assert results86==[(6,6),(9,8)]
assert all(e>=f for e,f in results86)and any(e==f for e,f in results86)and any(e>f for e,f in results86)
ck(86,(weights86,results86),([(2,3),(3,4)],[(6,6),(9,8)]))
sources90={'A':('P',set('BL')),'B':('P',set('LM')),'C':('Q',set('BM')),'D':('Q',set('L')),'E':('R',set('BL'))};valid90=[]
for n in range(6):
 for group in combinations(sources90,n):
  coverage={topic:{sources90[x][0] for x in group if topic in sources90[x][1]} for topic in 'BLM'}
  if all(len(v)>=2 for v in coverage.values()):valid90.append(group)
minimum90=min(map(len,valid90))
ck(90,(minimum90,[''.join(q) for q in valid90 if len(q)==minimum90]),(3,['BCE']))
print('FINAL',len(checks),'bounded aspects passed. Manual hard cases82/84/87/88/89/93/94/96 and all semantic aspects need actual reading.')
