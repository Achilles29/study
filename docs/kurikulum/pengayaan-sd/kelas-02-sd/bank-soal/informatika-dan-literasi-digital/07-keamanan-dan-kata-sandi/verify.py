"""Finite reasoning checks, independent of CSV export; not a complete semantic proof."""
from itertools import product,permutations,combinations
checks=[]
def ok(n,v):
 assert v,n
 checks.append(n)
# Account session remains active under a device screen lock in this model.
state={'session':True,'locked':True};state['locked']=False;ok(61,state=={'session':True,'locked':False})
orders=[x for x in permutations('SKPM') if x.index('S')<x.index('K') and x.index('P')==x.index('K')+1 and x.index('P')<x.index('M')];ok(62,orders==[('S','K','P','M')])
functions={'P':{'save'},'Q':{'lock'},'R':{'save','logout'},'T':{'redact'}};target={'save','logout','redact'}
plans=[x for n in range(1,5) for x in combinations(functions,n) if target<=set().union(*(functions[z] for z in x))];minimum=min(map(len,plans));ok(63,minimum==2 and [x for x in plans if len(x)==minimum]==[('R','T')])
worlds=[(using,permission,allaccounts) for using,permission,allaccounts in product([False,True],repeat=3) if using and (not using or permission)];ok(64,all(x[1] for x in worlds) and {x[2] for x in worlds}=={False,True})
ok(65,{0+0+c+1 for c in [0,1]}=={1,2})
colors='RB';ok(66,len([x for x in product(colors,repeat=3) if x[0]!=x[-1]])==4)
symbols=('moon','star','cloud');ok(67,len([x for x in permutations(symbols) if x.index('moon')<x.index('star')])==3)
p=['star','moon'];q=['moon','star'];ok(68,p[::-1]+['moon']==q+['moon']==['moon','star','moon'])
worlds=[x for x in product(range(2),repeat=5) if x[0]==x[1]==x[2] and x[3]!=x[2] and x[3]==x[4]];ok(69,all([i for i,v in enumerate(x) if v==x[2]]==[0,1,2] for x in worlds))
ok(70,all(not p for p,q in [(False,False),(False,True)]) and {q for p,q in [(False,False),(False,True)]}=={False,True})
# Both necessary repairs: changing the leaked secret and ending the separate session.
functions={'change':{'secret'},'end':{'session'},'local-lock':{'local'},'rename':set()};ok(72,[x for x in combinations(functions,2) if {'secret','session'}<=set().union(*(functions[z] for z in x))]==[('change','end')])
worlds=[len(set(a)|set(b)) for a in combinations(range(7),4) for b in combinations(range(7),3) if len(set(a)&set(b))==2];ok(73,set(worlds)=={5})
perm={'P':(True,False),'Q':(False,True),'R':(True,True)};ok(75,[x for x,v in perm.items() if all(v)]==['R'])
worlds=[(a,b) for a,b in product([False,True],repeat=2) if sum([a,b,not a and not b])==2];ok(76,worlds==[(True,True)])
ok(77,set(x for x in product(colors,repeat=3) if all(x[i]!=x[i+1] for i in range(2)))=={('R','B','R'),('B','R','B')})
orders=[x for x in permutations('PQRS') if x.index('P')<x.index('R')<x.index('Q') and x.index('S')<x.index('Q')];ok(78,set(orders)=={tuple('PRSQ'),tuple('PSRQ'),tuple('SPRQ')})
ok(79,[x for x in product(colors,repeat=2) if x[0]=='R']==[('R','R'),('R','B')])
files={'A','B'};files.add('C');files-={'A','B'};ok(80,files=={'C'})
requirements={'P':(False,True),'Q':(True,False),'R':(True,True)};ok(81,[x for x,v in requirements.items() if all(v)]==['R'])
confirmed={'P':False,'Q':True,'R':False};ok(82,[x for x,v in confirmed.items() if v]==['Q'])
leaks={'P':{'password'},'Q':{'code'},'R':{'password','code'},'S':set()};ok(83,[x for x,v in leaks.items() if v]==['P','Q','R'])
assign=[x for x in permutations(['active','locked','out']) if x[0]=='active' and x[1]=='locked'];ok(85,assign==[('active','locked','out')])
ok(86,len(set(permutations('RBB')))==3)
ends=[9,10,11];ok(88,sum(t>10.5 for t in ends)==1)
x=['R','B','R'];x[0],x[1]=x[1],x[0];x[1],x[2]=x[2],x[1];ok(89,x==['B','R','R'])
folders={'1':{'A','B'},'2':{'A','C'}};del folders['1'];ok(91,[(k,z) for k,v in folders.items() for z in v if z=='A']==[('2','A')])
worlds=[(a,b) for a,b in product([False,True],repeat=2) if sum([a,b,a and b,not a])==3];ok(92,worlds==[(True,True)])
ok(94,len(list(product(['R','B'],['moon','cloud','star'])))==6)
remaining={'P':0,'Q':1,'R':2};ok(96,sum(n>0 for n in remaining.values())==2)
ok(97,all(x!=x[::-1] and x[1]==x[::-1][1] for x in permutations('ABC')))
ok(98,9<=9.5<10)
states={'P':(True,False),'Q':(True,True),'R':(False,True),'S':(True,True)};ok(100,[x for x,(saved,active) in states.items() if not saved or active]==['Q','R','S'])
print(f'{len(checks)} finite aspects passed: '+','.join(map(str,checks)))
