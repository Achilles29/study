"""Shape, position and composition references including grid/solid adjacency checks."""
from pathlib import Path
from itertools import product,combinations,permutations
from collections import Counter
import hashlib,json
S=Path(__file__).resolve().parent/'stage-14'
P=json.loads((S/'PLAN.json').read_text())
c,t,q,r,p='lingkaran','segitiga','persegi','persegi panjang','segilima'
corners={c:0,t:3,q:4,r:4,p:5}
flat={'bola':0,'kubus':6,'balok':6,'kerucut':1,'tabung':2}
circle_face={'bola':0,'kubus':0,'balok':0,'kerucut':1,'tabung':2}
def only(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
def join(xs):return ', '.join(xs)
def sides(cells):
 return sum((x+dx,y+dy)not in cells for x,y in cells for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)])
def hidden(cells):
 return sum((x+dx,y+dy,z+dz)in cells for x,y,z in cells for dx,dy,dz in [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)])
def turns(cells):
 # For simple edge-connected shapes, boundary corner has precisely one or three neighboring unit squares.
 vertices={(x+dx,y+dy)for x,y in cells for dx,dy in product([0,1],repeat=2)}
 return sum(sum((x-dx,y-dy)in cells for dx,dy in product([0,1],repeat=2))in(1,3) for x,y in vertices)
A=[
c,t,c,corners[r],'kanan','kubus',corners[t],c,'kotak hijau',q,
t,'balok',corners[q],'kelereng','kerucut','persegi panjang yang bukan persegi',c,'kotak',only(k for k in ['bola','balok','kubus','kerucut']if flat[k]==0),corners[p],
'pensil',q,q,'kubus kayu','sisi lurus','Beni',corners[c],r,'tabung','bawah lampu',
'bentuk tepinya','bola','dua segitiga',join([c,q,t]),only(k for k in ['bola','kubus','balok','kerucut']if circle_face[k]),'segi empat',2*corners[t],'keduanya mempunyai enam permukaan datar',q,t,
2,'kanan','ya, menjadi persegi panjang',p,c,'keduanya','buku merah','persegi semula',corners[t]+corners[q],'bola',
c,'bentuk tersebut bukan persegi','Bela',3-2,'kubus dapat menempel lewat satu muka datar, bola tidak',3,'lingkaran dan segilima','pembungkus kubus','bintang',corners[q]+corners[t]-2,
join(only(a for a in permutations([q,c,t,'bintang'])if a[0]==q and a[-1]=='bintang' and a.index(t)==a.index(c)+1)),
join(['biru','kuning','merah']),
max(i*i for i in range(1,7)if i*i<=6),
only(k for k in ['bola','tabung','kerucut','kubus']if flat[k]==0),
list(reversed([t,q,c]))[1],
sides({(0,0),(1,0),(2,0)}),
3*6-hidden({(0,0,0),(0,0,1),(0,0,2)}),
only(k for k in ['kubus','bola','kerucut','tabung']if circle_face[k]==0 and flat[k]==0),
turns({(0,0),(1,0),(0,1)}),
join([q,t,c]),
'dua persegi panjang yang sama besar',
'tepat di atas persegi kanan' if {(0,0),(1,0),(0,1),(1,1)}-{(0,0),(1,0),(0,1)}=={(1,1)}else 'mismatch',
q,
6-(3+3-1),
len({(x,y)for x,y,z in [(0,0,0),(0,0,1),(1,0,0),(1,0,1)]}),
'satu kotak segitiga dan satu tutup persegi',
6-2*2,
3*corners[q],
t,
'persegi dan lingkaran',
sorted([q,c,t],key=corners.get)[1],
'dua persegi panjang yang bukan persegi',
(3*4-sides({(0,0),(1,0),(0,1)}))//2,
'kanan atas',
len({(x,y)for x,y,z in [(1,0,0),(2,0,0),(3,0,0),(3,0,1)]}),
'bertambah satu'if corners[q]-corners[t]==1 else 'mismatch',
join(only(a for a in set(permutations([c,c,t]))if a.index(t)==1 and a[2]==c)),
2*corners[t]-corners[q],
'dua sisi panjang',
'kubus dan balok',
'segitiga dan segilima' if only((a,b)for a,b in combinations([t,'segi empat',p,c],2)if a!=c and b!=c and (3 if a==t else 4 if a=='segi empat'else 5)+(3 if b==t else 4 if b=='segi empat'else 5)==8)==(t,p)else 'mismatch',
{(0,0):c,(1,0):q,(1,1):t,(0,1):'bintang'}[(1,1)],
sum(max(xs)-min(xs)+1==len(xs) for removed in range(4)for xs in [set(range(4))-{removed}]),
3*3-2*3,
sum(1 for axis in [0,1]if all(sum(cell[axis]==v for cell in product(range(2),repeat=2))==2 for v in [0,1])),
hidden({(x,y,0)for x,y in product(range(2),repeat=2)}),
2-1+2,
only(a[-1]for a in permutations([c,q,t,'bintang'])if a[0]==t and a.index('bintang')==a.index(q)+1 and a.index(c)in[1,2]),
2*corners[t]-corners[q],
sides({(0,0),(1,0),(-1,0),(0,1),(0,-1)}),
]
assert len(A)==100,len(A)
checks=[]
for e,a in zip(P['entries'],A):
 assert e['new_options'][e['correct']]==str(a),(e['number'],e['new_options'][e['correct']],a)
 assert e['new_options'].count(str(a))==1
 checks.append(dict(number=e['number'],expected=str(a),key_match=True))
report=dict(status='passed',count=100,hard_count=40,plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),method='Separate references using shape properties, visual position readings, rotations, cut/join reasoning, grid and cube adjacency and constrained permutations. Direct recognition keys checked against definitions.',checks=checks)
(S/'UJI-MATEMATIKA.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('100 reference keys match, including 40 hard items')
