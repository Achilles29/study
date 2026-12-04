"""Aspek terhingga model kegiatan, bukan pembuktian cuaca/keluarga nyata."""
from itertools import combinations,permutations,product
from pathlib import Path
import json,hashlib
P=Path(__file__).parent
assert hashlib.sha256((P/'impor.csv').read_bytes()).hexdigest()=='8a63846863ea0bb25eb5c26f8f38db1651a60f23c5b26e09e15ccfff0fc6ed68'
r=[]
def ck(n,value,expected):
 assert value==expected,(n,value,expected)
 r.append({'number':n,'actual':value,'expected':expected,'passed':True})
# Each of two independent claim parts requires a counterexample in its own area.
counter={'Rudi':set(),'Mira':{'A'},'Sari':set(),'Nala':{'B'}}
ck(61,[list(pair)for pair in combinations(counter,2)if set.union(*(counter[x]for x in pair))=={'A','B'}],[['Mira','Nala']])
ck(62,[ready and present for ready,present in [(True,False),(True,True)]],[False,True])
initial=('amati','gambar','baca','pilah')
valid=[order for order in permutations(initial)if order.index('amati')==3 and order.index('baca')<order.index('gambar')<order.index('pilah')]
ck(63,[list(order)for order in valid],[['baca','gambar','pilah','amati']])
ck('63-moved',sum(a!=b for a,b in zip(initial,valid[0])),3)
ck(65,[g1<=6 and g2<=4 for g1,g2 in [(5,4),(4,5)]],[True,False])
# Controlled-comparison attributes other than the differing roof.
comparisons=[(('same','same'),('same','same')),(('thick','rain'),('thin','clear')),(('new','known'),('old','unknown'))]
ck(66,[a==b for a,b in comparisons],[True,False,False])
ck(68,max(extra for extra in range(11)if all(10-4-extra>=tomorrow for tomorrow in [3,5])),1)
ck(70,[(opened,t)for opened,t in [(True,4),(False,4),(True,7)]if opened and t<=6],[(True,4)])
ck(71,[a<=2 and b<=3 and a+b==5 for a,b in [(2,3),(3,2),(1,4),(0,5)]],[True,False,False,False])
open_minutes={0,1,4,5}
ck(73,[start for start in range(3)if set(range(start,start+4))<=open_minutes],[])
# Decision-tree depth needed to determine whether Rani has >=2 fish days;
# Sari already has two affirmative days in every remaining completion.
worlds=list(product([0,1],repeat=3)) # R3,R4,S4
truth=lambda w:1+w[0]+w[1]>=2 and 2+w[2]>=2
def depth(worlds,remaining):
 if len({truth(w)for w in worlds})<=1:return 0
 return 1+min(max(depth([w for w in worlds if w[i]==v],remaining-{i})for v in [0,1]if any(w[i]==v for w in worlds))for i in remaining)
ck(74,depth(worlds,{0,1,2}),2)
ck('74-sufficient',all(len({truth(w)for w in worlds if (w[0],w[1])==pair})==1 for pair in product([0,1],repeat=2)),True)
ck(75,[all(shelter or not rainy for rainy in [False,True]) and large and reserved for shelter,large,reserved in [(True,False,True),(False,True,True),(True,True,True)]],[False,False,True])
ck(76,2-1,1) # one place-session missing; space/time alternatives manual
ck(79,10-(4+2),4)
ck(80,[4+max(3,2),4+3+2],[7,9])
ck(82,sorted({'paper','board','table'}-{'paper'}),['board','table'])
records=[('school',8,'clear'),('school',9,'rain'),('coast',8,'rain'),('coast',9,'clear')]
def demonstrates(indices):
 pairs=[(records[a],records[b])for a,b in combinations(indices,2)]
 same_place=any(a[0]==b[0] and a[1]!=b[1] and a[2]!=b[2]for a,b in pairs)
 same_time=any(a[1]==b[1] and a[0]!=b[0] and a[2]!=b[2]for a,b in pairs)
 return same_place and same_time
ck(83,min(n for n in range(1,5)if any(demonstrates(c)for c in combinations(range(4),n))),3)
ck(84,[2+3+3,2*(2+3)],[8,10])
ck(85,[list(order)for order in permutations(['read','draw'])if order.index('draw')==1],[['read','draw']])
ck(86,3-(1+1),1)
ck(88,[5+3-overlap for overlap in [3,2,1,0]],[5,6,7,8])
ck(89,[cap>=6 and shade and keep for cap,shade,keep in [(4,True,True),(6,True,False),(6,True,True),(6,False,True)]],[False,False,True,False])
# X placement must be dry P; check the four stated options' capacities.
plans=[(2,0,0,3),(0,2,3,0),(2,0,2,1),(0,2,0,3)] # XP,XQ,YP,YQ
ck(90,[xq==0 and xp+yp<=3 and xq+yq<=4 for xp,xq,yp,yq in plans],[True,False,False,False])
ck(92,min(count for count in [0,1,2]if (0 if count==0 else 4 if count==1 else 7)>=6-2),1)
ck(95,[(dry and opened)for dry,opened in [(True,False),(False,True)]],[False,False])
ck(96,[list(order)for order in permutations(['habit','materials','cold'])if order[0]=='habit' and order[1]!='cold'],[['habit','materials','cold']])
ck(97,[2*4-(3-1),2*4-(2*4-(3-1))],[6,2])
states={'A':('dry',True),'B':('dry',False),'C':('wet',True)}
ck(98,sorted({out for original,(surface,opened)in states.items()if surface=='dry'for out,(surface2,opened2)in states.items()if surface2==surface and opened2!=opened}),['A','B'])
hypotheses=[lambda cold,available:True,lambda cold,available:cold,lambda cold,available:available]
experiments=[(False,True),(True,False)]
ck(99,[[h(*test)for test in experiments]for h in hypotheses],[[True,True],[False,True],[True,False]])
ck('99-one-test',all(len({h(*test)for h in hypotheses})<3 for test in experiments),True)
print(json.dumps({'bounded_aspects':len(r),'results':r},ensure_ascii=False,indent=2))
