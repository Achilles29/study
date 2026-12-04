"""Finite checks of selected classification constraints, not full semantic certification."""
from itertools import combinations,product
checks=[]
def ok(n,v):
 assert v,n
 checks.append(n)
universe=set(range(8));a=set(range(5));valid=[set(b)for b in combinations(universe,4)if a|set(b)==universe];ok(61,{len(a&b)for b in valid}=={1})
a=set(range(6));b={3,4,5,6,7};ok(62,len(set(range(10))-(a|b))==2)
a=set(range(5));b={3,4,5,6};ok(63,len(a^b)==5)
a={0,1,2};valid=[set(b)for b in combinations(range(6),3)];ok(65,{len(a&b)for b in valid}=={0,1,2,3})
words=['tas','topi','batu','sapu'];rules=[lambda w:w.startswith('t'),lambda w:'t'in w,lambda w:len(w)==3,lambda w:w.endswith('i')];ok(66,[i for i,r in enumerate(rules)if [r(w)for w in words]==[True,True,False,False]]==[0])
ok(68,5+5!=8)
ok(71,sum(n==2 and n>=2 for n in [2,2,2,3,3])==3)
rules=[lambda small,num:num,lambda small,num:small,lambda small,num:small or num,lambda small,num:True];ok(72,[i for i,r in enumerate(rules)if r(False,True)and not r(True,False)]==[0])
pockets={0,1,2,3};zipper={2,3,4};ok(73,(len(zipper),len(pockets-zipper),len(set(range(6))-(zipper|pockets)))==(3,2,1))
ok(74,[dash for dash in (False,True)if not(True and dash)]==[False])
ok(75,[n for n in range(1,10)if not n<5 and not n>5]==[5])
wet={'P','T'};dry={'Q','R','S','U'};old=(wet.copy(),dry.copy());wet.remove('P');dry.add('P');dry.remove('Q');wet.add('Q');ok(78,(len(dry),len(wet))==(4,2)and (wet,dry)!=old)
ok(79,sum(not v for bits in [(True,False),(False,True),(False,False)]for v in bits)==4)
big=set(range(5));numbers=[set(b)for b in combinations(range(8),4)if len(big&set(b))==2];ok(81,{len((set(range(8))-big)-b)for b in numbers}=={1})
ok(85,not 3<=2)
bits=[(True,True),(True,False),(False,True),(False,False)];ok(89,[i for i,(a,b)in enumerate(bits)if a==b]==[0,3]);ok(90,[i for i,(a,b)in enumerate(bits)if a!=b]==[1,2])
worlds=list(product((False,True),repeat=3));result=lambda w:(False,w[1],False)
sufficient=[]
for size in range(4):
 for queried in combinations(range(3),size):
  if all(result(a)==result(b)for a in worlds for b in worlds if all(a[i]==b[i]for i in queried)):sufficient.append(queried)
ok(91,min(map(len,sufficient))==1 and (1,)in sufficient)
a=set(range(4));bs=[set(b)for b in combinations(range(5),4)];ok(92,min(len(a&b)for b in bs)==3)
ok(94,len(set('PQ')|set('QR'))==3)
ok(96,{wheel for wheel,accepted in product((False,True),repeat=2)if (not wheel or accepted)and accepted}=={False,True})
ok(97,sum(n>=5 and not n>5 for n in [4,5,5,6,7])==2)
wheel={0,1,2};handle={0,1,2,3,4};ok(98,(len(handle-wheel),len(set(range(6))-(handle|wheel)))==(2,1))
options=[([1,2,3],[4,5,6]),([1,1,2],[4,5,6]),([1,2,3],[4,5]),([1,2,4],[3,5,6])];ok(100,[i for i,(a,b)in enumerate(options)if sorted(a+b)==list(range(1,7))and all(n<=3 for n in a)and all(n>3 for n in b)]==[0])
print(f'{len(checks)} finite aspects passed: '+','.join(map(str,checks)))
