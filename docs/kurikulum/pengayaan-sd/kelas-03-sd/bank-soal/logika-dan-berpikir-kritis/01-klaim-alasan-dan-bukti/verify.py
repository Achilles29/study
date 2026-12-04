#!/usr/bin/env python3
"""Independent finite models of the stated cases, not a quality/perfection certificate."""
from itertools import product, combinations
from fractions import Fraction
checks=[]
def check(n,condition):
 assert condition, f'question {n}'
 checks.append(n)
# 61. Each changed identity requires its own operation; direct transfers attain the bound.
a={'A':'rak','B':'rak','C':'rak','D':'meja','E':'meja','F':'lantai'}
b={'A':'rak','B':'rak','C':'meja','D':'rak','E':'rak','F':'lantai'}
check(61,sum(a[k]!=b[k] for k in a)==3)
# 62. Independently construct lists with prescribed overlap, not a CSV key calculation.
P=set(range(8));Q=set(range(5))|{8,9}; check(62,len(P&Q)==5 and len(P|Q)==10 and len(set(range(12))-(P|Q))==2)
# 63. Exhaust assignments under coverage and complete-route logging.
w=[(done,l,t) for done,l,t in product([False,True],repeat=3) if (not done or l or t) and not l and not t]
check(63,w==[(False,False,False)])
# 64. Exact number of false claims on all 2^3 color arrangements.
w=[c for c in product('RB',repeat=3) if sum([all(x=='R' for x in c),any(x=='B' for x in c),all(x=='B' for x in c)])==2]
check(64,w==[('B',)*3])
# 65. Independent bounded counterexamples for singles and proofs for each pair.
preds=[lambda a,b:a+b==12,lambda a,b:a>=7,lambda a,b:b<=5]
valid=[]
for k in range(1,4):
 for ids in combinations(range(3),k):
  worlds=[(a,b) for a,b in product(range(25),repeat=2) if all(preds[j](a,b) for j in ids)]
  if worlds and all(a>b for a,b in worlds):valid.append(ids)
check(65,min(map(len,valid))==2 and all(pair in valid for pair in combinations(range(3),2)))
# 67. Reveal any subset; a violating card may still hide at each unchecked risky face.
required=[]
for face in ['circle','triangle',4,7]:
 if face in ['circle','triangle']:
  risk=any(face=='circle' and hidden%2 for hidden in [2,3])
 else:risk=any(hidden=='circle' and face%2 for hidden in ['circle','triangle'])
 if risk:required.append(face)
check(67,required==['circle',7])
# 68. Check implication and its converse for both actual witnesses.
def rules(red,round):return ((not red)or round,((not red)or round)and((not round)or red))
check(68,rules(False,True)==(True,False) and rules(True,False)==(False,False))
# 69. Additional inclusion P=>R, unlike the other predicates, entails membership.
base=[(r,p,q) for r,p,q in product([False,True],repeat=3) if (p or q) and not q]
extra=[lambda r,p,q:not p or r,lambda r,p,q:not r or p,lambda r,p,q:True,lambda r,p,q:not q or not r]
check(69,[all(r for r,p,q in base if fn(r,p,q)) for fn in extra]==[True,False,False,False])
# 70. Partition photos via canonical identity strings.
counts={len(set([0,0,1,1,t,u])) for t,u in product(range(4),repeat=2) if t!=1 and u not in [0,1]}
check(70,counts=={3,4})
# 71. Four complete hypotheses; separate every pair of worlds using chosen identities.
worlds=[set('ABC'),set('ADE'),set('BDF'),set('CEF')]
def signatures(ids):return {tuple(x in w for x in ids) for w in worlds}
check(71,len(signatures('AB'))==4 and all(len(signatures(x))==2 for x in ['AF','BE','CD']) and all(len(signatures(x))<4 for x in 'ABCDEF'))
# 72. All bag arrangements; rejecting two proposed numbers need not confirm the third.
possible={sum(c) for c in product([1,3],repeat=5)}
check(72,possible=={5,7,9,11,13,15} and 13 in possible and not ({14,17}&possible))
# 73. Join independent interval measurements with the exact total.
w=[(a,b) for a,b in product(range(10,13),range(8,11)) if a+b==21]
check(73,w==[(11,10),(12,9)] and all(a>b for a,b in w))
# 74. Empty/nonempty, with chain inclusion but no existence implication.
w=[(exists,animal,school) for exists,animal,school in product([False,True],repeat=3) if (not exists or animal) and (not animal or school)]
check(74,any(not x[0] for x in w) and any(x[0] for x in w) and all(not x[0] or x[2] for x in w))
# 75. Evaluate BOTH universal-minimum and existential-full claims for each A result.
answers=[]
for a in [4,5,6,3]:
 ws=[(a,b,c,d) for b,c,d in product(range(7),repeat=3) if a+b+c+d==20]
 answers.append(all(min(w)>=4 and 6 in w for w in ws))
check(75,answers==[True,False,False,False])
# 76. All blue-status assignments and four-entry inspection sequences (repetition allowed).
truths=set()
for blue in product([False,True],repeat=5):
 for entries in product(range(5),repeat=4):
  truths.add((all(blue[j] for j in entries),sum(blue)==3,len(set(entries))==4))
check(76,(True,True,True) not in truths and all(any(all(t[j] for j in pair) for t in truths) for pair in combinations(range(3),2)))
# 77. Enumerate completions independently for each partly observed object.
ready=lambda label,closed,case:label and (closed or case)
P={ready(True,c,True) for c in [False,True]};R={ready(False,c,k) for c,k in product([False,True],repeat=2)}
Q={label:{ready(label,False,True)} for label in [False,True]}
check(77,P=={True} and R=={False} and Q=={False:{False},True:{True}})
# 78. Board tuples are (red,round,big), independently read from original SVG.
boards={'P':[(1,1,0),(0,1,1)],'Q':[(1,0,0),(0,1,1)],'R':[(1,1,1),(0,0,0)],'S':[(1,1,0),(0,0,0)]}
models=[]
for name,cs in boards.items():
 prem=any(r for r,o,b in cs) and all(not r or o for r,o,b in cs) and any(o and b for r,o,b in cs)
 if prem and not any(r and b for r,o,b in cs):models.append(name)
check(78,models==['P'])
# 79. At least one reported number is correct.
w=[(a,10-a) for a in range(11) if a==7 or 10-a==4]
check(79,w==[(6,4),(7,3)] and all(a>b for a,b in w))
# 80. Count full identity configurations, not the possible values of their totals.
w=[(1,1,c,d) for c,d in product([0,1],repeat=2)]
check(80,len(w)==4 and {sum(x) for x in w}=={2,3,4})
# 81. Implication's antecedent and inclusive disjunction.
cs=[(1,1,5,1),(1,1,4,0),(0,1,3,0),(1,1,3,0)]
check(81,[j for j,(r,o,n,h) in enumerate(cs) if r and o and not (n%2==0 or h)]==[3])
# 82. Exact pair cover requires an even number of distinct vertices.
def paired_cover(xs):
 if not xs:return True
 return any(paired_cover(xs[1:j]+xs[j+1:]) for j in range(1,len(xs))) if len(xs)%2==0 else False
check(82,not paired_cover(tuple(range(5))) and paired_cover(tuple(range(6))))
# 83. F's false return status fixes universal false; existential/none remain complements.
w=[(False,*x) for x in product([False,True],repeat=3)]
check(83,{sum([all(x),any(x),not any(x)]) for x in w}=={1})
# 84. Invert the two allowed packet assignments.
w=[(12-p,10-q) for p,q in [(5,3),(3,5)]]
check(84,set(w)=={(7,7),(9,5)} and all(p>=q for p,q in w) and not all(p>q for p,q in w))
# 85. Keep person votes distinct from group votes.
check(85,min(b for b in range(2,20) if all(b-(who=='B')>7-(who=='A') for who in ['A','B']))==9)
# 86. All pairs of two-error subsets.
correct={len(set(range(10))-(set(a)|set(b))) for a,b in product(list(combinations(range(10),2)),repeat=2)}
check(86,correct=={6,7,8})
# 87. Each partial revelation is sufficient only if a named opposite-color pair is forced.
worlds=[w for w in product([0,1],repeat=6) if len(set(w))==2]
def guaranteed(k):
 for obs in product([0,1],repeat=k):
  ws=[w for w in worlds if w[:k]==obs]
  if ws and not any(all(w[a]!=w[b] for w in ws) for a,b in combinations(range(6),2)):return False
 return True
check(87,min(k for k in range(7) if guaranteed(k))==5)
# 88. Test only the selected two hypothetical records; enumerate blue counts.
preds=[lambda p,q:p>=4,lambda p,q:p<=3,lambda p,q:q>=3,lambda p,q:q<=2]
results=[]
for pair in [(1,2),(0,2),(1,3),(0,3)]:
 ws=[(p,q) for p,q in product(range(10),range(9)) if all(preds[j](p,q) for j in pair)]
 results.append(bool(ws) and all(9-p>8-q for p,q in ws))
check(88,results==[True,False,False,False])
# 89. Independent enumeration validates the argument about all 24 line arrangements.
from itertools import permutations
ws=list(permutations('ABCD'))
ok=[w for w in ws if all(('B' in w[i:i+2] or 'C' in w[i:i+2]) for i in range(3))]
check(89,len(ws)==24 and len(ok)==12 and all(abs(w.index('A')-w.index('D'))>1 for w in ok))
# 90. A valid counterexample must satisfy total and each upper/lower bound.
cs=[(2,5,5),(3,4,5),(1,5,6),(2,4,5)]
check(90,[j for j,c in enumerate(cs) if sum(c)==12 and all(1<=x<=5 for x in c) and 4 not in c]==[0])
# 91. Each possible faulty fact must leave an entirely correct support edge.
old=[set('AB'),set('BC')]
def robust(edges):return all(any(not edge&bad for edge in edges) for bad in [set(),{'A'},{'B'},{'C'}])
check(91,not robust(old) and robust(old+[set('AC')]) and not robust(old+[set('AB')]))
# 92. Truth count first, then A's truth: progressively restricted worlds.
def claims(x):return [x in 'PQ',x in 'QR',x in 'PR']
w=[x for x in 'PQRS' if sum(claims(x))==2]
check(92,w==list('PQR') and [x for x in w if claims(x)[0]]==list('PQ'))
# 93. Epistemic truth is quantified over all compatible complete worlds.
w1=[(1,1,a,b) for a,b in product([0,1],repeat=2)];w2=[(1,1,0,b) for b in [0,1]]
check(93,not all(all(w) for w in w1) and not all(not all(w) for w in w1) and all(not all(w) for w in w2) and all(any(w) for w in w2))
# 94. Exactly 3 triple-submitters + 12 single-submitters; enumerate each yes/no identity.
weights=[3]*3+[1]*12
possible_yes=set()
for no in product([False,True],repeat=15):
 if sum(w for w,n in zip(weights,no) if n)==3:possible_yes.add(15-sum(no))
check(94,possible_yes=={12,14})
# 96. One-edge edits of the citation graph, all paths must reach actual source E.
base={'A':'B','B':'C','C':'A','D':'B'}
def reaches(graph,start):
 seen=set()
 while start!='E':
  if start in seen:return False
  seen.add(start);start=graph[start]
 return True
results=[]
for node,dst in [('C','E'),('D','E'),('A','D'),('B','D')]:
 g=base|{node:dst};results.append(all(reaches(g,x) for x in 'ABCD'))
check(96,results==[True,False,False,False])
# 97. Separate amount from proportion using exact rational arithmetic.
check(97,8-2==6 and 12-4==8 and 6<8 and Fraction(6,8)>Fraction(8,12))
# 98. Competing predictions, not merely more confirming observations.
h1=lambda n:n%2==0 and n>5;h2=lambda n:n%2==0 or n>5
check(98,[x for x in [4,7,10,1] if h1(x)!=h2(x)]==[4,7])
# 99. Ground truth, reported data, numeric inference and irrelevant explanation kept apart.
check(99,(4,3)!=(6,2) and 6>2 and 4>3)
# 100. Enumerate actual identities in the complete universe, not an unbounded formula.
universe=set(range(8));out=set()
for a,b in product(list(combinations(range(8),6)),list(combinations(range(8),3))):
 a,b=set(a),set(b)
 if len(a&b)<=1:out.add((len(a&b),len(a|b)))
check(100,out=={(1,8)})
print(f'{len(checks)} independent bounded models passed: '+', '.join(map(str,checks)))
print('Manual semantic review also required: 66, 95 and source/wording aspects of every item. Models do not certify unlimited empirical difficulty.')
