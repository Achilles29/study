"""Independent finite checks of selected fictional IPO cases, not a semantic/difficulty certification."""
from itertools import product,permutations
checks=[]
def ck(n,value):
 assert value,n
 checks.append(n)
ck(61,[x for x in range(12)if (x+3)*2==14]==[4])
ck(62,((3+2)*2,3*2+2)==(10,8))
ck(63,'KOTA'[::-1][1:]=='TOK'and 'KOTA'[1:][::-1]=='ATO')
rules=[lambda x:x+2,lambda x:x*2]
compatible=[f for f in rules if all(f(x)==y for x,y in [(2,4),(3,5)])]
ck(64,len(compatible)==1 and [x for x in range(10)if compatible[0](x)==8]==[6])
ck(65,min(x for x in range(1,11)if len({x+1,x+2,2*x})==3)==3)
seqs=[''.join(p)for p in product('PQ',repeat=3)if p.count('P')==2]
ck(66,sorted(seqs)==['PPQ','PQP','QPP'] and [p for p in seqs if p.endswith('Q')]==['PPQ'])
ck(67,(1+2)*2+2==8)
A=lambda x:min(x+2,5);B=lambda x:x+1
ck(68,(B(A(4)),A(B(4)))==(6,5))
logs=[(2,4),(3,6),(4,6)];truths=[[f(x)==y for x,y in logs]for f in rules]
ck(69,truths==[[True,False,True],[True,True,False]]and [j for j in range(3)if all(t[j]for t in truths)]==[0])
state='siang';photos=[]
for button in 'ABBA':
 if button=='A':photos.append(state)
 else:state='malam'if state=='siang'else'siang'
ck(70,photos==['siang','siang'])
ck(71,[(r,b)for r,b in [(1,0),(1,1),(0,0)]if bool(r)!=bool(b)]==[(1,0)])
D={'P':'H','Q':'L','R':'H'}
ck(72,[''.join(s)for s in product(D,repeat=2)if ''.join(D[c]for c in s)=='HL']==['PQ','RQ'])
ck(73,{2+a+b for a,b in permutations([1,2])}=={5})
ck(75,tuple(reversed([x+1 for x in[2,4]]))==(5,3))
ck(77,[x for x in range(10)if x+1==4 and x+3==6]==[3])
ck(78,(2+1)*2==6 and 2*2+1!=6)
P=lambda s:s[:-1];Q=lambda s:s+'A'
ck(81,(Q(P('BOLA')),P(Q('BOLA')))==('BOLA','BOLA'))
f=lambda x:x+2 if x<5 else x-2
ck(82,[x for x in[2,4,6,8]if f(x)==4]==[2,6])
F={'A':1,'B':2};possible=[]
for n in range(1,4):
 for s in product(F,repeat=n):
  if sum(F[c]for c in s)==3:possible.append(''.join(s))
ck(89,possible==['AB','BA','AAA'])
changes=[]
for a,b in product([2,4,5,7],repeat=2):
 if sum([a!=2,b!=5])==1 and a+b+1==10:changes.append((a,b))
ck(90,changes==[(2,7),(4,5)])
ck(94,[(x,x+1)for x in range(10)if x+1+2==8]==[(5,6)])
ck(95,[x+1 for x in[1,2,3,4]if x>2]==[4,5])
ck(96,[(len(s),s.startswith('A'))for s in['AMAN','AYAM']]==[(4,True),(4,True)])
ck(98,[p for p in[(9,5),(9,3),(7,5),(8,3)]if p[0]-7==p[1]-3 and p[0]-p[1]==4]==[(9,5)])
print(f'{len(checks)} finite aspects passed: '+','.join(map(str,checks)))
