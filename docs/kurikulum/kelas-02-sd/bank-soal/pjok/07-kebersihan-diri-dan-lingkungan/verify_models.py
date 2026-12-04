"""12 pemeriksaan terarah. Seluruh100set/400opsi dibaca terpisah."""
from itertools import product,combinations,permutations
from collections import deque
checks=[]
def check(n,value,want):
    assert value==want,(n,value,want)
    checks.append(n)
def shortest(start,goal,neighbors):
    q=deque([(start,0)]);seen={start}
    while q:
        z,d=q.popleft()
        if z==goal:return d
        for nxt in neighbors(z):
            if nxt not in seen:seen.add(nxt);q.append((nxt,d+1))
    return None
def adj(z):
    for i in range(len(z)-1):
        a=list(z);a[i],a[i+1]=a[i+1],a[i];yield tuple(a)
check(63,shortest(tuple('ADCBE'),tuple('ABCDE'),adj),3)
both=[]
for a in combinations(range(6),4):
    for b in combinations(range(6),5):both.append(len(set(a)&set(b)))
check(64,(min(both),max(both)),(3,4))
check(66,[p for p in permutations('ABC') if p[1]=='A' and all(x!=y for x,y in zip(p,'ABC'))],[('C','A','B')])
resources={'P':(2,1),'Q':(3,1),'R':(4,3)}
check(71,[p for p in combinations(resources,2) if sum(resources[t][0] for t in p)<=6 and sum(resources[t][1] for t in p)<=3],[('P','Q')])
check(75,[p for p in permutations('ABC') if p.index('A')<p.index('B') and p[-1]!='C'],[('A','C','B'),('C','A','B')])
counts=[]
for a in combinations(range(8),6):
    for b in combinations(range(8),5):
        if len(set(a)|set(b))==6:counts.append(len(set(a)&set(b)))
check(80,set(counts),{5})
colors='PPPPQQQRR';guaranteed=[]
for n in range(1,10):
    if all(len({colors[i] for i in chosen})==3 for chosen in combinations(range(9),n)):guaranteed.append(n)
check(82,min(guaranteed),8)
states={'A':(True,False),'B':(True,True),'C':(False,True),'D':(False,False)}
old={x for x,(clean,dry) in states.items() if clean or dry};new={x for x,(clean,dry) in states.items() if clean and dry}
check(85,old-new,{'A','C'})
#92 Tiga kemungkinan satu pasangan tertukar memberi tiga isi berbeda padaP.
observations={}
for pair in combinations(range(3),2):
    z=list('PQR');i,j=pair;z[i],z[j]=z[j],z[i];observations[pair]=z[0]
check(92,len(set(observations.values())),3)
onlysoap=[]
for soap in combinations(range(8),6):
    for rinse in combinations(range(8),4):
        if len(set(soap)|set(rinse))==6:onlysoap.append(len(set(soap)-set(rinse)))
check(95,set(onlysoap),{2})
check(96,[(p,q) for p,q in product(range(4),range(5)) if 3*p+2*q==8],[(0,4),(2,1)])
def move(z):
    empty=z.index('_')
    for i,v in enumerate(z):
        if i!=empty:
            a=list(z);a[empty],a[i]=a[i],a[empty];yield tuple(a)
check(100,shortest(('M','R','K','_'),('K','M','R','_'),move),4)
assert len(checks)==12
print('PASS 12 pemeriksaan terarah:',','.join(map(str,checks)))
print('Batas: model bukan pemeriksaan bahasa, keamanan, atau semua pengecoh.100set/400opsi dibaca manual.')
