"""Aspek terhingga yang melengkapi pembacaan manual; bukan pengukuran kesulitan."""
from itertools import product, combinations
checks=[]
def check(n,a,b):
    assert a==b,(n,a,b)
    checks.append(n)
# 63 tenggat mencakup tiga tahap berurutan.
check(63,54+4+2+1,61)
# 64 banyak benda belum kembali, bukan banyak nama pada satu tulisan.
check(64,min(r for r in range(3) if 2-r+2<=2),2)
# 66 satu sudah dibersihkan, satu belum diketahui, alat tidak dipakai bukan pemakai.
check(66,{1+q for q in (0,1)},{1,2})
# 68 cakupan kosong/bersih/nama; pekerjaan utuh dan berurutan.
jobs={'P':({'empty','clean'},3),'Q':({'empty','name'},2),'R':({'clean'},1),'S':({'name'},1)}
feasible=[]
for count in range(1,5):
 for seq in combinations(jobs,count):
  covered=set().union(*(jobs[k][0]for k in seq))
  if covered=={'empty','clean','name'}:feasible.append((sum(jobs[k][1]for k in seq),seq))
check(68,min(feasible),(3,('Q','R')))
# 69 kurangi selisih jam yang lebih cepat.
check(69,(17*60+2-5,17*60-(17*60+2-5)),(16*60+57,3))
# 71 pengecualian baki hanya selama basah.
state={'Tono':('wet','tray'),'Lila':('dry','tray'),'Uli':('dry','rack')}
check(71,[k for k,(dry,loc)in state.items()if dry=='dry'and loc!='rack'],['Lila'])
# 72 satu pindah baki memperbaiki dua syarat; aksi tunggal terpisah tidak.
check(72,[len(x)for x in [{'food','sound'},{'sound'},{'food'}]],[2,1,1])
# 73 foto mengandung satu identitas yang berulang.
check(73,({'A','B'}|{'B','C'},set('ABCD')-({'A','B'}|{'B','C'})),(set('ABC'),{'D'}))
# 75 pinjaman harian tidak berkurang oleh pengembalian.
today={'Seno':1,'Ria':2}
check(75,[k for k,v in today.items()if v+1<=2],['Seno'])
# 77 proses cuci dan hasil pemeriksaan harus bersamaan.
check(77,[k for k,wash,passcheck in [('A',1,0),('B',1,1),('C',0,0)]if wash and passcheck],['B'])
# 78 pot keempat belum diketahui; dua kebutuhan telah pasti.
check(78,{2+s for s in (0,1)},{2,3})
# 79 dua putaran dan satu pergantian, tidak ada reset terakhir.
check(79,(2+1+2,6-(2+1+2)),(5,1))
# 82 tepat satu alat melanggar, A sesuai, C tidak bertutup.
check(82,[used for used in (False,True) if 0+int(used)+1==1],[False])
# 83 pohon pertanyaan menjamin identitas di tiga dunia.
paths={k: [('P',k=='P')]+([]if k=='P'else[('Q',k=='Q')]) for k in 'PQR'}
check(83,(len({tuple(v)for v in paths.values()}),max(map(len,paths.values()))),(3,2))
# 84 bukti total lima dan dua warna belum memastikan tiga merah/dua biru.
worlds=[(r,5-r)for r in range(6)if 0<r<5]
check(84,((4,1)in worlds,(4,1)==(3,2)),(True,False))
# 86 dua pekerjaan serentak lalu pemeriksaan terakhir.
check(86,max(2,3)+1,4)
# 87 klasifikasi tiga kasus yang diterima dan kewajiban gelas bekas.
cases=[('used','tray'),('unused','cupboard'),('unused','tray')]
rules=[lambda used,loc:loc=='tray', lambda used,loc: (loc=='tray'if used=='used'else loc in {'tray','cupboard'}),lambda used,loc:loc==('tray'if used=='used'else'cupboard'),lambda used,loc:loc==('table'if used=='used'else'tray')]
check(87,[i for i,f in enumerate(rules)if all(f(*c)for c in cases)],[1])
# 88 ATAU benar, DAN salah hanya pada satu dari empat opsi keadaan.
profiles=[(1,0),(1,1),(0,0),(1,1)]
check(88,[i for i,(b,p)in enumerate(profiles)if (b or p)and not(b and p)],[0])
# 89 jumlah syarat per hari, bukan penghapusan sejarah.
check(89,[sum(s)for s in[(1,0),(0,1),(1,1)]],[1,1,2])
# 91 dua pasti kembali, satu belum, dua tidak diketahui.
check(91,{2+a+b for a,b in product((0,1),repeat=2)},{2,3,4})
# 92 hanya sumber yang melihat diketahui; permintaan meneruskan belum terlaksana.
check(92,set(['Adit','Rena','Niko','Lala'])-{'Adit','Rena'},{'Niko','Lala'})
# 94 pinjaman kedua dan rencana bukan pengembalian aktual.
check(94,(15*60+50<16*60,15*60+55>15*60+50),(True,True))
# 95 dua durasi independen memerlukan tiga batas; hanya mulai/akhir total tak memisahkan.
check(95,{(search,use)for search,use in product(range(9),repeat=2)if search+use==8}.__len__(),9)
# 98 dua syarat harus sekaligus: digunakan dan belum ada pengingat langsung.
check(98,[name for name,used,direct in [('pagi',0,0),('siang',1,1),('sore',1,0)]if used and not direct],['sore'])
# 99 cakupan dua fakta untuk dua orang; minimum dua berkas.
proof={'P':{'Nr','Rr'},'Q':{'Nc'},'R':{'Rr','Rc'},'S':{'Nr','Nc'}}
goal={'Nr','Nc','Rr','Rc'}
valid=[]
for n in range(1,5):
 for c in combinations(proof,n):
  if set().union(*(proof[k]for k in c))==goal:valid.append(c)
check(99,[c for c in valid if len(c)==min(map(len,valid))],[('R','S')])
# 100 status terbaru: pengeluaran ulang membatalkan posisi balok awal.
blocks,folded=True,False
blocks=False
folded=True
check(100,(blocks,folded),(False,True))
print(str(len(set(checks)))+' aspek soal lulus: '+','.join(map(str,sorted(set(checks)))))
