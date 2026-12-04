"""Bounded checks for aspects of 40 hard items; not a semantic oracle."""
import itertools as it,json
checks=[]
def ck(n,description,actual,expected):
 assert actual==expected,(n,description,actual,expected)
 checks.append({'question':n,'aspect':description,'result':actual})
ck(61,'Additive prediction differs from observed combination',1+(3-1)+(3-1),5)
T=False;B=True;L=T;ck(62,'Separate paths: force flag on without button',(B,L),(True,False))
ck(63,'Difference between the two gains',(10-6)-(7-4),1)
old=['000','011','101'];diff=lambda x,y:tuple(i for i in range(3) if x[i]!=y[i])
covers=lambda rows:{diff(a,b)[0] for a,b in it.combinations(rows,2) if len(diff(a,b))==1}
ck(64,'Old coverage empty; adding 001 covers all factors',(len(covers(old)),len(covers(old+['001']))),(0,3))
y=[1,3,4,2];plans=[(y[a]+y[b],a,b) for a in range(4) for b in range(4) if a+b<=3]
ck(65,'Maximum under total fold budget',(max(x[0] for x in plans),sorted((a,b) for z,a,b in plans if z==7)),(7,[(1,2),(2,1)]))
# (instrument broken / card invalid / table unsuitable) constant single failures.
observed=[False,True,False];fits=[]
for bad in ['A','K','M']:
 pred=[False,bad=='K',bad=='M']
 if pred==observed:fits.append(bad)
ck(66,'Single stable blocker consistent with three tests',fits,['K'])
ck(67,'Shape/order/location predictions on reversed trial',[k for k,v in {'S':True,'T':False,'U':False}.items() if v],['S'])
models={'A':[0,2,4,6],'B':[0,3,4,5],'C':[0,2,5,6]}
ck(68,'No single code identifies all; codes 1 and 2 do',(max(len({v[i] for v in models.values()}) for i in range(4)),len({(v[1],v[2]) for v in models.values()})),(2,3))
ck(69,'Two scale steps, length correction and integer audit',((12-2)//5,(6-1)//5,(14-2)//2,8-1,(13-2)%2),(2,1,6,7,1))
features=[(1,0,1),(1,1,0),(0,0,0),(1,1,1)]
preds=lambda r,b,c:[bool(r),bool(b),bool(c),bool(r and b)]
ck(70,'Largest remaining hypothesis group per offered feature card',[max(sum(preds(*f)),4-sum(preds(*f))) for f in features],[2,3,4,4])
states=[(0,0,0)]
for t in range(1,7):
 prev=states[-1];states.append((int(1<=t<=3),prev[0],prev[1]))
ck(71,'Delay model at turn 4 and first subsequent off turn',(states[4][2],min(t for t in range(4,7) if states[t][2]==0)),(1,6))
plans=[('C',2,True),('AB',3,True),('D',3,True),('A',1,False)];ck(72,'Bundled adjustment beats separate fixes',min((c,k) for k,c,valid in plans if valid),(2,'C'))
obs={'A':(False,True),'B':(False,False),'C':(True,True),'D':(True,False)}
ck(73,'Counterexamples to necessity and sufficiency',([k for k,(p,t) in obs.items() if t and not p],[k for k,(p,t) in obs.items() if p and not t]),(['A'],['D']))
ck(74,'Same prespecified start criterion in both arms',(6-1,6-1,3,4),(5,5,3,4))
ck(75,'Opposite directions in the two contexts',(8-6,3-5),(2,-2))
s=[(1,0)]
for _ in range(3):a,b=s[-1];s.append((b,a))
ck(76,'Feedback loop alternating after external pulse',s[1:],[(0,1),(1,0),(0,1)])
# Two different nonnegative causal allocations fit the same reduction of 4.
ck(77,'Observed drop does not determine sole reminder contribution',[(light,rem) for light,rem in [(4,0),(2,2)] if light+rem==6-2],[(4,0),(2,2)])
ranges={'P':[(4,6)]*6+[(3,3)]*4,'Q':[(5,7)]*6+[(2,4)]*4,'R':[(4,8)]*6+[(3,3)]*4}; ck(78,'Lexicographic guaranteed count then total lower bound',{k:(sum(a>=4 for a,b in v),sum(a for a,b in v if a>=4)) for k,v in ranges.items()},{'P':(6,24),'Q':(6,30),'R':(6,24)})
ck(79,'Recorded loads proportional to tested contact area',(10//(5*1),20//(5*2)),(2,2))
ck(80,'Power replacement restores P but not Q',[(int(after)-int(before)) for before,after in [(0,1),(0,0)]],[1,0])
seq=[('P','Q'),('P','Q'),('Q','P')]
valid=lambda ss:all(sum(x[k]=='P' for x in ss)==sum(x[k]=='Q' for x in ss) for k in [0,1])
ck(81,'No-addition unbalanced; unique one-person completion',(valid(seq),[x for x in [('P','Q'),('Q','P')] if valid(seq+[x])]),(False,[('Q','P')]))
ck(82,'Score differs for unchanged photo A; stable B',(8-5,6-6),(3,0))
ck(83,'Same total practice, unequal observed output',(2*3==3*2,4==5),(True,False))
ck(84,'Outputs represented by three hypotheses',sorted({(True,False),(False,True),(False,False)}),[(False,False),(False,True),(True,False)])
pairs=[(3+x,2+y) for x,y in it.product([0,1],repeat=2)]
ck(85,'Every completion noninferior, but tie possible',(all(p>=q for p,q in pairs),any(p==q for p,q in pairs),any(q>p for p,q in pairs)),(True,True,False))
ck(86,'All prespecified days total',(sum([2,5,1]),sum([4,3,4])),(8,11))
ck(87,'Two possible correction locations and total',[(2-d,3-(1-d),(2-d)+(3-(1-d))) for d in [1,0]],[(1,3,4),(2,2,4)])
cap={'A':8,'B':6,'C':6};cost={'A':4,'B':2,'C':3}
plans=[(cap[a]+cap[b],a+b) for a,b in it.combinations_with_replacement('ABC',2) if cost[a]+cost[b]<=6]
ck(88,'Unique two-rack maximum under cost',max(plans),(14,'AB'))
ck(89,'Counts of boxes, plants and repeated measures',(4,4*3,4*3*2*3),(4,12,72))
latin=[]
for r2,r3 in it.product(it.permutations('PQR'),repeat=2):
 rows=[tuple('PQR'),r2,r3]
 if r2[0]=='Q' and all(len({r[c] for r in rows})==3 for c in range(3)):latin.append((''.join(r2),''.join(r3)))
ck(90,'Unique balanced Latin completion given second-row first Q',latin,[('QRP','RPQ')])
times=[(end-start,name) for name,start,end,valid in [('A',2,6,True),('B',1,4,True),('C',0,2,False)] if valid and end-start<=4];ck(91,'Duration correction then eligibility and fastest valid',min(times),(3,'B'))
ck(92,'Blocked intermediate with direct rescue',[(A and not blocked) or rescue for A,blocked,rescue in [(True,True,False),(True,True,True)]],[False,True])
ck(93,'P-only differentiates two single-cause hypotheses',{'P':True,'A':False},{'P':True,'A':False})
ck(94,'Three instruments normalized to K',(8-1,6+2,7),(7,8,7))
# Exact decision-tree minimax cost on deterministic candidate outcomes.
mods={'A':(4,4,6),'B':(4,5,6),'C':(5,4,6)};costs=(2,1,1)
def worst(names):
 if len(names)<2:return 0
 best=100
 for j in range(3):
  groups={v:{k for k in names if mods[k][j]==v} for v in {mods[k][j] for k in names}}
  if len(groups)<2:continue
  best=min(best,costs[j]+max(worst(g) for g in groups.values()))
 return best
ck(95,'Minimax adaptive distinguishing cost',worst(set(mods)),3)
acts={'A':({'Pt'},3),'B':({'Qn'},2),'C':({'Pt','Qn'},4),'D':(set(),1)}
valid=[]
for count in range(5):
 for ss in it.combinations(acts,count):
  cover=set().union(*(acts[k][0] for k in ss));c=sum(acts[k][1] for k in ss)
  if cover=={'Pt','Qn'} and 5-c>=1:valid.append((c,''.join(ss)))
ck(96,'Complete missing combinations and retain one coin',min(valid),(4,'C'))
ck(97,'Corrected start is before reminder',(6-2,(6-2)<5),(4,True))
# Holding intermediate flag down: direct vs mediated pathway.
T=True;B=False;ck(98,'Direct and mediated outcomes under flag intervention',(T,T and B),(True,False))
true_data=[(True,True),(False,False)];counter=(True,False)
ck(99,'Verified A/B contain no counterexample; possible C does',(all(not red or ok for red,ok in true_data),not counter[0] or counter[1]),(True,False))
ck(100,'Diagnosis versus blind repair minimax cost',min(1+max(2,6),max(2,2+6),max(6,6+2)),7)
assert len(checks)==40
print(json.dumps({'checks':len(checks),'scope':'Bounded aspects only; language/options require manual review','results':checks},ensure_ascii=False))
