"""Targeted finite checks of feedback cases; no claim of empirically calibrated difficulty."""
from itertools import product,permutations,combinations
checks=0
def check(n,actual,expected):
 global checks
 assert actual==expected,(n,actual,expected)
 checks+=1
# 62: the missing end labels can leave A eligible or nobody eligible.
check(62,{tuple(k for k,start,end in zip('AB',(1,0),ends)if start and end)for ends in((1,0),(0,1))},{('A',),()})
# 65: enumerate all start/silence states of the three players satisfying the reported rule.
worlds=[]
for vals in product((False,True),repeat=6):
 ns,nd,os,od,rs,rd=vals
 if all(not a or b for a,b in((ns,nd),(os,od),(rs,rd)))and not nd and os:worlds.append(vals)
check(65,(all(not w[0]and w[3]for w in worlds),any(w[5]and not w[4]for w in worlds)),(True,True))
# 69: assign each card once, then compare Nia's recording with her inferred card.
cards={'A':'TDHT','B':'THDT','C':'DTHT'}
assignments=[a for a in permutations('ABC')if a[2]=='C'and a[1]in'AC']
check(69,[(a,[i+1 for i,(v,w)in enumerate(zip(cards[a[0]],'TDHT'))if v!=w])for a in assignments],[(('B','A','C'),[2,3])])
# 74: six truth values, with both overlapping observations imposed independently.
worlds=[x for x in product((0,1),repeat=6)if sum(x[:4])==4 and sum(x[2:])==3]
check(74,{(sum(w),tuple(i+1 for i,v in enumerate(w)if not v))for w in worlds},{(5,(5,)),(5,(6,))})
# 77: independent column totals permit differing counts of joint successes.
possible=[]
for a_count,b_count in((4,2),(3,3),(2,4)):
 counts={len(set(a)&set(b))for a in combinations(range(6),a_count)for b in combinations(range(6),b_count)}
 possible.append(counts)
check(77,possible,[{0,1,2},{0,1,2,3},{0,1,2}])
# 78: recover the lost cell under the exact count of complete successes.
check(78,[b for b in(0,1)if sum(a and z for a,z in((1,1),(1,b),(0,1),(0,0)))==2],[1])
# 83: lower bound from all possible sets, not only the witness in the explanation.
joint={len(set(a)&set(b))for a in combinations(range(6),4)for b in combinations(range(6),5)}
check(83,min(joint),3)
# 85: full enumeration of six turns with fixed first/last and no adjacent repeats.
orders={''.join(x)for x in permutations('AABBCC')if x[0]==x[-1]=='A'and all(a!=b for a,b in zip(x,x[1:]))}
check(85,orders,{'ABCBCA','ACBCBA'})
# 86: same temporal translation must apply to both players.
check(86,{name: [d for d in(-1,1)if all(v+d==4 for v in end)]for name,end in{'A':(3,4),'B':(3,3)}.items()},{'A':[],'B':[1]})
# 90: infer the error from both exclusions, then attach the previous beat.
errors=[i for i in range(1,5)if i not in(1,4)and i not in(2,4)]
check(90,[(i-1,i)for i in errors],[(2,3)])
# 91: enumerate the specified two possible end-time arrangements.
check(91,[sum((n==o,o==r,n!=r))for n,o,r in((0,0,0),(0,0,1))],[2,2])
# 92: exhaustive ordered practice plans up to the first feasible length.
feasible=[]
for length in range(1,5):
 feasible=[''.join(s)for s in product('PQ',repeat=length)if s.count('P')==2 and s.count('Q')==1 and all(a!=b for a,b in zip(s,s[1:]))]
 if feasible:break
check(92,(length,feasible),(3,['PQP']))
# 96: no error assignment satisfies all four source constraints.
check(96,[x for x in product((0,1),repeat=4)if sum(x)==1 and sum(x[:2])==1 and sum(x[1:3])==1 and x[1]==0],[])
# 99: injective focus assignment with the additional restriction on Nia.
allowed=[{'awal','diam'},{'diam','akhir'},{'awal','akhir'}]
check(99,[a for a in permutations(('awal','diam','akhir'))if all(v in ok for v,ok in zip(a,allowed))and a[0]!='awal'],[('diam','akhir','awal')])
print(f'{checks}/{checks} targeted finite checks passed')
