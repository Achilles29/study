"""Independent finite checks for stated fictional rules; not a semantic or difficulty calibration."""
from itertools import permutations,combinations,product
checks=[]
def ck(n,ok):
 assert ok,n
 checks.append(n)
# Assignment rather than a count of all six unconstrained permutations.
allowed=[set('FG'),set('FR'),set('GR')]
a=[p for p in permutations('FGR') if all(v in allowed[i]for i,v in enumerate(p))]
ck(61,a==[('F','R','G'),('G','F','R')])
roles=['H','H','P','D']; worlds=set(permutations(roles))
ck(66,[w for w in worlds if w[0]=='D'and w[1]=='P'and w[2]=='H']==[('D','P','H','H')])
programs={'P':set('TF'),'Q':set('FS'),'R':set('TS')}
covers=[p for n in range(1,4)for p in combinations(programs,n)if set.union(*(programs[k]for k in p))==set('TFS')]
ck(63,min(map(len,covers))==2 and len([p for p in covers if len(p)==2])==3)
a='RUMAH';b=a;a=a[1:];c=a;ck(64,(b,c)==('RUMAH','UMAH'))
# Prices include independent choices for physical functions and instructions.
ck(77,min(3,2+2)+min(3,1+1)==5)
worlds=[p for p in permutations('HPD')if sum([p[0]=='D',p[0]=='H',p[1]=='D'])==2]
ck(78,worlds==[('H','D','P')])
rules=[lambda x:x,lambda x:x+1,lambda x:4]
ck(79,{f(2)for f in rules if f(3)==4}=={3,4})
parts={'P':set('CL'),'Q':set('MS'),'R':set('LS'),'X':set('F'),'Y':set('A'),'Z':set('FA')};prices=dict(zip(parts,[2,2,2,1,1,3]))
valid=[(sum(prices[k]for k in ss),ss)for n in range(1,7)for ss in combinations(parts,n)if set.union(*(parts[k]for k in ss))==set('CLMSFA')]
ck(80,min(v for v,ss in valid)==6 and [ss for v,ss in valid if v==6]==[('P','Q','X','Y')])
ck(81,max(n for n in range(7)if 2+n<=6)==4)
types=dict(zip('ABCDEF','HPDHPD'))
removed=[ss for ss in combinations(types,2)if sorted(types[k]for k in types if k not in ss)==sorted('HHPD')]
ck(83,len(removed)==4 and ('B','F')in removed and all(ss not in removed for ss in [('A','B'),('C','F'),('B','E')]))
shared={'P':set('F'),'Q':set('FS'),'R':set('S')}
ck(90,[p for p in combinations(shared,2)if shared[p[0]]&shared[p[1]]]==[('P','Q'),('Q','R')])
K=['H','H','P'];L=['H','D','D'];valid=[]
for i,j in product(range(3),repeat=2):
 k=K.copy();l=L.copy();k[i],l[j]=l[j],k[i]
 if sorted(k)==sorted(l)==sorted('HPD'):valid.append((i,j))
ck(93,valid==[])
# Minimum pair swaps to repair all three cyclically misplaced roles.
start=('D','H','P');goal=('H','P','D');states={start}
for n in range(3):
 if goal in states:break
 out=set()
 for s in states:
  for i,j in combinations(range(3),2):a=list(s);a[i],a[j]=a[j],a[i];out.add(tuple(a))
 states=out
ck(97,n==2)
print(f'{len(checks)} finite aspects passed: '+','.join(map(str,checks)))
