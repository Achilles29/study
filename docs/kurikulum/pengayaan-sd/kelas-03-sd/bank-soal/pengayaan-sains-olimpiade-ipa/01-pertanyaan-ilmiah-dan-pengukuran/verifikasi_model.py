"""Pemeriksaan model terpisah. Bukan pengganti kurasi makna, gambar, atau usia."""
from collections import deque,Counter
from itertools import product,permutations,combinations
from fractions import Fraction
checks=[]
def ck(n,actual,expected):
 assert actual==expected,(n,actual,expected)
 checks.append(n)
needs={'A':(3-2)+(3-1),'B':(3-1)+(3-0)}
ck(61,(needs,{k:max(0,needs[k]-4) for k in needs}),({'A':3,'B':5},{'A':0,'B':1}))
ck(62,[(a,b,c) for a,b,c in product(range(23),repeat=3) if a+b==18 and b+c==22 and a+c==20],[(8,10,12)])
ck(63,((17-3)-(12-3),(16-1)-(10-1)),(5,6))
def jug_neighbors(a,b):
 # Units of 100mL, capacities3/5. Every allowed action saturates one container.
 t=min(a,5-b);u=min(b,3-a)
 return {(3,b),(a,5),(0,b),(a,0),(a-t,b+t),(a+u,b-u)}-{(a,b)}
q=deque([((0,0),0)]);seen={(0,0)}
while q:
 s,n=q.popleft()
 if s[1]==4:break
 for nxt in jug_neighbors(*s):
  if nxt not in seen:seen.add(nxt);q.append((nxt,n+1))
ck(64,n,6)
# Simulate the stated 3-versus3 strategy for every possible heavier stone.
found=[]
for heavy in range(8):
 weights=[1+(i==heavy) for i in range(8)]
 l=sum(weights[:3]);r=sum(weights[3:6])
 group=[6,7] if l==r else list(range(3)) if l>r else list(range(3,6))
 i,j=group[:2]
 if weights[i]>weights[j]:answer=i
 elif weights[j]>weights[i]:answer=j
 else:answer=group[2]
 found.append(answer)
ck(65,(found,3<8), (list(range(8)),True))
ck(66,sorted(set(range(11,16))&set(range(10,13))),[11,12])
ck(67,[(x,b,y) for x,b,y in product(range(51),repeat=3) if 10+x==42 and b+x==50 and b+y==45],[(32,18,27)])
ck(68,(25-(8-10))-(14-(13-10)),16)
conditions={'P':(0,False),'Q':(0,True),'R':(1,False),'S':(1,True)}
ck(69,[a+b for a,b in combinations(conditions,2) if conditions[a][0]==conditions[b][0] and conditions[a][1]!=conditions[b][1]],['PQ','RS'])
ck(70,(len({12,12,12}),12-10,17-(12-10)),(1,2,15))
ck(71,{(wide,fold) for wide,fold in product((False,True),repeat=2) if wide!=fold},{(True,False),(False,True)})
counts={'A':Fraction(4*30,10),'B':Fraction(6*30,20),'C':Fraction(5*30,15)}
ck(72,(sorted(counts,key=counts.get,reverse=True),counts),(['A','C','B'],{'A':12,'B':9,'C':10}))
ck(73,[(back,6+back+3) for back in range(10) if 6-back+3==4],[(5,14)])
p,q=(5,13),(8,15);common=min(p[1],q[1])-max(p[0],q[0])
ck(74,(common,p[1]-p[0]+q[1]-q[0]-common),(5,10))
configs=list(permutations((6,10)))
ck(75,([s[1]>s[0] for s in configs],len({s[0] for s in configs}),len({s[1] for s in configs})),([True,False],2,2))
ck(76,[(17-e,22-e,(22-e)-(17-e)) for e in (2,3)],[(15,20,5),(14,19,5)])
ck(77,[(w,4*w+3*2) for w in range(10) if 6*w+5==29],[(4,22)])
ck(79,7*Fraction(4,2),14)
trials=[(material,volume,trial) for material in 'ABC' for volume in (10,20) for trial in range(2)]
ck(80,(len(trials),sum(v for _,v,_ in trials)),(12,180))
cal=[(m,b) for m in range(1,11) for b in range(-10,11) if 3*m+b==4 and 6*m+b==10]
ck(81,(cal,[8*m+b for m,b in cal]),([(2,-2)],[14]))
ck(82,[(large,small) for large,small in product(range(8),repeat=2) if large+small==7 and large*200+small*100==1000],[(3,4)])
ck(83,(12>8,Fraction(8,10)>Fraction(12,20)),(True,True))
ck(84,[(p,q) for p in range(21) for q in range(41) if p+q==60],[(20,40)])
worst={'A':max(4,9,4),'B':max(5,6,7),'C':max(8,8,8)}
ck(85,(min(worst,key=worst.get),min(worst.values())),('B',7))
orders=set(permutations('AABB'))
ck(86,sorted(''.join(s) for s in orders if sum(i for i,x in enumerate(s) if x=='A')==sum(i for i,x in enumerate(s) if x=='B')),['ABBA','BAAB'])
possible=[]
for changes in product((0,1),repeat=6):
 colour=0;at={0:0}
 for t,c in enumerate(changes,1):colour^=c;at[t]=colour
 if at[3]==1 and at[6]==0:possible.append(sum(changes))
ck(87,sorted(set(possible)),[2,4,6])
ck(88,(Fraction(30*10,10),Fraction(20*10,20)),(30,10))
ck(89,([mm for mm in range(101) if ((mm+5)//10)==5],((52+5)//10)),(list(range(45,55)),5))
ck(90,[(c,3*c-30) for c in range(30) if 2*c+4==30],[(13,9)])
ck(91,sorted({3+7+n for n in range(3,8)}),list(range(13,18)))
readings=list(product(range(5),range(2),range(3)))
ck(92,(len(readings),len({x[0] for x in readings})),(30,5))
weights=[2*5+2+1,5+2*2+1,3*2+1]
separators=[ref for ref in (10,7,13,1) if len({(w>ref)-(w<ref) for w in weights})==3]
ck(93,(weights,separators),([13,10,7],[10]))
ck(94,(21-(14-10))-(16-(12-10)),3)
alltotals={40+sum(s) for s in product(range(1,9),repeat=5)}
ck(95,(min(alltotals),max(alltotals),len(alltotals)),(45,80,36))
ck(96,[x for x in range(11) if x-3 in (2,3,4) and 10-x in (2,3,4)],[6,7])
ck(97,[mid for mid in range(5,11) if (mid-5==2)+(10-mid==2)==1],[7,8])
remaining=[4,7];clock=0
for dt,flip in [(4,0),(3,1),(1,1)]:
 remaining=[r-dt for r in remaining];clock+=dt
 remaining[flip]=[4,7][flip]-remaining[flip]
ck(98,(clock+remaining[1],remaining[1]),(9,1))
config=[(2,4,6),(3,3,6),(2,5,5)]
ck(99,[i for i in range(3) if len({s[i] for s in config})==3],[1])
records=[('A',10,10,10),('A',10,10,20),('A',10,10,10),('B',10,10,10),('B',10,20,10)]
valid=Counter(material for material,length,width,water in records if (length,width,water)==(10,10,10))
ck(100,(valid,3-valid['A'],3-valid['B']),(Counter(A=2,B=1),1,2))
print('PASS',len(checks),'checks on',len(set(checks)),'hard questions:',','.join(map(str,checks)))
