#!/usr/bin/env python3
"""Finite data models, read-only. They do not prove all wording or difficulty."""
from itertools import product,combinations,combinations_with_replacement
from collections import Counter
from fractions import Fraction
from functools import lru_cache
passed=[]
def ck(n,a,b):
 assert a==b,(n,a,b)
 passed.append(n);print(n,'OK',a)
# 61. Random-column outcomes versus actual class composition.
grid=['SSWW','SSWW','SSWW','SWSW'];col=[sum(row[i]=='W' for row in grid) for i in range(4)]
ck(61,(col,sum(col),sum(v==2 for v in col)),([0,1,3,4],8,0))
# 62. Infer possible first-choice counts from pairwise totals, not full rankings.
from itertools import permutations
orders62=[''.join(q) for q in permutations('ABC')];first_counts62=set()
for counts in product(range(6),repeat=6):
 if sum(counts)!=5:continue
 votes=lambda a,b:sum(n for r,n in zip(orders62,counts) if r.index(a)<r.index(b))
 if (votes('A','B'),votes('A','C'),votes('B','C'))==(4,3,2):
  first_counts62.add(sum(n for r,n in zip(orders62,counts) if r[0]=='A'))
ck(62,first_counts62,{2,3})
# 63. Departures, arrivals, then all possible transitions within six shared people.
worlds=[]
for old_leaving_A,new_arriving_A in product(range(3),repeat=2):
 oldA=5-old_leaving_A;newA=3-new_arriving_A
 if not (0<=oldA<=6 and 0<=newA<=6):continue
 for AtoB in range(7):
  BtoA=newA-oldA+AtoB
  if 0<=AtoB<=oldA and 0<=BtoA<=6-oldA:worlds.append(AtoB)
ck(63,(min(worlds),max(worlds),set(worlds)),(0,5,set(range(6))))
# 64. AND/OR marginals imply an odd exactly-one group.
cases=[(12+x,12+5-x) for x in range(6)]
ck(64,(17-12,20-17,any(a==b for a,b in cases),any(a>b for a,b in cases),any(a<b for a,b in cases)),(5,3,False,True,True))
# 65. Enumerate all four-region tables consistent with the two marginals.
tables65=[]
for both in range(15):
 onlyA=14-both;onlyB=14-both;neither=20-both-onlyA-onlyB
 if min(onlyA,onlyB,neither)>=0:tables65.append((both,onlyA,onlyB,neither))
ck(65,(min(q[0] for q in tables65),max(q[3] for q in tables65),any(q[1]==q[2]==0 for q in tables65)),(8,6,True))
ck(66,[(base,unit,base+3*unit,base+5*unit) for base in range(6) for unit in (1,2,3) if 2*base+8*unit==22],[(3,2,9,13)])
ck(67,(8-1,7+1-2,5+2),(7,6,7))
worlds68=list(product((0,1),repeat=5))
qualifies68=lambda w:2+sum(w[:3])>=4 and 3+sum(w[3:])>=4
minimum68=min(k for k in range(6) if all(qualifies68(w) for w in worlds68 if sum(w)==k))
ck(68,(minimum68,sum(sum(w)==minimum68 for w in worlds68)),(4,5))
ck(69,(10*Fraction(4,4)+30*Fraction(0,4),10*Fraction(0,4)+30*Fraction(2,4)),(10,15))
# 70 is a semantic source/question/cohort/causality case.
# 71. Adaptive individual inspections; every remaining error location is possible.
@lru_cache(None)
def inspect71(errors):
 categories={i>=6 for i in errors}
 if len(categories)<=1:return 0
 return min(1+inspect71(tuple(x for x in errors if x!=q)) for q in errors)
ck(71,inspect71(tuple(range(10))),4)
# 72. The other nine cards already obey K=>B; each of three violations must change.
allowed=[(0,0),(0,1),(1,1)];repairs=[]
for q in product(allowed,repeat=3):
 edits=sum(abs(a-1)+abs(b-0) for a,b in q);repairs.append((edits,q))
best=min(n for n,q in repairs)
ck(72,(best,sum(n==best for n,q in repairs)),(3,8))
# 73. All starting points, not just a convenient first point.
periods={}
for step in (2,3,4,5):
 sizes=[]
 for start in range(12):
  seen=set();at=start
  while at not in seen:seen.add(at);at=(at+step)%12
  sizes.append(len(seen))
 periods[step]=set(sizes)
ck(73,periods,{2:{6},3:{4},4:{3},5:{12}})
# 74. Two mutually different uncertain identities: old aliases or two genuinely new people.
counts74=set()
for u in [*range(6,10),12]:
 for v in [*range(6,10),13]:
  if u==v:continue
  counts74.add(len(set(range(12))|{u,v}))
ck(74,counts74,{12,13,14})
profiles75=[(a,b,c) for a,b,c in product(range(25),repeat=3) if a+b+c==24 and a>=b+2 and b>=c+2]
maxC=max(c for a,b,c in profiles75)
ck(75,(maxC,[q for q in profiles75 if q[2]==maxC]),(6,[(10,8,6)]))
# 76. One extra neither count determines the previously unknown intersection.
tables76=[]
for both in range(9):
 a=5-both;b=5-both;none=8-both-a-b
 if min(a,b,none)>=0:tables76.append((none,both))
ck(76,tables76,[(0,2),(1,3),(2,4),(3,5)])
remaining77=['P'+str(i) for i in range(4)]+['Q'+str(i) for i in range(6)]
pairs77=[q for q in combinations(remaining77,2) if 4+sum(x[0]=='P' for x in q)>=3 and 2+sum(x[0]=='Q' for x in q)>=3]
ck(77,(len(pairs77),sum(q[0][0]!=q[1][0] for q in pairs77)),(39,24))
# 78. Every sorted integer dataset; same total and extremes need not fix the median.
datasets78=[q for q in combinations_with_replacement(range(9),5) if q[0]==0 and q[-1]==8 and sum(q)==20]
ck(78,(min(q[2] for q in datasets78),max(q[2] for q in datasets78)),(2,6))
# 79. Exactly two of three announced pair sums correct; verified total is fixed.
tables79=[(a,b,c) for a,b,c in product(range(21),repeat=3) if a+b+c==20 and sum((a+b==13,b+c==15,a+c==11))==2]
ck(79,tables79,[(4,9,7),(5,8,7),(5,9,6)])
worlds80=[]
for errors in combinations(range(16),2):
 knownA=12-sum(i<12 for i in errors)+sum(i>=12 for i in errors)
 for missing in product((0,1),repeat=4):worlds80.append(knownA+sum(missing))
ck(80,(sum(n<=10 for n in worlds80),min(worlds80),len(worlds80)),(66,10,1920))
# 81. All positive frequency counts for the three allowed visit values.
profiles81=[(a,b,c) for a,b,c in product(range(1,9),repeat=3) if a+b+c==8 and a+3*b+5*c==26]
ck(81,profiles81,[(1,5,2),(2,3,3),(3,1,4)])
# 82. Count respondent groups separately from group/time plans.
times={x:{'morning','afternoon'} for x in 'ACE'};times.update(B={'morning'},F={'morning'},D={'afternoon'})
valid82=[]
for q in product('AB','CD','EF'):
 common=set.intersection(*(times[x] for x in q))
 if common:valid82.append((''.join(q),len(common)))
ck(82,(valid82,sum(n for q,n in valid82)),([('ACE',2),('ACF',1),('ADE',1),('BCE',1),('BCF',1)],6))
# 83. Enumerate eight Venn regions through four overlap-region degrees of freedom.
triples83=set()
for abc,ab,ac,bc in product(range(13),repeat=4):
 onlyA=10-abc-ab-ac;onlyB=11-abc-ab-bc;onlyC=12-abc-ac-bc
 regions=(abc,ab,ac,bc,onlyA,onlyB,onlyC)
 if min(regions)<0:continue
 neither=16-sum(regions)
 if neither>=0:triples83.add(abc)
ck(83,(min(triples83),max(triples83)),(1,10))
# 84. Cumulative counts fix the first eight sorted values, then enumerate the top pair.
valid84=[]
for a,b in combinations_with_replacement(range(3,21),2):
 q=(0,0,1,1,1,2,2,2,a,b)
 if sum(q)==20 and [sum(x>=cut for x in q) for cut in (1,2,3)]==[8,5,2]:valid84.append(max(q))
ck(84,set(valid84),{6,7,8})
# 85. Rounded display bins plus independently verified total.
worlds85=[q for q in product(range(20,25),range(15,20),range(15,20)) if sum(q)==59]
ck(85,(min(q[0] for q in worlds85),max(q[0] for q in worlds85),all(q[0]>max(q[1:]) for q in worlds85),all(2*q[0]<59 for q in worlds85)),(21,24,True,True))
# 86. Every one- or two-project plan, preserving individual respondents.
projects={'A':({1,2,3,4},2),'B':({1,2,5,6},2),'C':({3,4,7,8},3),'D':({5,6,7,8},4)}
plans86=[]
for n in (1,2):
 for q in combinations(projects,n):
  benefit=set().union(*(projects[x][0] for x in q))
  if len(benefit)==8:plans86.append((sum(projects[x][1] for x in q),''.join(q)))
ck(86,min(plans86),(5,'BC'))
selected87={i for i in range(1,13) if i%2==0 or i%3==0}
unique_counts87={len({b if x==a else x for x in selected87}) for a,b in combinations(selected87,2)}
ck(87,(len(selected87),unique_counts87),(8,{7}))
images=[('A',1),('A',2),('B',1),('C',1),('C',2),('C',3)]
notes=[('A',1),('B',1),('B',2),('B',3),('B',4),('C',1),('C',2)]
allowed88=[(a,b) for a,b in product(images,notes) if a[0]==b[0]]
matchings88=[]
for n in range(7):
 for matching in combinations(allowed88,n):
  if len({a for a,b in matching})==n and len({b for a,b in matching})==n:matchings88.append(matching)
maximum88=max(map(len,matchings88))
ck(88,(maximum88,sum(len(q)==maximum88 for q in matchings88)),(4,48))
ck(89,(Fraction(24,12),Fraction(24,8)),(2,3))
ck(90,[truth for truth in range(11) if sum(abs(truth-report)<=1 for report in [6,7,8])==2],[6,8])
# 91. Group rankings produce both first-choice counts and all-rank point totals.
rank_groups=[('ABC',4),('BCA',3),('CAB',2)]
first=Counter();points=Counter()
for rank,n in rank_groups:
 first[rank[0]]+=n
 for i,x in enumerate(rank):points[x]+=(2-i)*n
ck(91,(dict(first),dict(points)),({'A':4,'B':3,'C':2},{'A':10,'B':10,'C':7}))
oldP=(2,2,2);oldQ=(0,1,1,1,2);newP=[x+1 for x in oldP];newQ=[x+1 for x in oldQ]
ck(92,(sum(newP),sum(newQ),Fraction(sum(newP),3),Fraction(sum(newQ),5)),(9,10,3,2))
code={1:0,2:1,3:4}
ck(93,(sum([1,3,3]),sum([2,2,3]),sum(code[x] for x in [1,3,3]),sum(code[x] for x in [2,2,3])),(7,7,8,6))
# 94 is a semantic goal-preserving questionnaire design case.
ck(95,(Fraction(2,6)>Fraction(0,2),Fraction(2,2)>Fraction(5,6),2+2,0+5),(True,True,4,5))
ck(96,dict(sorted(Counter(len(set(q)&set('AB')) for q in combinations('ABCD',2)).items())),{0:1,1:4,2:1})
# 97. All blind-draw group count profiles; identify largest possible failure.
failures97=[sum(q) for q in product(range(5),repeat=3) if sum(x>=2 for x in q)<2]
ck(97,max(failures97)+1,7)
# 98. Every positive partition, no hidden upper bound on individual groups.
diff98=[]
for a in range(1,22):
 for b in range(1,22-a):
  c=22-a-b
  if c<=0:continue
  diff98.append((20-(a//5*5+b//5*5+c//5*5),(a,b,c)))
ck(98,max(d for d,q in diff98),10)
outcomes99=[]
for family,token in product('PQ',range(1,5)):
 outcomes99.append(('P'+str(1 if token<=2 else 2)) if family=='P' else 'Q'+str(token))
ck(99,dict(Counter(outcomes99)),{'P1':2,'P2':2,'Q1':1,'Q2':1,'Q3':1,'Q4':1})
# 100. Count ranges prove impossibility; explicit nested sets witness either identity.
ck(100,(set(range(7,12))&set(range(2,7)),min(max(abs(9-t),abs(4-t)) for t in range(13))),(set(),3))
P=set(range(9));Q=set(range(4))
ck100w=[(len(P^set(range(t))),len(Q^set(range(t)))) for t in [6,7]]
assert ck100w==[(3,2),(2,3)],ck100w
print(len(passed),'bounded aspects passed;70/94 require manual semantic review. Models do not certify difficulty, general survey validity, or complete wording.')
