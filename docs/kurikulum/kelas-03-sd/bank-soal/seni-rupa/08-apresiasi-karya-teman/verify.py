"""Independent finite checks of explicit visual-card, viewpoint and exhibition puzzles."""
from itertools import product,permutations,combinations
from fractions import Fraction
from collections import Counter
import json
checks={}
cards={'A':[('circle','blue')]*3+[('triangle','yellow')], 'B':[('circle','blue')]*2+[('triangle','yellow')]*2,'C':[('circle','yellow')]*3+[('triangle','blue')],'D':[('circle','yellow')]*2+[('triangle','blue')]*2}
checks[61]=[c for c,v in cards.items() if sum(s=='circle' for s,k in v)>sum(s=='triangle' for s,k in v) and all(k=='yellow' for s,k in v if s=='circle')]==['C']
# Distinct locations under two perpendicular reflections; one seed is on one mirror.
orbit=lambda p:{(sx*p[0],sy*p[1]) for sx,sy in product((-1,1),repeat=2)}
checks[62]=(len(orbit((0,2))),len(orbit((-2,2))))==(2,4)
materials={'Arya':'collage','Bima':'paint','Cici':'clay'};solutions=[]
for assignment in permutations(('Arya','Bima','Cici')):
 d=dict(zip(('Pagi','Hujan','Malam'),assignment))
 if materials[d['Hujan']]!='clay' and d['Hujan']!='Arya' and d['Malam']!='Cici':solutions.append(d)
checks[63]=len(solutions)==1 and solutions[0]['Pagi']=='Cici'
# With headings encoded clockwise from north, left is heading minus one quarter-turn.
left=lambda heading:(heading-1)%4
checks[66]=(left(2),left(0))==(1,3) # South-facing left=east; north-facing left=west.
original=((1,0),(-1,1));rot=lambda p:tuple(-v for v in p);mirror=lambda p:(-p[0],p[1])
checks[67]=tuple(rot(p) for p in original)==((-1,0),(1,-1)) and tuple(mirror(p) for p in original)!=((-1,0),(1,-1))
flowercounts=[(a,b,c) for a,b,c in product(range(12),repeat=3) if a+b==9 and b+c==11 and c+a==10]
checks[71]=flowercounts==[(4,5,6)] and flowercounts[0][2]==2*3
initial=('red','blue','yellow','blue');new=('red','blue','blue','yellow')
rotations={initial[i:]+initial[:i] for i in range(4)};checks[72]=new not in rotations
valid=[]
for a,b in combinations(cards,2):
 v=cards[a]+cards[b];shapes=Counter(s for s,k in v);colours=Counter(k for s,k in v)
 if colours['blue']==colours['yellow'] and shapes['circle']==3*shapes['triangle']:valid.append((a,b))
checks[73]=valid==[('A','C')]
# All total height orders satisfying the observations, rather than assuming an unobserved comparison.
orders=[o for o in permutations('ABCD') if o.index('A')>o.index('B') and o.index('C')>o.index('B') and o.index('D')>o.index('A')]
checks[74]={o[-1] for o in orders}=={'C','D'}
works={'A':('leaf','paper'),'B':('leaf','clay'),'C':('animal','clay'),'D':('animal','paper')};routes=[]
for tail in permutations('BCD'):
 r=('A',)+tail;ok=True
 for i,(a,b) in enumerate(zip(r,r[1:])):
  keep=0 if i%2==0 else 1;change=1-keep
  ok &= works[a][keep]==works[b][keep] and works[a][change]!=works[b][change]
 if ok:routes.append(r)
checks[77]=routes==[('A','B','C','D')]
def components(edges):
 parent=dict(zip('ABC','ABC'))
 def root(x):
  while parent[x]!=x:x=parent[x]
  return x
 for a,b in edges:parent[root(a)]=root(b)
 return len({root(x) for x in parent})
checks[78]=components([('A','B')])==2 and components([('A','B'),('A','C')])==1
summary=lambda card:(Counter(s for s,c in card),Counter(c for s,c in card))
checks[80]=summary(cards['B'])==summary(cards['D']) and cards['B']!=cards['D']
checks[82]=(24*Fraction(1,2),12*Fraction(3,4))==(12,9) and Fraction(1,2)<Fraction(3,4)
gray={tuple(shape for shape,colour in card) for card in cards.values()};checks[85]=len(gray)==2
pajang={'P':12,'Q':11,'R':13};bases={'P':3,'Q':1,'R':5};objects={k:pajang[k]-bases[k] for k in pajang}
checks[86]=max(pajang,key=pajang.get)=='R' and max(objects,key=objects.get)=='Q' and objects=={'P':9,'Q':10,'R':8}
# Three pairings of four cyclic boundary points. Only the alternating-endpoint pair crosses.
matchings=[(('A','B'),('C','D')),(('A','C'),('B','D')),(('A','D'),('B','C'))]
index={x:i for i,x in enumerate('ABCD')}
def crosses(pair):
 (a,b),(c,d)=[sorted(index[x] for x in p) for p in pair]
 return (a<c<b)!=(a<d<b)
checks[89]=[m for m in matchings if not crosses(m)]==[matchings[0],matchings[2]]
colours=set(permutations(('red','red','blue','yellow')));ok=[]
for pattern in colours:
 red=[(i//2,i%2) for i,v in enumerate(pattern) if v=='red']
 if sum(abs(a-b) for a,b in zip(red[0],red[1]))==2:ok.append(pattern)
checks[95]=len(ok)==4
states=[components(edges) for edges in [[('A','B')],[('A','B'),('A','C')],[('A','B'),('A','C'),('B','C')]]]
checks[96]=states==[2,1,1] and sum(b<a for a,b in zip(states,states[1:]))==1
possible=set(permutations('OOOKT'));strings=[''.join(p) for p in possible];valid=[p for p in strings if all(t in p for t in ('OKO','OTO','KOT'))]
checks[98]=valid==['OKOTO']
checks[99]=(Fraction(1,4),Fraction(1+2,4+2))==(Fraction(1,4),Fraction(1,2))
people=('Hana','Iwan','Jeni','Kiki');arrangements=[p for p in permutations(people) if all(a!=b for a,b in zip(p,people))]
checks[100]=len(arrangements)==9 and all(sum(p.index('Hana')==i for p in arrangements)==3 for i in range(1,4))
oldbirds=set(range(5));newbirds={5,6};known_meanings={0:'adik',1:'adik'};current_nearest=newbirds
checks[93]=len(oldbirds|newbirds)==7 and all(b not in known_meanings for b in current_nearest)
original_leaves=set(range(5));photo_leaves={0,1,2};sketch_leaves={'O'+str(x) for x in photo_leaves};digital_view=sketch_leaves|{'digital_extra'}
checks[97]=(len(original_leaves),len(sketch_leaves),len(digital_view))==(5,3,4) and len(original_leaves-photo_leaves)==2
failed=[n for n,v in checks.items() if not v];assert not failed,failed
print(json.dumps({'models_passed':len(checks),'question_numbers':list(checks),'scope':'finite explicit scenarios; does not establish psychometric difficulty or universal interpretations'},ensure_ascii=False))
