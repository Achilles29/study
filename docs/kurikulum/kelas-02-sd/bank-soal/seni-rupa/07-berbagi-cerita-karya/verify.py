"""Finite checks for selected story constraints; not a semantic-review substitute."""
from itertools import product,permutations,combinations
checked=[]
def ok(n,condition):
 assert condition,n
 checked.append(n)
# 61: all evidence-card subsets and their full cost.
cards={'A':({'color','line'},2),'B':({'color','material'},2),'C':({'line','back'},2),'D':({'material','back'},3)}
valid=[]
for k in range(1,5):
 for names in combinations(cards,k):
  if set.union(*(cards[n][0] for n in names))=={'color','line','material','back'}:valid.append((sum(cards[n][1] for n in names),names))
best=min(v[0] for v in valid)
ok(61,best==4 and {n for cost,n in valid if cost==best}=={('B','C')})
# 65: each of three children holds a distinct role.
worlds=[(N,R,S) for N,R,S in permutations('GBR') if N!='B' and R!='G' and S!='R' and R!='R']
ok(65,worlds==[('R','B','G')])
# 75: all five-card orders; endpoints and the before/after-photo block.
worlds=[s for s in permutations('GBFSR') if s[0]=='G' and s[-1]=='R' and s.index('S')==s.index('F')+1]
ok(75,set(worlds)=={tuple('GBFSR'),tuple('GFSBR')})
# 76: two creators each worked on two of all three parts.
parts=set(range(3));worlds=[]
for m in combinations(parts,2):
 for r in combinations(parts,2):
  M,R=set(m),set(r)
  if M|R==parts:worlds.append((len(M&R),len(M^R)))
ok(76,len(worlds)==6 and set(worlds)=={(1,2)})
# 77: order statements, exactly two correct, installation not first.
worlds=[]
for s in permutations('LFP'):
 p={x:s.index(x) for x in s}
 if sum((p['L']<p['F'],p['F']<p['P'],p['P']<p['L']))==2 and p['P']!=0:worlds.append(s)
ok(77,set(worlds)=={tuple('LFP'),tuple('FPL')} and all(s.index('F')<s.index('P') for s in worlds))
# 79: all three-step +2/-1 histories with the observed endpoints.
worlds=[]
for ops in product((2,-1),repeat=3):
 n=6;valid=True
 for delta in ops:
  n+=delta
  if n<0:valid=False
 if valid and n==9:worlds.append(ops)
ok(79,len(worlds)==3 and all(s.count(2)==2 and s.count(-1)==1 for s in worlds) and {s[-1] for s in worlds}=={2,-1})
# 81: candidate drawings and truth values of the three notes.
worlds=[]
for name,leaves,flowers in [('A',2,1),('B',1,2),('C',2,2)]:
 if sum((leaves+flowers==3,leaves>flowers,flowers==2))==2:worlds.append((name,leaves,flowers))
ok(81,{s[0] for s in worlds}=={'A','B'} and {l+f for _,l,f in worlds}=={3})
# 84: assign all four labels globally, not independently per photo.
photos={'A':(False,0),'B':(True,3),'C':(True,2),'D':(True,0)}
conditions={'P':lambda g,d:not g,'Q':lambda g,d:g,'R':lambda g,d:d>=2,'S':lambda g,d:d==3}
worlds=[labels for labels in permutations('PQRS') if all(conditions[label](*state) for label,state in zip(labels,photos.values()))]
ok(84,worlds==[tuple('PSRQ')])
# 86: one chain and one card that cannot be an endpoint.
worlds=[s for s in permutations('GBUR') if s.index('G')<s.index('U')<s.index('R') and s.index('B') not in (0,3)]
ok(86,set(worlds)=={tuple('GBUR'),tuple('GUBR')})
# 92: two independently ordered middle-card pairs.
worlds=[s for s in permutations('GBFSUR') if s[0]=='G' and s[-1]=='R' and s.index('F')<s.index('S') and s.index('B')<s.index('U')]
ok(92,len(worlds)==6)
# 94: require full coverage after every possible chosen-card loss.
support={'A':set('GB'),'B':set('BR'),'C':set('GR'),'D':set('GBR')};valid=[]
for k in range(1,5):
 for chosen in combinations(support,k):
  if all(set().union(*(support[x] for x in chosen if x!=lost))==set('GBR') for lost in chosen):valid.append(chosen)
m=min(map(len,valid))
ok(94,m==3 and len([s for s in valid if len(s)==m])==4)
# 95: all two-card G/R sets that share exactly one card with three-card process.
U=set(range(6));P={0,1,2};choices=[set(s) for s in combinations(U,2) if len(set(s)&P)==1]
counts={len(G|P|R) for G in choices for R in choices}
ok(95,counts=={4,5})
# 99: identify individual leaves, follow both recolorings and count touched identities.
start=('r','r','b','b');worlds=[]
for first in range(4):
 if start[first]!='r':continue
 state=list(start);state[first]='b'
 for second in range(4):
  if state[second]!='b':continue
  final=state.copy();final[second]='g';worlds.append((len({first,second}),tuple(final)))
ok(99,{n for n,s in worlds}=={1,2} and all((s.count('r'),s.count('b'),s.count('g'))==(1,2,1) for n,s in worlds))
# 100: all complete injective matches, then check necessity of D.
worlds=[s for s in product('AB','AC','BCD') if len(set(s))==3]
ok(100,len(worlds)==5 and sum('D'in s for s in worlds)==3 and any('D'not in s for s in worlds))
print('PASS',len(checked),'finite checks:',','.join(map(str,checked)))
