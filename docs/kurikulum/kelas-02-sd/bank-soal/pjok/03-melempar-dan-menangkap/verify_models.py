"""Pemeriksaan terarah model rekaan, bukan sertifikat semantik semua soal.
Empat sulit 64/68/75/86 dibaca manual; CSV 100 set dibaca terpisah.
"""
from itertools import product,permutations,combinations
from collections import deque
checks=[]
def check(n,actual,expected):
    assert actual==expected,(n,actual,expected)
    checks.append(n)
def walk(start,edges,depth,condition):
    q=deque([(start,())])
    while q:
        state,path=q.popleft()
        if condition(state,path):return len(path)
        if len(path)<depth:
            for nxt in edges(state):q.append((nxt,path+(nxt,)))
    return None
#61 Pengirim harus benar-benar memegang bola sebelum tiap kiriman.
valid=[]
for bits in product((0,1),repeat=3):
    holder='A';ok=True
    for (sender,receiver),success in zip([('A','B'),('B','C'),('B','A')],bits):
        if holder!=sender:ok=False;break
        if success:holder=receiver
    if ok and holder=='A':valid.append(bits)
check(61,valid,[(1,0,1)])
values={'P':1,'Q':2,'R':3,'S':0}
x=[p for p in product(values,repeat=3) if p.count('S')==1 and sum(values[t] for t in p)==5]
check(62,(len(x),set(tuple(sorted(p)) for p in x)),(6,{('Q','R','S')}))
adj={'A':'BC','B':'AD','C':'D','D':'A'}
check(63,walk(('A',frozenset()),lambda z:[(t,z[1]|{t}) for t in adj[z[0]]],8,lambda z,p:z[0]=='A' and set('BCD')<=z[1]),5)
#65 Intervallepas-terima setengah terbuka; bola tiba saat2 boleh dipakai ulang.
flights=[(0,2),(1,3),(2,4)]
check(65,max(sum(s<=t<e for s,e in flights) for t in range(5)),2)
rules={'P':lambda b:b==0,'Q':lambda b:b<=1,'R':lambda b:b==1}
remaining=[f for f in rules.values() if f(1) and not f(2)]
check(66,[b for b in range(4) if len({f(b) for f in remaining})>1],[0])
check(67,[(3+t,3+2) for t in (3,0)],[(6,5),(3,5)])
seq=[('A','B'),('B','C'),('A','C'),('C','B'),('B','A')]
possible=[]
for initial in product(range(4),repeat=3):
    stock=dict(zip('ABC',initial));ok=True
    for s,t in seq:
        if stock[s]==0:ok=False;break
        stock[s]-=1;stock[t]+=1
    if ok:possible.append(initial)
check(69,min((sum(t),t) for t in possible),(2,(2,0,0)))
hand='kanan';feet=[]
for success in (1,0,1,1):
    feet.append('kiri' if hand=='kanan' else 'kanan')
    if success:hand='kiri' if hand=='kanan' else 'kanan'
check(70,(feet,hand),(['kiri','kanan','kanan','kiri'],'kiri'))
#71 Hanya AB dan CD dapat satu ronde; AD/CB saling silang.
compatible={frozenset(('AB','CD'))}
partitions=[]
for rounds in product(range(4),repeat=4):
    groups=[[e for e,r in zip(('AB','AD','CB','CD'),rounds) if r==i] for i in set(rounds)]
    if all(len(g)<=1 or frozenset(g) in compatible for g in groups):partitions.append(len(groups))
check(71,min(partitions),3)
check(72,[(s,s+2+1+2) for s in (1,3,5) if 4<=s+2<=6],[(3,8)])
check(73,min(t for t in range(4) if 3+t>1+3),2)
check(74,[a for a in range(4) if all(3+a>b+c for b,c in product(range(4),repeat=2))],[])
all_edges=set(permutations('ABC',2))
route='ABCACBA'
check(76,(len(route)-1,set(zip(route,route[1:])),route[-1]),(6,all_edges,'A'))
check(77,(next(n for n in range(1,8) if 3*n>=7),[b-a for a,b in zip([0,2,5],[2,5,7])]),(3,[2,3,2]))
ends=set()
for order in set(permutations((1,1,-1,-1))):
    pos=1
    for step in order:pos=max(1,pos+step)
    ends.add(pos)
check(78,ends,{1,2,3})
base=['Q','R','S','R'];scores=[]
for i in range(3):
    p=base[:];p[i],p[i+1]=p[i+1],p[i]
    scores.append(sum(values[t] for t in p)+sum(values[a]>0 and values[b]>0 for a,b in zip(p,p[1:])))
check(79,max(scores),10)
a,b=2,1;a+=1;a-=1;b+=1;b+=2
check(80,(a,b,a+b),(2,4,6))
arrivals=[2]
for _ in range(2):arrivals.append(arrivals[-1]+2)
check(81,arrivals,[2,4,6])
check(82,[(h,6-h) for h in range(7) if 2*h-(6-h)==6],[(4,2)])
check(83,[back for back in range(5) if 4+back-(4-back)==2],[1])
raw=[1,2,3,3];corrected=[]
for old in product((0,1),repeat=4):
    if sum(old)==3 and sum(x*y for x,y in zip(raw,old))==6:
        now=list(old);now[0]=0;now[old.index(0)]=1
        corrected.append(sum(x*y for x,y in zip(raw,now)))
check(84,set(corrected),{8})
check(85,(5,6-5,8-6),(5,1,2))
def shift_boxes(s):
    for a,b in ((0,1),(1,0),(1,2),(2,1)):
        if s[a]:
            z=list(s);z[a]-=1;z[b]+=1;yield tuple(z)
check(87,walk((3,1,0),shift_boxes,6,lambda z,p:z==(1,1,2)),4)
clips={'P':(3,set('ABC')),'Q':(2,set('AC')),'R':(2,set('BD')),'S':(3,set('D'))}
complete=[]
for n in range(1,5):
    for names in combinations(clips,n):
        if set.union(*(clips[t][1] for t in names))==set('ABCD'):complete.append((sum(clips[t][0] for t in names),names))
check(88,min(complete),(4,('Q','R')))
check(89,[p.count(3) for p in product((1,3),repeat=3) if 5<sum(p)<9 and set(p)=={1,3}],[2,2,2])
check(90,list(zip('ABCABC','BCABCA'))[4],('B','C'))
paths=[]
for n in (2,3):
    for steps in product((1,2),repeat=n):
        pos=1;path=[pos]
        for step in steps:pos+=step;path.append(pos)
        if pos==5 and 3 in path:paths.append(path)
check(91,len(paths),3)
check(92,[(x,y) for x,y in permutations('AB') if x!='A'],[('B','A')])
valid=[b for b in product((0,1),repeat=5) if sum(b)==3 and b[0]==b[1] and b[-1]==0]
check(93,{b[:2] for b in valid},{(1,1)})
check(94,[p for p in product('AB',repeat=3) if sum(1 if t=='A' else 2 for t in p)==5 and 'BB' not in ''.join(p)],[('B','A','B')])
cards={'P':('small','near'),'Q':('medium','near'),'R':('small','far'),'S':('medium','far')}
check(95,{t for t in ('R','S') if any(cards[t][0]==cards[x][0] and cards[t][1]!=cards[x][1] for x in ('P','Q'))},{'R','S'})
check(96,[(r,s,t) for r,s,t in product(range(10),repeat=3) if r+s+t==9 and r==s+1 and t==s-1],[(4,3,2)])
#97 Trois groupes: affectations et heures de début entières, voies indépendantes.
ends=[]
for use in product('PQ',repeat=3):
    free={'P':1,'Q':3};done=[]
    for lane in use:
        end=free[lane]+2;done.append(end);free[lane]=end+1
    ends.append(max(done))
check(97,min(ends),6)
check(98,[tuple(i+1 for i,v in enumerate(b) if v) for b in product((0,1),repeat=4) if sum(b)==2 and b[0]+b[1]==1 and b[1]+b[2]==1 and b[0]!=b[3]],[(2,4),(1,3)])
check(99,{p.count(2) for p in product((0,1,2),repeat=4) if sum(p)==5 and p.count(0)==1},{2})
legal=[]
for p in set(permutations('AABC')):
    pos=1;ok=True
    for t in p:
        pos+= {'A':1,'B':-1,'C':0}[t]
        if not 0<=pos<=2:ok=False
    if ok and pos==2:legal.append(p)
check(100,len(legal),8)
assert len(checks)==36 and len(set(checks))==36
print('PASS',len(checks),'model terarah pada',','.join(map(str,checks)))
print('Batas: 64/68/75/86 manual; model bukan validasi bahasa atau keamanan.')
