"""Finite checks only; nonnumerical perspective/consent semantics require manual review."""
from itertools import combinations,permutations,product
import json
out=[]
def ck(n,title,value,expected):
 assert value==expected,(n,title,value,expected)
 out.append({'question':n,'aspect':title,'result':value})
def coverplans(data,target):
 return [(sum(data[k][1] for k in ss),''.join(ss)) for n in range(len(data)+1) for ss in combinations(data,n) if set().union(*(data[k][0] for k in ss))>=target]
D={'R':(set('AB'),1),'S':(set('BC'),1),'T':(set('CD'),1),'U':(set('DE'),1)}
ck(61,'Minimum delegates to read explicitly entrusted statements',min(c for c,ss in coverplans(D,set('ABCDE'))),3)
usable={'A':set('PQ'),'B':set('PQ'),'C':{'Q'},'D':set('QR')};ck(62,'Confirmed usability intersection after supplied low table',sorted(set.intersection(*usable.values())),['Q'])
dist={'P':[1,5,5],'Q':[3,3,4],'R':[2,2,5]}
ck(64,'Minimize longest journey before total',min(dist,key=lambda k:(max(dist[k]),sum(dist[k]))),'Q')
ck(66,'Consent and review intersection',sorted(set('ABD')&set('BCD')),['B','D'])
# All schedules, then validate the four offered choices separately.
def sched(s):
 return s.count('R')==2 and s.index('C')<s.index('R') and s.index('M')!=s.index('R')-1 and all(s[i+1]=='R' for i in range(3) if s[i]=='R' and s.count('R',0,i+1)==1)
ck(67,'Offered four schedules',list(map(sched,['MCRR','CMRR','CRMR','RRCM'])),[True,False,False,False])
D={'P':(set('TN'),4),'Q':(set('NA'),3),'R':({'T'},2),'S':({'A'},2)}
ck(69,'Minimum supplementary features with access fixed',min(coverplans(D,set('TNA'))),(5,'QR'))
rank=[list('PQR'),list('QRP'),list('RPQ')]
wins={(a,b):sum(r.index(a)<r.index(b) for r in rank) for a,b in [('P','Q'),('Q','R'),('R','P')]}
ck(70,'Cyclic pairwise preferences',list(wins.values()),[2,2,2])
old=list('ABCCDE');new=set(old)|set('EF');ck(71,'Invitation rows vs unique people',(len(old),len(new)),(6,6))
ck(68,'Two distinct unresolved predicates in worst-case total cost',1+2,3)
ck(72,'Smallest P votes among unknowns ensuring strict lead',min(p for p in range(5) if all(5+p>max(4+q,1+(4-p-q)) for q in range(5-p))),2)
ck(73,'Complete poster cost after mandatory remedy',min([(3+1,'P+fix'),(5,'Q')]),(4,'P+fix'))
D={'X':(set('JA'),1),'Y':({'A'},1),'Z':({'P'},1)}
ck(75,'Minimum questions to confirm three distinct concerns',min(coverplans(D,set('JAP'))),(2,'XZ'))
D={'P':(set('ABC'),1),'Q':(set('CD'),1),'R':(set('DE'),1)}
ck(76,'Pair of sessions covering all five individuals',[ss for c,ss in coverplans(D,set('ABCDE')) if len(ss)==2],['PR'])
ck(78,'Stage order over all permutations',[ ''.join(s) for s in permutations('IGUV') if all(s.index(a)<s.index(b) for a,b in [('I','G'),('G','U'),('U','V')])],['IGUV'])
ck(81,'Unspecified third option in a partial ranking',[ ''.join(s) for s in permutations('PQR') if s.index('P')<s.index('Q')],['PQR','PRQ','RPQ'])
cap={'P':(4,4),'Q':(3,5),'R':(5,3),'S':(2,6)}
ck(82,'Robust capacities for all two-person need assignments',[k for k,(s,t) in cap.items() if all(2+unknown<=s and 4-unknown<=t for unknown in range(3))],['P'])
ck(83,'Range of known Q support from A/B only',(min(1+a for a in [0,1]),max(1+a for a in [0,1])),(1,2))
ck(84,'Seven disjoint parts of three overlapping stakeholder sets',sum([4,3,2,2,1,1,1]),14)
orders=[''.join(s) for s in permutations('KBC') if s.index('K')<s.index('B') and s.index('K')<s.index('C') and s.index('B')+1 in [1,2] and s.index('C')+1 in [2,3]]
ck(85,'Cleaning before two available activities',orders,['KBC'])
D={'P':(set('ABC'),1),'Q':(set('CDE'),1),'R':(set('BEF'),1)}
ck(86,'Necessary channels for users A,D,F',min(coverplans(D,set('ABCDEF'))),(3,'PQR'))
allocs=[]
for dtime in ['P','S']:
 choices=[]
 for ctime in ['P','S']:
  a={'A':'P','B':'S','C':ctime,'D':dtime}
  if all(sum(x==t for x in a.values())<=3 for t in ['P','S']):choices.append(ctime)
 allocs.append(bool(choices))
ck(87,'Flexible C can fit both possible D time requirements',allocs,[True,True])
burdens={'P':(2,6),'Q':(4,4),'R':(3,5)}
ck(88,'Minimize difference before sum',min(burdens,key=lambda k:(abs(burdens[k][0]-burdens[k][1]),sum(burdens[k]))),'Q')
worlds=[(permit,act) for permit,act in product([False,True],repeat=2) if not act or permit]
ck(89,'Necessary permission does not imply acting',({p for p,a in worlds if a},{p for p,a in worlds if not a},{a for p,a in worlds if p}),({True},{False,True},{False,True}))
ck(90,'Eligible complete-rack costs under budget',[ (c,k) for c,k,wide in [(4,'P',3),(5,'Q',4),(6,'Pfix',4)] if c<=5 and wide>=4],[(5,'Q')])
ck(91,'Individual choices do not duplicate by role',{'P':len(set('AB')),'Q':len(set('CD')),'undecided':len({'E'})},{'P':2,'Q':2,'undecided':1})
log={'A':[(540,'P'),(590,'Q')],'B':[(550,'Q')],'C':[(560,'P'),(610,'Q')],'D':[(570,None),(595,'P')]}
final={k:max((t,v) for t,v in rows if t<=600)[1] for k,rows in log.items()}
ck(92,'Latest valid choice before deadline',(sum(v=='P' for v in final.values()),sum(v=='Q' for v in final.values())),(2,2))
ck(93,'Two possible neighbor overlaps after merging first two lists',[6+3-2+4-o for o in [1,2]],[10,9])
D={'P':(set('AB'),2),'Q':(set('BC'),2),'R':(set('CD'),3)}
ck(96,'Minimum equivalent information channels',min(coverplans(D,set('ABCD'))),(5,'PR'))
availability={'A':{1},'B':{1,2},'C':{2,3},'D':{3}};solutions=[]
for slots in combinations([1,2,3],2):
 for times in product(slots,repeat=4):
  if all(t in availability[k] for k,t in zip('ABCD',times)) and all(times.count(t)<=2 for t in slots):solutions.append((slots,times))
ck(97,'Two full sessions with individual availability',solutions,[((1,3),(1,1,3,3))])
ck(100,'Complete plans before budget comparison',min((price,k) for k,price in [('P',3+2),('Q',2+4),('R',4+2+4)] if price<=6),(5,'P'))
qplans=[(True,False,False),(True,True,False),(False,False,False),(False,False,True)];patterns=[tuple((not fixed if reverse else fixed) for fixed in (pos,shape)) for pos,shape,reverse in qplans];ck(98,'Direct versus reversed yes/no question semantics for exclusive objections',patterns,[(True,False),(True,True),(False,False),(True,True)])
road=False;ana='P' if road else None;bima='Q' if ana=='P' else None;ck(99,'Two-stage confirmed choice updates under road closure',(ana,bima,None),(None,None,None))
# Sets are printed deterministically for review; they are not a semantic oracle.
def normalize(x):
 if isinstance(x,set):return sorted(x)
 if isinstance(x,(tuple,list)):return [normalize(y) for y in x]
 if isinstance(x,dict):return {k:normalize(v) for k,v in x.items()}
 return x
print(json.dumps(normalize({'checks':len(out),'scope':'Bounded aspects only; all other hard items and all natural-language options require manual reading','results':out}),ensure_ascii=False))
