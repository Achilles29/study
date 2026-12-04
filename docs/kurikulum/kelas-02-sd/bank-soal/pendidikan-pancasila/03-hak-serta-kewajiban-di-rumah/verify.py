"""Aspek hitungan/kemungkinan yang terbatas; hak dan makna tetap dikurasi manual."""
from itertools import combinations,permutations,product
checks=[]
def check(n,a,b):
    assert a==b,(n,a,b)
    checks.append(n)
# 61 D sebelum/sesudah A sama-sama mungkin, bahkan bila A mendahului tanggapan B.
orders=[p for p in permutations('ABCD')if p.index('A')<p.index('B')]
check(61,{p.index('D')<p.index('A')for p in orders},{True,False})
# 62 dua suara tidak serentak, dua kebutuhan utuh tepat tujuh menit.
check(62,(4+3,3<4),(7,True))
# 63 semua pembagian1/2 dengan jumlah4, tepat satu catatan benar.
valid=[]
for a,b,c in product((1,2),repeat=3):
 if a+b+c==4 and sum([a==2,c==1,a==1])==1:valid.append((a,b,c))
check(63,valid,[(1,1,2)])
# 66 anak berurutan; adult mengambil satu tugas, kedua alur boleh bersamaan.
tasks={'buku':2,'kain':4,'serbet':3}
check(66,[k for k,v in tasks.items()if max(v,sum(tasks.values())-v)<=5],['kain'])
# 68 dua penempatan bahan, hanya satu memenuhi kemampuan kedua anak.
ability={'kakak':{'P','Q'},'adik':{'Q'}}
check(68,[p for p in permutations('PQ')if all(t in ability[n]for n,t in zip(ability,p))],[('P','Q')])
# 69 jaminan tempat tanpa menghitung izin pribadi yang belum ada.
check(69,(2<3,2+1==3),(True,True))
# 71 enumerasi dua himpunan tiga dari lima anak.
sets=list(map(set,combinations(range(5),3)))
check(71,{len(a&b)for a in sets for b in sets},{1,2,3})
# 72 enam susunan dua giliran tiap anak; pengelompokan menekan perpindahan.
turns=set(permutations('RRDD'))
costs={t:6+sum(t[i]!=t[i-1]for i in range(1,4))for t in turns}
check(72,{(v,t)for t,v in costs.items()if v==min(costs.values())},{(7,tuple('RRDD')),(7,tuple('DDRR'))})
check(72,(costs[tuple('RDRD')],costs[tuple('DRRD')]),(9,8))
# 73 izin bergantung penerima, identitas, dan cara menunjukkan.
options=[('Kakek','anon','show'),('group','anon','send'),('Kakek','name','show'),('group','name','send')]
check(73,[i for i,x in enumerate(options)if x==('Kakek','anon','show')],[0])
# 76 tidak ada buku yang memenuhi tempat dan tenggat sekaligus.
books={'A':('ownerhouse',17*60),'B':('neighbor',16*60+30)}
check(76,[k for k,(loc,end)in books.items()if loc=='neighbor'and end>=16*60+40],[])
# 78 waktu latihan Rani2–4 ditumpangkan pada bimbingan Danu2–5.
rani_end=2+2;danu_end=2+3
check(78,(max(rani_end,danu_end)+1,rani_end<=danu_end),(6,True))
# 80 hitung bagian anak setelah pembagian yang benar-benar tersedia.
check(80,[k for k,t in [('P',8),('Q',12//2),('R',11)]if t<=10],['P','Q'])
# 82 urutan dengan biaya perpindahan berbeda.
check(82,(3+1+4,4+2+3),(8,9))
# 83 akses, tidak mengganggu tidur, dan kesiapan yang dapat disiapkan.
check(83,[p for p,access,quiet,ready in [('P',1,0,1),('Q',0,1,1),('R',1,1,1)]if access and quiet and ready],['R'])
# 86 tiga bahan layak, tidak memerlukan tambahan baru.
check(86,max(0,3-(2+1)),0)
# 87 tiga kelompok buku berbeda; satu telah ada sebelum kegiatan.
check(87,(4+3+1,4+3),(8,7))
# 90 pilih dua tugas utuh tanpa mengurangi waktu lain.
durations={'A':3,'B':4,'C':5}
check(90,[c for c in combinations(durations,2)if sum(durations[k]for k in c)<=8],[('A','B'),('A','C')])
# 92 dua bagian serentak, dibanding jadwal sendiri.
check(92,(15*60+55+8//2,15*60+55+8),(15*60+59,16*60+3))
# 94 empat penempatan memenuhi kebutuhan; Damar2 masih menyisakan dua bagi Nala.
plans=[(n,d)for n in(1,3)for d in(1,2,3)if n!=d]
check(94,(len(plans),[(n,d)for n,d in plans if d==2]),(4,[(1,2),(3,2)]))
# 95 awal berbeda tidak cukup: dapat beririsan maupun tidak.
check(95,({*range(0,5)}&{*range(3,6)}!=set(), {*range(0,2)}&{*range(3,6)}==set()),(True,True))
# 96 dua pekerjaan yang tidak memerlukan akses pribadi.
allowed={'A','C'}
check(96,[c for c in combinations('ABC',2)if set(c)<=allowed],[('A','C')])
print(str(len(set(checks)))+' aspek soal lulus: '+','.join(map(str,sorted(set(checks)))))
