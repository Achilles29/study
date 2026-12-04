"""Selected finite aspects of explicitly fictional claims/evidence; not semantic or empirical difficulty certification."""
from itertools import combinations,permutations,product
from fractions import Fraction
checks=[]
def ck(n,ok):
 assert ok,n
 checks.append(n)
roots={'Rani':'Rani','Tono':'Rani','Sela':'Rani','Bima':'Bima'}
ck(61,len(set(roots.values()))==2)
worlds=[p for p in permutations('ICL')if p[1]=='I'and p[0]!='L']
ck(62,worlds==[('C','I','L')])
P=set([1,2,3,4]);Q=set([3,4,5]);ck(63,(len(P|Q),len(P&Q))==(5,2))
ck(64,Fraction(4,2)==2 and Fraction(3,1)==3 and Fraction(3,1)>Fraction(4,2))
counts={'P':3,'Q':4,'R':2};ck(65,[k for k,v in counts.items()if v<3]==['R'])
colors=['red','blue','red','blue'];truth=[len(colors)==4,all(c=='red'for c in colors),colors.count('blue')==2]
ck(68,truth==[True,False,True]and sum(truth)==2)
ck(70,5-2==3)
# Non-yellow packages are not restricted by the stated implication.
worlds=[r for r in range(9)if all(n==6 for yellow,n in[(True,6),(False,r)]if yellow)]
ck(71,6 in worlds and any(r!=6 for r in worlds))
member=False;sticker=True;ck(74,(not member or sticker)and not(not sticker or member))
worlds=[p for p in permutations([1,2,3])if sum(a==b for a,b in zip(p,[1,2,3]))==1 and p[0]!=1]
ck(76,worlds==[(2,1,3),(3,2,1)])
ads=set(range(1,6));information=set(range(4,9));ck(78,(len(ads|information),len(ads&information))==(8,2))
ck(79,set('ABCD')-set('AB')==set('CD'))
paths=[]
for order in permutations('SC'):
 state=set();path=[]
 for x in order:
  state.add(x);path.append('R'if state==set('SC')else'P'if state=={'S'}else'Q')
 paths.append(path)
ck(81,paths==[['P','R'],['Q','R']])
attend=set(range(8));overlaps={len(attend&set(like))for like in combinations(range(10),5)}
ck(84,overlaps=={3,4,5})
worlds=[p for p in permutations('RBK')if all(a!=b for a,b in zip(p,'RBK'))and p[0]=='K']
ck(85,worlds==[('K','R','B')])
A=set(range(3));sizes={len(A|set(B))for B in combinations(range(6),4)if 0 in B}
ck(89,sizes=={4,5,6})
ck(90,4*2==8)
origins={'A':'number','B':'number','C':'color','D':'number','E':'color'}
pairs=[p for p in combinations(origins,2)if origins[p[0]]!=origins[p[1]]]
ck(93,len(pairs)==6 and set(pairs)=={('A','C'),('A','E'),('B','C'),('B','E'),('C','D'),('D','E')})
ck(94,(2*len(set('ABC')),len(set('ABC')))==(6,3))
ck(95,1-1==0 and 3-1==2)
ck(96,{sum(w)for w in product([0,1],repeat=4)if any(w)}=={1,2,3,4})
heights={'P':6,'Q':6,'R':4};ck(97,[k for k,v in heights.items()if v==max(heights.values())]==['P','Q'])
evidence={'P':set('NC'),'Q':set('O'),'R':set()}
ck(98,[p for p in combinations(evidence,2)if set.union(*(evidence[k]for k in p))==set('NCO')]==[('P','Q')])
# A counter-world suffices to refute entailment of universal preference.
preferences=[(True,True,a,b)for a,b in product([False,True],repeat=2)]
ck(100,not all(all(p)for p in preferences) and len(colors)==4 and 'blue'in colors and 'Rani'!='Tono')
print(f'{len(checks)} finite aspects passed: '+','.join(map(str,checks)))
