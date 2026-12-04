#!/usr/bin/env python3
"""Finite checks of authored cases. Does not calibrate difficulty or replace semantic review."""
from itertools import product,permutations,combinations
from fractions import Fraction
from collections import deque
checked=[]
def check(n,actual,expected):
 assert actual==expected,(n,actual,expected)
 checked.append(n);print(f'{n}: PASS {actual}')
# 61. Offset calibrated by a common event, same rate.
offset=8-3;music_q=13-offset
check(61,(9-music_q,10-9),(1,1))
# 62. OR versus AND in precedence, all cards once.
orders=[]
for q in permutations('ABCD'):
 pos={x:q.index(x) for x in q}
 if pos['A']<pos['B'] and pos['A']<pos['C'] and (pos['D']>pos['B'] or pos['D']>pos['C']) and pos['D']!=pos['A']+1:orders.append(''.join(q))
check(62,orders,['ABCD','ABDC','ACBD','ACDB'])
# 63. All nonnegative Venn-region counts, matching marginal constraints.
check(63,[(both,onlya+onlyl) for both,onlya,onlyl,neither in product(range(9),repeat=4) if both+onlya==6 and both+onlyl==5 and neither==1 and both+onlya+onlyl+neither==8],[(4,3)])
# 64. Complete histories with fixed frames1/4/7 and exactly four transitions.
valid64=[]
for q in product('TR',repeat=7):
 if (q[0],q[3],q[6])!=tuple('TRT'):continue
 if sum(q[i]!=q[i+1] for i in range(6))==4:valid64.append(''.join(q))
check(64,len(valid64),6)
# 65. Three truth-valued outcomes, level known true, exactly two reports true.
solutions=[]
for direction,time in product((False,True),repeat=2):
 reports=[direction, time, direction or time, not direction]
 if sum(reports)==2:solutions.append((direction,True,time))
check(65,solutions,[(True,True,False)])
# 66. Enumerate all priority orders; each uses lexicographic tie-breaking.
profiles={'P':(5,3,1),'Q':(5,3,2),'R':(4,2,2),'S':(4,3,3)}
winners66=[]
for priority in permutations(range(3)):
 winners66.append(max(profiles,key=lambda k:tuple((-profiles[k][i] if i==1 else profiles[k][i]) for i in priority)))
check(66,{x:winners66.count(x) for x in profiles},{'P':0,'Q':2,'R':2,'S':2})
# 67. State: included suggestions and which of three target pairs have been visited.
targets=(3,5,6);initial=(3,1);queue=deque([(initial,0)]);seen={initial};distance=None
while queue:
 (state,vis),steps=queue.popleft()
 if vis==7:distance=steps;break
 for bit in (1,2,4):
  nxt=state^bit;v=vis|(1<<targets.index(nxt) if nxt in targets else 0);node=(nxt,v)
  if node not in seen:seen.add(node);queue.append((node,steps+1))
check(67,distance+1,5)
check(68,(4-1,6-(4-1)),(3,3))
check(69,[s for s in range(19) if s>=4 and s+1>=6 and s+11<=16 and s+11<=18],[5])
# 70. Cover all eight unit intervals, not just earliest/latest endpoints.
clips={'A':(0,3),'B':(2,5),'C':(4,8),'D':(0,2),'E':(2,6),'F':(6,8)}
def clip_cover(names,segments):return all(any(clips[k][0]<=a and clips[k][1]>=b for k in names) for a,b in segments)
full=[(t,t+1) for t in range(8)];valid=[q for k in range(1,7) for q in combinations(clips,k) if clip_cover(q,full)]
check(70,(min(map(len,valid)),clip_cover(('A','B','C'),full),clip_cover(('D','B','F'),full)),(3,True,False))
# 72. Whole words of specified length, no adjacency, fixed fifth pose.
valid72=[''.join(q) for q in product('TR',repeat=8) if q[0]==q[-1]=='T' and q.count('R')==3 and 'RR' not in ''.join(q) and q[4]=='R']
check(72,set(valid72),{'TRTTRTRT','TTRTRTRT'})
# 73. Two actual failures, A verified successful, at most two mislabeled entries.
reported=(1,1,0,0,0);worlds73=[]
for q in product((0,1),repeat=5):
 if sum(q)==2 and q[0]==0 and sum(a!=b for a,b in zip(q,reported))<=2:worlds73.append(q)
check(73,worlds73,[(0,1,0,0,1),(0,1,0,1,0),(0,1,1,0,0)])
# 74. Exactly one wrong label, not one hidden frame.
observed='RRRRT';episodes=[]
for start in range(3):
 q=''.join('R' if start<=i<start+3 else 'T' for i in range(5))
 if sum(a!=b for a,b in zip(q,observed))==1:episodes.append(q)
check(74,(episodes,[i+1 for i in range(5) if len({q[i] for q in episodes})==len(episodes)]),(['RRRTT','TRRRT'],[1,4]))
valid75=[''.join(q) for q in product('TB',repeat=4) if q.count('T')==2 and 'T' in q[:2] and 'T' in q[2:] and not (q[1]==q[2]=='T')]
check(75,valid75,['TBTB','TBBT','BTBT'])
# 76. Enumerate legal orders and applicable setup penalty.
durations={'A':2,'B':2,'C':1,'D':1};valid76=[]
for q in permutations('ABCD'):
 if q.index('A')>=q.index('D') or q.index('C')>=q.index('B'):continue
 penalty=int(q[q.index('B')-1] in 'AC');valid76.append((6+penalty,''.join(q)))
check(76,min(x[0] for x in valid76),6)
# 77. Duration, endpoints, maximum run constraint simultaneously.
valid77={''.join(q) for q in product('TR',repeat=5) if sum(1 if x=='T' else 2 for x in q)==8 and q[0]!=q[-1] and 'RRR' not in ''.join(q)}
check(77,valid77,{'TRTRR','TRRTR','RTRRT','RRTRT'})
valid78={''.join(q) for q in permutations('AABBCC') if q[0]=='A' and q[-1]=='C' and all(q[i]!=q[i+1] for i in range(5)) and q.index('B')<q.index('C')}
check(78,valid78,{'ABACBC','ABCABC','ABCBAC'})
# 79. Evaluate each conditional claim, then cover all falsified claims.
scenes79={'A':(True,False,False),'B':(False,True,False),'C':(False,False,True),'D':(True,True,True)}
falsifies79={}
for name,(high,front,slow) in scenes79.items():
 claims=[not high or front,not front or slow,high or slow,not slow or high]
 falsifies79[name]={i for i,x in enumerate(claims) if not x}
plans79=[q for k in range(1,5) for q in combinations(scenes79,k) if set().union(*(falsifies79[x] for x in q))==set(range(4))]
check(79,(min(map(len,plans79)),[q for q in plans79 if len(q)==3]),(3,[('A','B','C')]))
# 80. Each individual's change is separate from totals and final success.
old_direction=(0,1,0,1);new_direction=(1,1,1,1);old_visible=(1,1,0,1);new_visible=(1,0,1,1)
check(80,([i for i in range(4) if new_direction[i]>old_direction[i]],[i for i in range(4) if new_visible[i]<old_visible[i]]),([0,2],[1]))
# 81. One erroneous comparison of a fixed scalar score.
edges=[('A','B'),('B','C'),('C','D'),('D','A'),('A','C'),('D','B')];compatible=[]
for q in permutations('ABCD'):
 wrong=[a+b for a,b in edges if q.index(a)>q.index(b)]
 if len(wrong)==1:compatible.append((''.join(q),wrong))
check(81,compatible,[('DABC',['CD'])])
# 82. Different constant rates require two anchors, unlike an offset alone.
scale=Fraction(10-4,4-1);atP=4+(6-1)*scale
check(82,(scale,atP,atP-13),(2,14,1))
# 83. Swap exactly two numerator cells, with independent row/column totals.
base=[[2,3,1],[4,3,2],[3,4,2]];cells=[(r,c) for r in range(3) for c in range(2)];repairs=[]
for x,y in combinations(cells,2):
 q=[row[:] for row in base];q[x[0]][x[1]],q[y[0]][y[1]]=q[y[0]][y[1]],q[x[0]][x[1]]
 if [sum(row) for row in q]==[7,8,9] and sum(row[0] for row in q)==10:repairs.append((x,y))
check(83,repairs,[((0,0),(1,1))])
# 84. Nonpreemptive schedules with observer availability windows.
durations=(3,2,2,1);best84=99
for assignments_tail in product((0,1),repeat=3):
 assign=(0,)+assignments_tail
 for starts in product(range(8),repeat=4):
  if any(not (0<=s and s+d<=4) if who==0 else not (2<=s and s+d<=8) for s,d,who in zip(starts,durations,assign)):continue
  if any(assign[i]==assign[j] and max(starts[i],starts[j])<min(starts[i]+durations[i],starts[j]+durations[j]) for i,j in combinations(range(4),2)):continue
  best84=min(best84,max(s+d for s,d in zip(starts,durations)))
check(84,best84,6)
# 85. Distinct directed reference paths; common source does not imply independence.
links85={'A':'BC','B':'DE','C':'DEF','D':'F','E':'F','F':''}
def paths85(node):
 if node=='F':return ['F']
 return [node+tail for nxt in links85[node] for tail in paths85(nxt)]
routes85=paths85('A')
check(85,(routes85,sum('E' in q for q in routes85)),(['ABDF','ABEF','ACDF','ACEF','ACF'],2))
# 86. Exactly two long answers; their adjacency, not just counts, sets the worst duration.
totals86=[2+5+sum(q)+int(any(q[i]==q[i+1]==2 for i in range(3))) for q in set(permutations((1,1,2,2)))]
check(86,(min(totals86),max(totals86),15-max(totals86)),(13,14,1))
# 87. Word segmentation without unstated motif boundaries.
words={'A':'LR','B':'LRL','C':'RL'}
def segment(text):
 if not text:return [()]
 return [(k,)+rest for k,v in words.items() if text.startswith(v) for rest in segment(text[len(v):])]
check(87,segment('LRLRLRL'),[('A','A','B'),('A','B','C'),('B','C','C')])
# 88. Intersect each observer's bounds, then apply the joint total.
P=(5,4,6,3);Q=(4,5,5,4);worlds=[]
for truth in product(range(8),repeat=4):
 if sum(truth)==17 and all(abs(a-t)<=1 and abs(b-t)<=1 for a,b,t in zip(P,Q,truth)):worlds.append(truth)
check(88,(len(worlds),all(w[2]==max(w) for w in worlds),any(w.count(max(w))>1 for w in worlds)),(4,True,True))
# 89. Full coverage from two, then erase one source.
info={'A':set('AL'),'B':set('LW'),'C':set('AW'),'D':set('A')}
valid89=[p for p in combinations(info,2) if info[p[0]]|info[p[1]]==set('ALW')]
robust89=[p for p in valid89 if all(info[k]==set('ALW') for k in p)]
check(89,(valid89,robust89),([('A','B'),('A','C'),('B','C'),('B','D')],[]))
# 90. Edge coloring: one reflection per child per round, at most two edges per round.
dialogues=[('A','B'),('C','D'),('E','A'),('E','B'),('E','C'),('E','D')]
def schedule90(colors):
 return all(sum(c==r for c in colors)<=2 for r in set(colors)) and all(colors[i]!=colors[j] or not set(dialogues[i])&set(dialogues[j]) for i,j in combinations(range(6),2))
check(90,min(n for n in range(1,7) if any(schedule90(q) for q in product(range(n),repeat=6))),4)
# 91. Four disjoint individual-transition categories.
check(91,(9-5,7-5,12-(5+9-5+7-5)),(4,2,1))
# 92. Quantifier order on a concrete incidence relation.
low=[{'N'},{'O'},{'N'}]
check(92,(all(low),bool(set.intersection(*low))),(True,False))
# 94. Longest chronology-preserving subsequences, fixed first/last, no reordering.
received94=(1,4,2,5,3,6);summaries94=[]
for n in range(2,7):
 for ids in combinations(range(6),n):
  if ids[0]!=0 or ids[-1]!=5:continue
  q=tuple(received94[i] for i in ids)
  if all(q[i]<q[i+1] for i in range(len(q)-1)):summaries94.append(q)
longest94=max(map(len,summaries94));best94=[q for q in summaries94 if len(q)==longest94]
check(94,(6-longest94,best94),(2,[(1,4,5,6),(1,2,5,6),(1,2,3,6)]))
# 95. Forward implications and their contrapositives, no converse assumption.
worlds95=[(back,low,slow) for back,low,slow in product((False,True),repeat=3) if (not back or low) and (not low or slow)]
facts95={'P':lambda w:not w[2],'Q':lambda w:w[0],'R':lambda w:w[2],'S':lambda w:not w[1]}
front95=[name for name,condition in facts95.items() if all(not w[0] for w in worlds95 if condition(w))]
check(95,front95,['P','S'])
# 96. Integer clip allocation into a fixed reflection slot.
plans96=[1+5+3+(2-inside) for inside in range(3) if 3-inside>=2]
check(96,(min(plans96),12-min(plans96)),(10,2))
# 97. Exactly one of completeness / observed correctness / full correctness true.
worlds97=[]
for values in product((False,True),repeat=4):
 claims=[False,all(values[:3]),all(values)]
 if sum(claims)==1:worlds97.append(values)
check(97,worlds97,[(True,True,True,False)])
# 98. Exactly two viewers and conditional constraints, followed by one reliable answer.
valid98=[p for p in combinations('ABCD',2) if not ('A' in p and 'B' not in p) and not {'C','D'}<=set(p)]
remaining=[p for p in valid98 if 'A' not in p]
check(98,(valid98,remaining,[('C' in p) for p in remaining]),([('A','B'),('B','C'),('B','D')],[('B','C'),('B','D')],[True,False]))
# 99. Three typed choices, two logical restrictions.
valid99=[q for q in product((1,2),repeat=3) if not (q[0]==1 and q[1]==2) and (q[1]!=1 or q[2]==2)]
check(99,valid99,[(1,1,2),(2,1,2),(2,2,1),(2,2,2)])
# 100. Fixed circular reading start and direction; both closing and internal adjacency.
valid100=[]
for tail in permutations('WHST'):
 q=('A','L')+tail;w=q.index('W')
 if q[(w-1)%6] in 'AL' or q[(w+1)%6] in 'AL':continue
 if q.index('H')<q.index('S'):valid100.append(''.join(q))
check(100,len(valid100),6)
print(f'PASS {len(checked)} independent scenario models;71/93 remain semantic source-and-causality review.')
