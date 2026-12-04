"""Aspek terbatas data dan model gerak, bukan pembuktian fisika/semantik/tingkat soal."""
from itertools import product,permutations,combinations
from fractions import Fraction as F
checks=[]
def ck(n,label,ok):
 assert ok,(n,label)
 checks.append((n,label))
# Keadaan: massa, kategori dorongan, alas. Pembanding satu faktor saja.
trials={'P':('ringan','pelan','halus'),'Q':('ringan','kuat','halus'),'R':('berat','pelan','halus'),'S':('berat','kuat','kasar')}
changes=lambda a,b:sum(x!=y for x,y in zip(a,b))
ck(61,'uji tambahan dan pembanding tunggal',changes(trials['P'],trials['Q'])==1 and changes(trials['R'],trials['S'])==2 and changes(trials['R'],('berat','kuat','halus'))==1)
ck(62,'pembandingan memasukkan dan mengeluarkan waktu diam',(F(6,3)<F(6,2)) and (F(6,3-2)>F(6,2)))
dists={sum(abs(a-b) for a,b in zip((2,8),ends)) for ends in permutations((4,6))}
ck(63,'dua pencocokan identitas',dists=={4,8})
steps={k:[b-a for a,b in zip(v,v[1:])] for k,v in {'P':[0,2,6],'Q':[0,4,6],'R':[0,3,6]}.items()}
ck(64,'kecepatan rata-rata bagian dan keseluruhan',steps=={'P':[2,4],'Q':[4,2],'R':[3,3]} and {sum(v) for v in steps.values()}=={6})
missing=[(x,y) for x,y in product(range(5,10),repeat=2) if x+y==12]
comparisons={(15+x>14+y)-(15+x<14+y) for x,y in missing}
ck(65,'dua angka hilang terikat dan hubungan perbandingan',missing==[(5,7),(6,6),(7,5)] and comparisons=={-1,1} and 15+14+12==41)
turns=[x for x in range(8,20) if abs(x-2)+abs(7-x)==9]
ck(66,'sekali balik dan total jarak',turns==[9])
ck(67,'kamera bergeser dengan acuan tetap',(4-5)-(2-8)==5)
rot=[s for s in product((-1,1),repeat=4) if sum(s)%4==0]
ck(68,'empat seperempat putaran',len(rot)==8)
ck(69,'dua skala gambar dengan asal tetap',(3*2-4,4*2-7)==(2,1))
ck(70,'koreksi dua jam dan lama gerak',(6-2,5+1,10-2)==(4,6,8) and (10-2)-(6-2)==4)
# 71/72/75: pembacaan gaya dan jenis interaksi harus manual.
soft=[2,6];strong=[5,8]
ck(73,'dua selisih durasi dan pembanding silang',(soft[1]-soft[0],strong[1]-strong[0])==(4,3) and strong[0]<soft[1])
triples=[(a,b,c) for a,b,c in product(range(1,15),repeat=3) if a+b+c==14 and b==a+2 and c==2*a]
ck(74,'pemulihan tiga bagian',triples==[(3,5,6)])
cycle=('L','C','R','C');phases=[x for x in range(4) if cycle[x]=='C' and cycle[(x+2)%4]=='C']
ck(76,'waktu foto membedakan fase',phases==[1,3] and len({cycle[(x+1)%4] for x in phases})==2 and all(len({cycle[(x+t)%4] for x in phases})==1 for t in (2,4,6)))
turnpairs=[(a,b) for a in range(3,15) for b in range(0,a) if b<8 and (a-2)+(a-b)+(8-b)==10]
ck(77,'dua titik balik berjarak tetap tetapi tidak tunggal',len(turnpairs)>1 and {a-b for a,b in turnpairs}=={2} and (5,3) in turnpairs and (7,5) in turnpairs)
ck(78,'gabungan catatan penglihatan dan bunyi',(9-6,8-6,12-(9+8-6))==(3,2,1))
# 79: perubahan bentuk lintas bahan dibaca manual; hitungannya tercakup bahasan.
p=[1,3,6,10];q=[2,5,8,11]
ck(80,'posisi depan dan rata-rata bagian',p[-1]-p[0]==q[-1]-q[0]==9 and p[-1]-p[-2]==4 and q[-1]-q[-2]==3 and all(a<b for a,b in zip(p,q)))
old=[('ringan','halus','singkat'),('berat','kasar','singkat'),('ringan','kasar','lama')]
new=[v for v in product(('ringan','berat'),('halus','kasar'),('singkat','lama')) if all(changes(v,x)==1 for x in old)]
ck(81,'rancangan membandingkan tiga faktor secara terpisah',new==[('ringan','kasar','singkat')])
# 82: inferensi arah gaya dari intervensi dibaca manual.
ck(83,'pengaruh alas versus pengaruh beban',(12-7,8-6)==(5,2) and (12-8,7-6)==(4,1))
ck(84,'dua jalur bunyi terkalibrasi',9-1==12-4==8)
paths=[v for v in product(range(3),repeat=3) if sum(v)==4]
ck(85,'semua urutan langkah terbatas',len(paths)==6 and {x[0] for x in paths}=={0,1,2})
maxpaths=[v for v in product(range(4),repeat=3) if sum(v)==9]
ck(86,'kapasitas langkah menentukan rekaman salah',maxpaths==[(3,3,3)])
hyp={'A':(2,4),'B':(2,6),'C':(5,4),'D':(5,6)}
ck(87,'dua waktu pemeriksaan minimum',len(set(hyp.values()))==4 and all(len({v[i] for v in hyp.values()})==2 for i in (0,1)))
worlds=[(working,steel) for working,steel in product((False,True),repeat=2) if not(working and steel)]
def tests(world):
 working,steel=world
 return working,steel # magnet lama+baja acuan; magnet baru+X
ck(88,'uji adaptif dan batas bawah satu uji',len(worlds)==3 and len({tests(v) for v in worlds})==3 and all(any(sum(tests(v)[i]==value for v in worlds)>1 for value in (False,True)) for i in (0,1)))
# Dua acuan tetap harus mempunyai offset layar yang identik.
oldp=(2,8,11);newp=(5,11,12);offset=[b-a for a,b in zip(oldp,newp)]
pairs=[ij for ij in combinations(range(3),2) if offset[ij[0]]==offset[ij[1]]]
ck(89,'identitas acuan tetap dan gerak asli',pairs==[(0,1)] and offset[2]-offset[0]==-2)
def command(seq):
 step=1;distance=0
 for action in seq:
  step=step+1 if action=='D' else max(0,step-1)
  distance+=step
 return distance,step
plans={''.join(v):command(v) for v in set(permutations('DDR'))}
ck(90,'urutan perintah dan jarak maksimum',plans=={'DDR':(7,2),'DRD':(5,2),'RDD':(3,2)})
initial91=[v for v in product((0,1),repeat=4) if v[0]==v[1] and v[1]!=v[2] and v[2]==v[3]]
flips91=[]
for v in initial91:
 good=[]
 for mask in product((0,1),repeat=4):
  end=tuple(a^b for a,b in zip(v,mask))
  if all(a!=b for a,b in zip(end,end[1:])):good.append(mask)
 min_flips=min(map(sum,good));flips91.append((min_flips,{mask for mask in good if sum(mask)==min_flips}))
ck(91,'minimum pembalikan empat ujung magnet',all(n==2 and masks=={(1,0,0,1),(0,1,1,0)} for n,masks in flips91))
meet=F(4,3-2);q_exit=F(10-4,2)
ck(92,'pertemuan dibanding waktu hilang di akhir',meet==4 and q_exit==3 and meet>q_exit and 3*q_exit==9)
# 93: arah gesekan terhadap bidang kontak dibaca manual.
possible=[x for x in range(15) if sum((4<=x<=6,6<=x<=8,8<=x<=10))==2]
ck(94,'tepat dua laporan benar',possible==[6,8])
polarities=list(product('US',repeat=3))
ck(95,'tiga ujung dua jenis kutub',not any(a!=b and b!=c and a!=c for a,b,c in polarities) and max(sum((a!=b,b!=c,a!=c)) for a,b,c in polarities)==2)
ac={abs(a-c) for a,c in product((-3,3),(-4,4))}
ck(96,'dua jarak pada satu garis',ac=={1,7} and 8 not in ac)
# 97: pergantian urutan pada lintasan kontinu memerlukan alasan manual;
# sampling titik tidak dianggap pembuktian seluruh kemungkinan lintasan.
features={'A':('merah','pelan','halus'),'B':('merah','nyaring','kasar'),'C':('biru','pelan','kasar'),'D':('biru','nyaring','halus')}
observed=('merah','pelan','kasar')
ck(98,'tepat satu laporan indra keliru',[name for name,v in features.items() if changes(v,observed)==1]==['A','B','C'] and changes(features['D'],observed)==3)
meetings={delay:[t for t in range(1,100) if t%4==0 and t>=1+delay and (t-1-delay)%6==0] for delay in range(4)}
ck(99,'penundaan minimum lalu pertemuan pertama',not meetings[0] and meetings[1][0]==8 and not meetings[2] and meetings[3][0]==4)
P_play=F(13-1,6);Q_play=F(19-1,6)
ck(100,'skala waktu pemutaran versus kejadian',P_play==2 and Q_play==3 and F(8,P_play)==F(12,Q_play)==4 and F(8,2)==4 and F(12,6)==2)
if __name__=='__main__':
 for n,label in checks:print(f'{n}: OK — {label}')
 print(f'{len(checks)} aspek terbatas lulus; 7 soal sulit konseptual dibaca manual dan tidak diberi klaim bukti otomatis.')
