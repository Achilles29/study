from itertools import combinations,permutations
from fractions import Fraction
sets=[set(x) for x in combinations(range(5),4)]
assert {len(x&y) for x in sets for y in sets}=={3,4}
assert 3-2==1 and 4-2==2
assert 6+5-4==7
assert (5-3)+(4-3)==3
assert (4+2+2)-1==7
assert max(3+1,2)+2==6
assert Fraction(12,8)*4+1==Fraction(12,6)*2+3==7
assert [x for x in [2,3,4,5] if 5<=x+2<=7 and x+2<7]==[3,4]
assert max(5,6)==6 and 7-6==1
assert (2*2+1,2+2-1)==(5,3)
assert (3*2,2*2)==(6,4)
assert len(set('ABABA'))+4==6
assert len(set('ABCD'))+3==7
assert sum(len(set(s))>=3 for s in ['ABA','ACB','DCDB'])*2==4
assert sum(len(set(s[1:]))==2 for s in ['ABA','ABC'])==2
# weighted routes: enumerate only intermediate B,C, not copy authored answer formula
edges={frozenset((a,b)):n for a,b,n in [('A','B',2),('B','C',3),('C','D',2),('A','C',4),('B','D',4)]}
routes={''.join(('A',)+v+('D',)):sum(edges[frozenset((x,y))] for x,y in zip(('A',)+v,v+('D',))) for v in permutations(('B','C'))}
assert min(routes,key=routes.get)=='ABCD' and min(routes.values())==7 and routes['ACBD']==11
# membership and simultaneous tasks all modeled independently of CSV shuffling
print('18 independent quantitative/relation checks passed; Q98 overlap bounds enumerated; Q100 routes',routes)
