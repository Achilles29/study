"""Finite aspects only: does not certify prose, distractors or difficulty."""
from itertools import product,combinations,permutations
import json
results=[]
def chk(n,label,actual,expected):
 assert actual==expected,(n,label,actual,expected)
 results.append(dict(question=n,aspect=label,result=actual))
def minimal_cover(masks,target):
 for k in range(len(masks)+1):
  sols=[list(c) for c in combinations(range(len(masks)),k) if all(any(masks[j][i] for j in c) for i in range(target))]
  if sols:return k,sols
# All four hidden faces. The target is existence of red/odd among the four.
w=list(product([0,1],repeat=4))
def bad(x):return bool(x[0] or x[3]) # red's hidden number odd or 5's hidden colour red
sufficient=[]
for k in range(5):
 for s in combinations(range(4),k):
  groups={}
  for x in w:groups.setdefault(tuple(x[i] for i in s),set()).add(bad(x))
  if all(len(g)==1 for g in groups.values()):sufficient.append(list(s))
 if sufficient:break
chk(61,'minimum card observations distinguishing every violating/nonviolating world',sufficient,[[0,3]])
vals=sorted({8-i for i in range(8) if i<=7 and 8+7-i<=12})
chk(62,'feasible striped nonstar counts from intersections',vals,[1,2,3,4,5])
cards=list(product([False,True],repeat=3)) # red,triangle,big
m=[(r and not t,t and not b,b and not r) for r,t,b in cards]
chk(63,'minimum counterexample cards covering three failed implications',minimal_cover(m,3)[0],3)
# Source ancestry: copying cycle has no observation; R is independent and verified.
src={'P':['Q'],'Q':['P'],'R':[],'S1':['P'],'S2':['P'],'S3':['P'],'S4':['P']}
def reach(start,seen=None):
 seen=set() if seen is None else seen
 if start in seen:return set()
 seen=seen|{start}
 if not src[start]:return {start}
 return set().union(*(reach(a,seen) for a in src[start]))
chk(64,'terminal observation sets for all claims',[[k,sorted(reach(k))] for k in src],[['P',[]],['Q',[]],['R',['R']],['S1',[]],['S2',[]],['S3',[]],['S4',[]]])
# striped,dotted,blue
cards=list(product([False,True],repeat=3));mins=[]
for k in range(1,4):
 for cs in combinations(cards,k):
  if all(not s or d for s,d,b in cs) and any(s for s,d,b in cs) and any(d and b for s,d,b in cs) and not any(s and b for s,d,b in cs):mins.append(k)
chk(65,'minimum existential countermodel cards',min(mins),2)
chk(66,'unobserved unique identifiers',sorted(set('ABCDEFG')-(set('ABCD')|set('CDEF'))),['G'])
feasible=[(big,small,5*big+2*small-6) for big in range(4) for small in range(4) if 2*big+small<=3 and 5*big+2*small>=6]
chk(67,'all feasible arrangements and maximum spare capacity',[list(x) for x in feasible],[[0,3,0],[1,1,1]])
chk(68,'truth propagation over exactly one true origin',sorted({sum([k,k,k,k,l,l,k and l]) for k,l in product([False,True],repeat=2) if k!=l}),[2,4])
# Countermodel without additional R=>P, impossible countermodel with that addition.
worlds=list(product([False,True],repeat=6)) # two books P,R,blue each
base=[]
for w in worlds:
 cs=[w[:3],w[3:]]
 if all(not p or r for p,r,b in cs) and any(r and b for p,r,b in cs):base.append(cs)
chk(69,'countermodels before and after every R is P',[any(not any(p and b for p,r,b in cs) for cs in base),any(not any(p and b for p,r,b in cs) for cs in base if all(not r or p for p,r,b in cs))],[True,False])
chk(70,'B presence determines access when A false',[bool(False or b) for b in [True,False]],[True,False])
m=[(r and not b,t and not b,r and not t) for r,t,b in [(1,1,0),(1,0,1),(0,1,1),(0,0,0)]]
chk(71,'minimum available-card cover',minimal_cover(m,3), (2,[[0,1]]))
chk(72,'distinct group-test signatures and one-test lower bound',[len({(x in 'PQ',x in 'QR') for x in 'PQRS'}),2<4],[4,True])
# P/Q cover universe, each local implication -> marked.
cs=list(product([False,True],repeat=3))
chk(73,'no unmarked object in union with both local implications',any((p or q) and (not p or m) and (not q or m) and not m for p,q,m in cs),False)
days=[(1,1),(0,1),(0,0),(1,1)]
chk(74,'rain=>wet, wet=>rain, wet without rain',[all(not r or w for r,w in days),all(not w or r for r,w in days),any(w and not r for r,w in days)],[True,False,True])
chk(75,'red counts with exactly two true reports',[r for r in range(5) if sum([r>=3,4-r>=2,0<r<4])==2],[1,2,3])
chk(76,'minimum C with exhaustive A/B capacity',min(5-a-b for a,b in product(range(3),repeat=2)),1)
cs=[(1,6),(0,4),(0,5),(1,3)]
chk(77,'violators of main and alleged reverse',[[i for i,(c,v) in enumerate(cs) if c and v%2],[i for i,(c,v) in enumerate(cs) if not c and v%2==0]],[[3],[1]])
chk(78,'inverse masses and appropriate additional measurement',[[list(x) for x in product(range(9),repeat=2) if sum(x)==8 and x[1]-x[0]==2],3<4,3<2],[[[3,5]],True,False])
chk(79,'hidden two values compatible with verified total',[list(x) for x in product([1,2],repeat=2) if 6+sum(x)==8],[[1,1]])
wrong=[]
for a,b,c in permutations(range(3)):
 t=[a>b,b>c,a>c]
 if sum(t)==2:wrong.append(t.index(False)+1)
chk(80,'all possible unique false report identifiers',sorted(set(wrong)),[1,2])
racks={'A':(12,6),'B':(8,3),'C':(10,4)}
chk(81,'all racks meeting both purpose constraints',[k for k,(cap,cost) in racks.items() if cap>=10 and cost<=4],['C'])
sets=[set(c) for c in combinations(range(6),3)]
chk(82,'uncovered objects when two size3 sets disjoint',sorted({len(set(range(6))-(a|b)) for a in sets for b in sets if not a&b}),[0])
chk(83,'all membership-region counts compatible with complete survey',[list(x) for x in product(range(9),repeat=4) if sum(x)==8 and x[0]+x[2]==5 and x[1]+x[2]==4 and x[3]==1],[[3,2,2,1]])
chk(84,'all initial states meeting both dated records',[list(x) for x in product(range(15),repeat=3) if sum(x)==14 and x[0]+x[1]==10 and x[0]>=2 and x[1]+2+x[2]==10],[[6,4,4]])
chk(85,'minimum still inside at every legal occupancy',min(6-out for out in range(3)),4)
# 86 loaded question: linguistic manual review, no model claim.
chk(87,'all comparison directions permitted by unknown third piece',sorted({(4+5+x>12)-(4+5+x<12) for x in range(1,6)}),[-1,0,1])
cs=[('K',True,False),('L',False,True),('M',True,True)]
chk(88,'counterexamples to loud=>true and quiet=>false',[[k for k,l,t in cs if l and not t],[k for k,l,t in cs if not l and t]],[['K'],['L']])
owner={'K':'Nia','L':'Oki','M':'Rafi'}
for token,sender,receiver in [('K','Nia','Oki'),('L','Oki','Rafi'),('M','Rafi','Nia')]:
 assert owner[token]==sender
 owner[token]=receiver
chk(89,'owners after the entire specified sequence',owner,{'K':'Oki','L':'Rafi','M':'Nia'})
chk(90,'possible other truth values after direct A verification',sorted([list(x) for x in product([False,True],repeat=2)]),[[False,False],[False,True],[True,False],[True,True]])
chk(91,'possible truth counts around strict comparison cycle',sorted({sum([a>b,b>c,c>d,d>a]) for a,b,c,d in permutations(range(4))}),[1,2,3])
# hidden fields are A recorded,B recorded,C borrowed,D recorded.
w=list(product([False,True],repeat=4));ok=lambda x:not x[0] or x[2]
suff=[]
for k in range(5):
 for s in combinations(range(4),k):
  groups={}
  for x in w:groups.setdefault(tuple(x[i] for i in s),set()).add(ok(x))
  if all(len(v)==1 for v in groups.values()):suff.append(list(s))
 if suff:break
chk(92,'minimum fields identifying any borrowing-record violation',suff,[[0,2]])
minimum=None
for n in range(2,5):
 groups=[set(x) for x in combinations(range(n),2)]
 if any(a&b and b&c and a&c and not a&b&c for a,b,c in product(groups,repeat=3)):
  minimum=n;break
chk(93,'minimum children for pairwise but not global common member',minimum,3)
chk(94,'possible short/long lengths',[list(x) for x in product(range(4,13),repeat=2) if sum(x)==12 and x[0]<6],[[4,8],[5,7]])
# 95 relevance of reasons: manual semantic check, no tautological model.
chk(96,'multiplicative relation versus nontransitive acquaintance',[(2*(2*c))==4*c for c in range(1,8)]+[('Nia','Rafi') in {('Nia','Oki'),('Oki','Rafi')}],[True]*7+[False])
chk(97,'truth counts at every possible single gift location',[sum(loc in pair for pair in ['PQ','QR','RS','SP']) for loc in 'PQRS'],[2,2,2,2])
chk(98,'all permitted partial orders',[''.join(x) for x in permutations('ABCD') if x.index('A')<x.index('B')<x.index('D') and x.index('C')<x.index('D')],['ABCD','ACBD','CABD'])
chk(99,'all possible length differences',sorted({q-p for p,q in product([9,10,11],[11,12,13])}),[0,1,2,3,4])
# 100 epistemic distinctions: manual semantic check, not encoded answers.
print(json.dumps(dict(checks=len(results),results=results,manual_only_hard=[86,95,100]),ensure_ascii=False,indent=2))
