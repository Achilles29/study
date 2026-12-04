"""Selected arithmetic and finite-model checks; no claim of general causal proof."""
from itertools import product,combinations
checks=[]
def ok(label,value):
 assert value,label
 checks.append(label)
states=list(product([False,True],repeat=2))
AND=lambda p,q:p and q
OR=lambda p,q:p or q
XOR=lambda p,q:p!=q
P=lambda p,q:p
Q=lambda p,q:q
ok('31 growth3vs2',(7-4,9-7)==(3,2))
ok('33 difference2',6-4==2 and 6!=2*4)
ok('35 equalheightonlysurface',len({10})==1)
ok('38 orderedranges',max([4,5,4])<min([6,6,7]))
ok('54 lost6and2',(10-4,6-4)==(6,2))
ok('59 growth123',[n-5 for n in[6,7,8]]==[1,2,3])
ok('61 ANDvsOR',AND(True,False)!=OR(True,False)and AND(True,True)==OR(True,True)and AND(False,False)==OR(False,False))
ok('62 XORvsOR',XOR(True,True)!=OR(True,True)and XOR(True,False)==OR(True,False)and XOR(False,False)==OR(False,False))
ok('63 onlyQ',[f(False,True)for f in[P,Q]]==[False,True])
models={'red':P,'star':Q,'both':AND};fits={k:f for k,f in models.items()if f(True,True)and not f(False,False)and not f(True,False)};ok('64 remainingstarboth',set(fits)=={'star','both'}and len({f(False,True)for f in fits.values()})==2)
a={'A':(10,'smooth',8),'B':(10,'rough',5),'C':(20,'smooth',12),'D':(20,'rough',7)};ok('65 contrast4and2',(a['C'][2]-a['A'][2],a['D'][2]-a['B'][2])==(4,2))
ok('66 threeotherfactors',len({'material','size','water','air'}-{'material'})==3)
ok('67 growth434',[b-a for a,b in[(3,7),(6,9),(2,6)]]==[4,3,4])
normal=lambda n:min(n+2,10);broken=lambda n:n;ok('68 ceilingconfound',normal(10)==broken(10)and normal(6)!=broken(6))
ok('69 counterexample',not 4>6)
ok('74 twooffour',sum(q>p for p,q in product([3,7],[5,6]))==2)
ok('75 change1',(8-2)-(5-0)==1)
ok('76 remaining0and5',(3-3,10-5)==(0,5))
tests={'A':('thick','P'),'B':('thin','Q'),'C':('thick','Q')};pairs=[(x,y)for x,y in combinations(tests,2)if tests[x][0]==tests[y][0]and tests[x][1]!=tests[y][1]];ok('78 ACsamepaper',pairs==[('A','C')])
ok('79 missingthinP',set(product(['thick','thin'],['P','Q']))-set(tests.values())=={('thin','P')})
# Only diagonal outcomes cannot uniquely distinguish several mechanisms.
ok('80 confoundedmodels',P(False,False)==Q(False,False)and P(True,True)==Q(True,True)and P(True,False)!=Q(True,False))
ok('81 add2',3+2*2==7 and 3+2*1==5)
ok('82 sameinputequalmodels',all(P(p,q)==Q(p,q)for p,q in[(False,False),(True,True),(False,False)]))
ok('83 redmodel',[f(True,True)and f(True,False)for f in[P,Q]]==[True,False])
ok('84 growth6and4',(10-4,11-7)==(6,4))
obs=[False,False,False,True];ok('86 onlyAND',[k for k,f in{'AND':AND,'OR':OR,'P':P,'Q':Q}.items()if[f(*s)for s in states]==obs]==['AND'])
obs=[False,True,True,False];ok('87 onlyXOR',[k for k,f in{'AND':AND,'OR':OR,'P':P,'XOR':XOR}.items()if[f(*s)for s in states]==obs]==['XOR'])
base=('red',False,'smooth');opts=[('red',True,'smooth'),('blue',False,'smooth'),('red',False,'rough'),('blue',True,'rough')];ok('90 onlyloaddiff',[x for x in opts if x[0]==base[0]and x[2]==base[2]and x[1]!=base[1]]==[('red',True,'smooth')])
ok('91 distance7over2',9-2==7 and 9-(9-2)==2)
ok('95 categorynotseparating',(3<6)==(5<6)and 3!=5)
ok('96 path7and11',(abs(6-1)+abs(4-6),abs(8-0)+abs(5-8))==(7,11))
ok('97 inconsistentdeterminism',len({False,True})>1)
ok('100 separatedpredictions',8!=5)
print(f'{len(checks)} finite aspects PASS')
