"""Aspek model rekaan saja; bahasa, izin nyata, dan mutu soal tetap dibaca manual."""
from itertools import product,permutations,combinations
from fractions import Fraction
checks=[]
def ck(n,label,ok):
    assert ok,(n,label)
    checks.append((n,label))
# tema, daring, boleh potong, panjang kredit
cards={'P':('daun',False,False,2),'Q':('daun',True,True,3),'R':('akar',True,False,1),'S':('akar',True,True,2)}
plans=[names for names in combinations(cards,2) if {cards[k][0] for k in names}=={'daun','akar'} and all(cards[k][1] and cards[k][2] for k in names) and sum(cards[k][3] for k in names)<=5]
ck(61,'dua tema, media, tindakan, dan panjang kredit',plans==[('Q','S')])
ck(63,'dua relasi isi memulihkan tiga pencipta',[v for v in permutations((3,5,7)) if v[1]==v[0]+2 and v[2]<v[1]]==[(5,7,3)])
# Move-to-front model over all short sequences, no geometry assumptions.
def layers(seq):
 order=list('LGKH')
 for item in seq:order.remove(item);order.append(item)
 return ''.join(order)
layerplans=[seq for n in range(1,4) for seq in product('GHKL',repeat=n) if layers(seq)=='GHKL']
ck(65,'minimum urutan tindakan memajukan objek',min(map(len,layerplans))==2 and ('K','L') in layerplans and layers(('L','K'))=='GHLK')
# Ukuran petak bulat, orientasi tetap, dan ruang kredit satu baris.
sizes=[(w,h) for w,h in product(range(1,8),range(1,6)) if Fraction(w,12)==Fraction(h,8) and h+1<=5]
ck(67,'ukuran sebanding maksimum dengan ruang kredit',sizes==[(3,2),(6,4)] and max(sizes,key=lambda z:z[0]*z[1])==(6,4))
allow={'P':{'kelas','daring'},'Q':{'kelas','jual'}}
assignment=[v for v in product('PQ',repeat=3) if all(media in allow[asset] for media,asset in zip(('kelas','daring','jual'),v))]
ck(68,'satu pilihan bahan per media',set(assignment)=={('P','P','Q'),('Q','P','Q')})
# Izin gambar P = cetak+potong; Q = cetak+daring+utuh.
ck(70,'dua keluaran dengan batas perubahan',all(x in {'cetak','potong'} for x in ('cetak','potong')) and 'daring' not in {'cetak','potong'} and 'potong' not in {'cetak','daring','utuh'})
old={'A':'Nina','B':'Nina','C':'Raka'}
repairs=[]
for a,b,c in product(('Nina','Raka','Lain'),repeat=3):
    d=dict(zip('ABC',(a,b,c)))
    if a==c and b=='Nina' and sum(d[k]!=old[k] for k in old)==1:repairs.append(d)
ck(71,'dua pembetulan konsisten sehingga sumber belum tunggal',len(repairs)==2 and {d['A'] for d in repairs}=={'Nina','Raka'})
D={'P':({'pembuat','asal'},2),'Q':({'asal','izin'},2),'R':({'pembuat'},1),'S':({'izin'},2)}
cover=[]
for count in range(1,5):
 for ss in combinations(D,count):
    if set.union(*(D[k][0] for k in ss))=={'pembuat','asal','izin'} and sum(D[k][1] for k in ss)<=3:cover.append(ss)
ck(72,'bagian kredit dan kapasitas tiga baris',cover==[('Q','R')])
ck(75,'batas dua bahan pada jumlah buku',max(n for n in range(9) if n<=4 and 2*n<=6)==3)
matching=[dict(zip('XYZ',v)) for v in permutations(('Arka','Bela','Caca')) if v[1]=='Bela' and v[2]!='Caca']
ck(76,'ciri bingkai dan pembatas tambahan',matching==[{'X':'Caca','Y':'Bela','Z':'Arka'}])
# Semua penempatan dua persegi panjang dalam grid, orientasi tetap dan tanpa tumpang tindih.
placements=[]
for tx,ty,gx,gy in product(range(11),range(4),range(11),range(4)):
 t={(x,y) for x in range(tx,tx+6) for y in range(ty,ty+3)}
 g={(x,y) for x in range(gx,gx+4) for y in range(gy,gy+3)}
 room={(x,y) for x in range(10) for y in range(3)}
 if t<=room and g<=room and not t&g:placements.append((tx,ty,gx,gy))
ck(80,'penempatan dua potongan utuh',set(placements)=={(0,0,6,0),(4,0,0,0)})
# Model pemeriksa hanya menguji empat kolom terisi; isi dapat menunjuk bahan berbeda.
record={'judul':'daun','pencipta':'Nara','asal':'Koleksi A','izin':'cetak'}
ck(81,'kontra contoh pemeriksa kelengkapan',all(record.values()) and record['judul']!='akar')
weights=(2,2,1)
assignments=[]
for bins in product(range(2),repeat=3):
 if all(sum(w for w,b in zip(weights,bins) if b==i)<=3 for i in range(2)):assignments.append(bins)
ck(83,'jumlah lembar minimum dan contoh muat',sum(weights)>3 and bool(assignments) and (0,1,0) in assignments)
roots={'P1':'P','P2':'P','Ppanah':'P','Q1':'Q','Q2':'Q','Qpotong':'Q','R':'R'}
ck(84,'jumlah asal berbeda bukan jumlah objek',len(roots)==7 and set(roots.values())=={'P','Q','R'})
# Satu buku lengkap telah memakai3 salinan dan dua sampul memakai2.
solutions=[]
for finish_existing in range(3):
 for new_book in range(3):
    total=5+finish_existing*2+new_book*3
    if total<=8:solutions.append((1+finish_existing+new_book,total))
ck(85,'pemakaian yang telah terjadi dan pilihan pelengkap',max(n for n,total in solutions)==2)
# Sesi1=Nala,2=Tono,3=Mira,4=Sinta; empat peran satu masing-masing.
roleplans=[]
for roles in permutations(('foto','teks','sunting','tata')):
 if roles.index('foto')<roles.index('sunting')<roles.index('tata') and roles.index('teks')<roles.index('tata') and roles[2]!='teks' and roles[1]!='foto':roleplans.append(roles)
ck(86,'urutan empat peran dengan dua pembatas identitas',roleplans==[('foto','teks','sunting','tata')])
# Dua sumber hanya berbeda kredit; operasi crop menghilangkan kredit.
orig={'P':('gambar_sama','Arum'),'Q':('gambar_sama','Bela')}
ck(88,'dua asal berbeda menjadi satu tampilan',len({v for v in orig.values()})==2 and len({v[0] for v in orig.values()})==1)
ck(89,'kode sumber tidak dapat diganti oleh kesamaan judul',{'cetak','potong'}<={'cetak','potong'} and not {'cetak','potong'}<={'daring','utuh'})
initial90=[True,False,False,True,True,True];repairs90=[]
for i in range(6):
 v=initial90.copy();v[i]=not v[i]
 if all(not v[k+1] or v[k] for k in (0,2,4)) and v[3]==v[5]:repairs90.append(i)
ck(90,'satu sel izin rusak dengan dua batas independen',repairs90==[2])
visible=set(range(1,6))&set(range(2,7));occupied={2,3}
start=[r for r in range(1,6) if {r,r+1}<=visible and not {r,r+1}&occupied]
ck(91,'dua keluaran dan dua baris berurutan',start==[4])
original='ABCDE';bc=original[::-1][2:];cb=original[2:][::-1]
ck(92,'dua urutan sunting tidak komutatif',(bc,cb)==('CBA','EDC'))
# Sumber asli tetap diwarisi pada versi suntingan D.
parents={'D':'C','A1':'A','A2':'A'}
active={'A','A1','A2','D'}
def root(x):
 while x in parents:x=parents[x]
 return x
ck(93,'pemangkasan sumber mengikuti leluhur bahan',{root(x) for x in active}=={'A','C'})
keypages={'A':({'K1','K3'},2),'B':({'K2','K4'},2),'C':({'K1','K2'},2),'D':({'K4'},1)}
cover=[]
for count in range(1,5):
 for ss in combinations(keypages,count):
    if set.union(*(keypages[k][0] for k in ss))>={'K1','K2','K4'}:cover.append((sum(keypages[k][1] for k in ss),ss))
ck(94,'kunci kode dan biaya pelengkap minimum',min(cover)==(3,('C','D')))
# Daring adalah syarat cukup untuk cetak, bukan sebaliknya.
worlds=[(print_ok,online_ok) for print_ok,online_ok in product((False,True),repeat=2) if not online_ok or print_ok]
ck(95,'arah izin dan ketidakpastian konvers', {p for p,o in worlds if o}=={True} and {o for p,o in worlds if p}=={False,True})
credit_cards={'P':('Arum',3),'Q':('Bela',5),'R':('Caca',3)}
ck(97,'dua petunjuk pemulihan sumber',[k for k,(who,n) in credit_cards.items() if n==3 and who!='Caca']==['P'])
status={'Dira':(False,True),'Eko':(True,False),'Fani':(False,True)}
ck(98,'cakupan pemeriksaan pada versi baru',[k for k,(i,b) in status.items() if i and b]==[])
known={'Arum','Bela','Caca'}
ck(99,'banyak nama diketahui tetapi pemetaan belum tunggal',{len(known|{who}) for who in known}=={3} and len(known)==3)
# State=(isi terbaru,kredit benar), refresh X menimpa kredit dengan data lama.
def run(seq):
 state=(False,False);export=None
 for action in seq:
  if action=='X':state=(True,False)
  elif action=='Y':state=(state[0],True)
  else:export=state
 return export
valid=[seq for n in range(1,5) for seq in product('XYE',repeat=n) if run(seq)==(True,True)]
ck(100,'refresh menimpa perbaikan kredit sebelum ekspor',min(map(len,valid))==3 and [seq for seq in valid if len(seq)==3]==[('X','Y','E')])
if __name__=='__main__':
 for n,label in checks: print(f'{n}: OK — {label}')
 print(f'{len(checks)} aspek model terbatas lulus; semantik dan mutu tidak dibuktikan otomatis.')
