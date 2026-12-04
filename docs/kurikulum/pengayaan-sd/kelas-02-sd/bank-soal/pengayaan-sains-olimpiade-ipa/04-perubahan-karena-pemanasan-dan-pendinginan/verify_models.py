"""Pemeriksaan aspek angka/aturan tertentu; tidak menggantikan pembacaan soal."""
from itertools import product, permutations, combinations
checks=[]
def check(n,actual,expected):
    assert actual==expected,(n,actual,expected)
    checks.append(n)
# 63: perubahan massa es pada tiga interval yang masing-masing satu arah.
ice=[8,6,7,0]
check(63,(sum(max(a-b,0) for a,b in zip(ice,ice[1:])),sum(max(b-a,0) for a,b in zip(ice,ice[1:]))),(9,1))
# 68/89: hanya empat panah yang disediakan diagram.
graph={'es':['cair'],'cair':['es','uap'],'uap':['cair']}
def walks(start,n):
    paths=[[start]]
    for _ in range(n):paths=[p+[q] for p in paths for q in graph[p[-1]]]
    return paths
check(68,len([p for p in walks('cair',4) if p[-1]=='cair' and {'es','uap'}<=set(p)]),2)
# 71: dua urutan pemanasan, pendinginan segera jika alat bebas.
times={'P':(3,2),'Q':(2,3)}
ends={}
for order in permutations(times):
    heater=cooler=0
    for name in order:
        h,c=times[name];heater+=h;cooler=max(heater,cooler)+c
    ends[order]=cooler
check(71,ends,{('P','Q'):8,('Q','P'):7})
check(73,19-10-7,2)
check(75,[(p,5-p) for p in range(6) if 3*p+2*(5-p)==12],[(2,3)])
check(76,(8-3,8-4),(5,4))
# 79: interval (2,5] bertemu (4,6].
check(79,(max(2,4),min(5,6)),(4,5))
boxes={'P':(3,4),'Q':(4,5),'R':(2,2)}
check(82,[a+b for i,a in enumerate(boxes) for b in list(boxes)[i:] if boxes[a][0]+boxes[b][0]<=6 and boxes[a][1]+boxes[b][1]>=8],['PP'])
# 83: tepat satu dari dua laporan akhir salah; es tidak bertambah.
check(83,[(e,l) for e in range(11) for l in range(11) if e+l==10 and e<=6 and ((e!=8)+(l!=5))==1],[(5,5)])
check(89,{p[-1] for p in walks('es',2)} & {p[-1] for p in walks('uap',2)},{'es','uap'})
# 97: sisi perbandingan suhu dan lebar harus muncul, setiap sisi satu faktor beda.
trials={'P':('hangat','lebar'),'Q':('dingin','sempit'),'R':('hangat','sempit'),'S':('dingin','lebar')}
valid=[]
for n in range(1,5):
    for subset in combinations(trials,n):
        factors=set()
        for a,b in combinations(subset,2):
            dif=[i for i in range(2) if trials[a][i]!=trials[b][i]]
            if len(dif)==1:factors.add(dif[0])
        if factors=={0,1}:valid.append(subset)
check(97,min(map(len,valid)),3)
initial=5-4+3
remaining=[initial-wiped_initial for wiped_initial in range(4) if 3-wiped_initial<=4]
check(99,(initial,min(remaining),max(remaining)),(4,1,4))
# 100: waktu perempat satuan memperlihatkan ketiga letak R tanpa seri.
orders=set()
for p,q,r in product([x/4 for x in range(9,17)],[x/4 for x in range(21,29)],[x/4 for x in range(13,25)]):
    if len({p,q,r})==3:orders.add(''.join(k for k,v in sorted({'P':p,'Q':q,'R':r}.items(),key=lambda kv:kv[1])))
check(100,orders,{'RPQ','PRQ','PQR'})
print(f'{len(checks)}/{len(checks)} pemeriksaan aspek lulus:',','.join(map(str,checks)))
