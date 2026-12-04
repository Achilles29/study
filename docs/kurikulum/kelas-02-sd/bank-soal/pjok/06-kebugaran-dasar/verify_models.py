"""12pemeriksaan terarah. Pembacaan100set/400opsi dilakukan terpisah."""
from itertools import product,combinations,permutations,combinations_with_replacement
checks=[]
def check(n,actual,want):
    assert actual==want,(n,actual,want)
    checks.append(n)
a='GGGJJGGG';b='GGJGGJGG'
check(63,min(sum(x!=y for x,y in zip(a,p)) for p in product('GJ',repeat=8) if p.count('G')==6 and p[3]==p[4]=='G'),4)
sets=list(map(set,combinations(range(6),4)));both=[]
for x in sets:
    for yy in combinations(range(6),3):
        y=set(yy)
        if len(set(range(6))-(x|y))==1:both.append(len(x&y))
check(64,set(both),{2})
#66 KdanU tidak boleh keduanya kosong pada setiap percobaan.
counts=[]
for trials in product(((1,0),(0,1),(1,1)),repeat=5):
    k=sum(z[0] for z in trials);u=sum(z[1] for z in trials)
    if k==3 and 2*k+u==9:counts.append(sum(x and y for x,y in trials))
check(66,set(counts),{1})
valid=[p for p in combinations(range(8),4) if sum(a[i]=='G' for i in p)==3 and sum(b[i]=='G' for i in p)==3]
check(74,len(valid),24)
check(79,[(p,q,r) for p,q,r in product(range(14),repeat=3) if p+q+r==13 and r<q and sum((p==3,q==4,r==5))==2],[])
values={'P':2,'Q':3,'R':4}
check(81,['–'.join(p) for p in permutations(values,2) if sum(values[t] for t in p)<=6 and p[-1]!='P'],['P–Q','P–R'])
clips={'P':(3,set('KA')),'Q':(2,set('AC')),'R':(3,set('KT')),'S':(1,set('CT'))}
check(83,[p for p in combinations(clips,2) if clips[p[0]][0]+clips[p[1]][0]<=4 and clips[p[0]][1]|clips[p[1]][1]==set('KACT')],[('P','S')])
#88 Waktu setengah terbuka, pengembalian boleh dipakai pada batas5.
flights=[(0,3,3),(2,5,2),(5,7,4)]
check(88,max(sum(n for s,e,n in flights if s<=t<e) for t in range(8)),5)
check(92,len([p for p in permutations('PQR') if p[0]!='Q' and p[1]!='P']),3)
valid=[]
for draws in range(1,8):
    possibilities=[(r,draws-r) for r in range(5) if 0<=draws-r<=3]
    if all(r>=3 and blue>=2 for r,blue in possibilities):valid.append(draws)
check(95,min(valid),6)
check(96,len([p for p in permutations('ABCD') if ''.join(p).find('AB')>=0 and p[0]!='C']),4)
#90 Periksa semua pasangan kartu, termasuk pengulangan.
cards={'P':(2,1),'Q':(1,2),'R':(2,2)}
check(90,[p for p in combinations_with_replacement('PQR',2) if tuple(cards[p[0]][i]+cards[p[1]][i] for i in range(2))==(4,4)],[('R','R')])
assert len(checks)==12
print('PASS12pemeriksaanterarah:',','.join(map(str,checks)))
print('Model bukan pemeriksaan semua bahasa,keamanan,atau pilihan;100set/400opsidibaca manual.')
