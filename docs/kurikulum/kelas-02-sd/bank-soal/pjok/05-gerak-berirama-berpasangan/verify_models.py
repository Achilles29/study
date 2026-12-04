"""12 pemeriksaan terarah; keseluruhan100setdibaca terpisah."""
from itertools import product,permutations,combinations
checks=[]
def check(n,actual,expected):
    assert actual==expected,(n,actual,expected)
    checks.append(n)
a=list(range(1,30,3));b=list(range(2,30,4));first=min(set(a)&set(b))
check(61,(first,a.index(first)+1),(10,4))
a=list('LTDTLTDT');b=list('DTLTDTLT');scores=[]
for i,j in product(range(8),repeat=2):
    if a[i]=='T' or b[j]=='T':continue
    aa=a[:];bb=b[:];aa[i]=bb[j]='T'
    scores.append(sum(x==y=='T' for x,y in zip(aa,bb)))
check(63,(max(scores),scores.count(max(scores))),(5,4))
duration=[2]*4+[1]*4
start=[0]
for d in duration:start.append(start[-1]+d)
check(66,(start[5]-start[2],start[7]-start[3]),(5,5))
#68 Sela tetap3berbeda4; enumerasi pergeseran yang mungkin menyentuh0..8.
check(68,[d for d in range(-6,7) if (3+d,6+d)==(2,6)],[])
check(73,min(3+sum(t=='K' for t in p[:-1]) for p in set(permutations('KKL'))),4)
blocks={'P':'TDT','Q':'DTDDT'}
check(78,[(x+y,(blocks[x]+blocks[y]).count('T')) for x,y in permutations(blocks) if 'TT' not in blocks[x]+blocks[y]],[('PQ',4)])
values={'T':1,'L':2,'D':3};valid=[]
for p in permutations(values):
    cursor=1
    for t in p:
        if t=='T' and cursor==3:valid.append(p)
        cursor+=values[t]
check(83,valid,[('L','T','D')])
patterns=['TDLD','TLDD','DTLD']
check(86,[i+1 for i in range(4) if len({p[i] for p in patterns})==3],[2])
possible=[p for p in product('TD',repeat=7) if p[0]==p[-1]=='D' and 'TT' not in ''.join(p)]
check(89,max(p.count('T') for p in possible),3)
a={1,2,5,6};b={3,4,5,6}
check(91,sum(((t in a)+(t in b))!=1 for t in range(1,9)),4)
windows=[frozenset((i,i+1)) for i in range(1,6)]
check(96,len([p for p in combinations(windows,2) if {2,3,5}<=set.union(*(set(w) for w in p))]),2)
valid=[]
for p in permutations('KLTD'):
    if ''.join(p).find('TD')<0:continue
    pos=1;ok=True
    for t in p:
        pos+={'K':1,'L':-1,'T':0,'D':0}[t]
        if not 0<=pos<=2:ok=False
    if ok:valid.append(p)
check(100,len(valid),6)
assert len(checks)==12
print('PASS12pemeriksaanterarah:',','.join(map(str,checks)))
print('Batas: model berhingga tidak mengaudit bahasa, keamanan, atau semua pengecoh;100set/400opsidibaca manual.')
