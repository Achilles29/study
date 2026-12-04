"""Sebelas pemeriksaan terarah; bukan bukti semantik atas seluruh100soal."""
from itertools import product,permutations,combinations
from collections import deque
checks=[]
def check(n,value,want):
    assert value==want,(n,value,want)
    checks.append(n)
check(65,max(x+y for x,y in product(range(5),repeat=2) if 2*x+y<=4 and x+2*y<=4),2)
plans=[p for p in permutations('PQRS',2) if not set('PQ')<=set(p) and ('S' not in p or 'R' in p)]
check(67,len(plans),6)
#73 Peran baca/susun/periksa = b/s/p; tiap orang satu peran berbeda.
check(73,[p for p in permutations('bsp') if p[0]!='b' and p[1]!='p' and p[2] in 'bp'],[('s','b','p'),('p','s','b')])
check(74,[p for p in combinations('ABCD',2) if p not in [('A','B'),('C','D')] and set(p)&set('AC')],[('A','C'),('A','D'),('B','C')])
#79 Pengetahuan dibagikan serentak: gunakan keadaan sebelum ronde.
matchings=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
def exchange(state,pairs):
    nxt=list(state)
    for a,b in pairs:nxt[a]=nxt[b]=state[a]|state[b]
    return tuple(nxt)
start=tuple(frozenset({i}) for i in range(4));goal=frozenset(range(4))
states={start};earliest=None
for rounds in range(3):
    if any(all(k==goal for k in s) for s in states):earliest=rounds;break
    states={exchange(s,m) for s in states for m in matchings}
check(79,earliest,2)
#82 P ditutup pada [4,6), tak boleh tumpang tindih.
arrivals=[]
for start_at in range(2,11):
    if start_at+3<=4 or start_at>=6:arrivals.append(start_at+3)
    arrivals.append(start_at+5)
check(82,min(arrivals),7)
check(85,max(x+y for x,y in product(range(1,6),repeat=2) if 3*x+2*y<=8),3)
check(89,[(a,b,c) for a,b,c in product(range(9),repeat=3) if a+b+c==8 and a<b and a<c and sum((a+b==5,b+c==5,a+c==4))==2],[(1,4,3)])
#91 Enumerasi tempat awal dan tepat satu laporan salah.
check(91,[('ABCD'[(s+4)%4]) for s in range(4) if sum(('ABCD'[(s+1)%4]=='A','ABCD'[(s+3)%4]=='C','ABCD'[(s+4)%4]=='A'))==2],['D'])
#98 Seluruh ruang keadaan kecil ditelusuri hingga tidak ada keadaan baru.
start=('P','_','Q');queue=deque([start]);seen={start}
while queue:
    z=queue.popleft();empty=z.index('_')
    for other in (empty-1,empty+1):
        if 0<=other<3:
            nxt=list(z);nxt[empty],nxt[other]=nxt[other],nxt[empty];nxt=tuple(nxt)
            if nxt not in seen:seen.add(nxt);queue.append(nxt)
check(98,('Q','_','P') in seen,False)
#100 Enam kunjungan, dua pos per ronde, P hanya ronde1/2.
required={(g,p) for g in 'PQR' for p in 'AB'}
round_choices=list(permutations('PQR',2))
possible=[]
for schedule in product(round_choices,repeat=3):
    if 'P' in schedule[2]:continue
    visits=[(g,pos) for pair in schedule for g,pos in zip(pair,'AB')]
    if set(visits)==required and len(set(visits))==6:possible.append(schedule)
check(100,(6//2,bool(possible),('P','Q') in round_choices),(3,True,True))
assert len(checks)==11
print('PASS 11 pemeriksaan terarah:',','.join(map(str,checks)))
print('Seluruh100set/400opsi dibaca terpisah; model tidak mengaudit bahasa, keamanan, atau semua pengecoh.')
