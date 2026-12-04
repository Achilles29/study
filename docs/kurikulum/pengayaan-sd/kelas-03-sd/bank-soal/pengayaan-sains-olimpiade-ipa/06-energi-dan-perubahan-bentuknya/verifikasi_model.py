"""Aspek model terbatas; tidak membuktikan bahasa, eksperimen nyata, atau sulit empiris."""
from pathlib import Path
from itertools import product,permutations,combinations
from fractions import Fraction
import csv,json,hashlib
p=Path(__file__).parent;rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));checks=[]
def ck(n,result,expected,prefix,scope):
 assert result==expected,(n,result,expected)
 q=rows[n-1];assert q[q['kunci'].lower()].startswith(prefix),(n,q[q['kunci'].lower()],prefix)
 checks.append({'nomor':n,'hasil':result,'lingkup':scope})
ck(61,(2,14+4,2+14+4),(2,18,20),'listrik 2 dan panas 18','Keluaran batas gabungan, bukan mengulang aliran cahaya antaralat.')
ck(62,((4-2,6-5),(5-2,6-4)),((2,1),(3,2)),'Membesarkan panel menambah','Selisih berpasangan pada tabel; bukan pola semua panel nyata.')
ck(63,[(3+4+gap,2*3+4,min(3+4+gap,2*3+4)) for gap in [2,4]],[(9,10,9),(11,10,10)],'Jeda 2: tetap menyala','Biaya awal tiap penyalaan versus lama jeda; aturan simulator, bukan klaim biaya lampu nyata.')
level=4;overflow=0
for mode,n in [('in',8),('out',5),('in',6),('out',4)]:
 if mode=='in':overflow+=max(0,level+n-10);level=min(10,level+n)
 else:level-=n
ck(64,(level,overflow),(6,3),'Sisa 6','Urutan isi kapasitas dan pemakaian; kelebihan tidak disimpan, bukan musnah.')
pairs65=[(initial,initial+10-12,initial+7-5) for initial in range(2,31) if initial+7-5==2*(initial+10-12)]
ck(65,pairs65,[(6,4,8)],'Awal 6','Dua neraca dengan simpanan awal sama dan hubungan akhir dua kali; bukan satu neraca yang dibaca langsung.')
ck(66,(3,4+2+2+1,3+4+2+2+1),(3,9,12),'Listrik kembali 3','Dua putaran listrik dipakai ulang; panas tiap tahap tidak dihitung dua kali.')
feasible=[groups for groups in range(10) if groups*2>=8]
ck(67,(4*min(feasible),2*min(feasible)),(16,8),'16 satuan awal','Kelompok 4→3→2 dengan satu panas pada tiap tahap.')
# 68 kualitatif: rancangan kontrol/kelengkapan empat kombinasi dibaca manual.
def can69(initial):
 level=initial
 for d in [-7,4,-6,5,-8]:
  level+=d
  if level<0:return False
 return True
ck(69,min(n for n in range(30) if can69(n)),12,'12 satuan','Kecukupan setiap tahap, bukan total akhir saja.')
ck(70,((18-2*3-3*2)//2,2*3+3*2),(3,12),'3 menit','Energi dua tugas wajib serta motor; tidak memodelkan batas daya nyata.')
compositions71=[types for types in product('AB',repeat=3) if sum(6 if x=='A' else 4 for x in types)==14 and sum(4 if x=='A' else 6 for x in types)==16]
first_outcomes={first:{types for types in compositions71 if types[0]==first} for first in 'AB'}
ck(71,(set(sum(x=='A' for x in t) for t in compositions71),len(compositions71),len(first_outcomes['B']),max(len({t[2] for t in compositions71 if t[:2]==prefix}) for prefix in product('AB',repeat=2))),( {1},3,2,1),'Satu A dan dua B','Komposisi dari total dua bentuk; satu uji dapat menyisakan dua kandidat, dua uji selalu menentukan yang terakhir.')
def lamp72(fault,good_lamp=False,good_s=False):
 return (good_lamp or fault!='lampu') and (good_s or fault!='S') and fault!='T'
remaining=[f for f in ['lampu','S','T'] if not lamp72(f) and not lamp72(f,good_lamp=True)]
ck(72,(remaining,{f:lamp72(f,good_lamp=True,good_s=True) for f in remaining}),(['S','T'],{'S':True,'T':False}),'Ganti S dengan','Dua hasil padam mengeliminasi lampu sebagai satu masalah; mengganti S setelah lampu baik memisahkan S/T pada model.')
ck(73,((3+1)+(3+2)-8,1+2),(1,3),'Perlu sedikitnya 1 panas tambahan','Kebutuhan tiap tujuan ditambah panas hilang di masing-masing pipa; tidak memakai cahaya sebagai panas.')
def predict74(hypothesis,fresh,second):return (6 if fresh else 4) if hypothesis==1 else (4 if second else 6)
ck(74,([[predict74(h,True,False),predict74(h,False,True)] for h in [1,2]],[predict74(h,True,True) for h in [1,2]]),([[6,4],[6,4]],[6,4]),'Pada waktu uji kedua','Dua dugaan sama pada urutan lama, berbeda ketika waktu kedua disilangkan dengan sumber baru; bukan generalisasi dua hukum perangkat nyata.')
pvals=[n for n in range(9) if 0<=20-n<=15]
ck(75,(min(pvals),max(pvals),4+15),(5,8,19),'P paling sedikit 5','Kapasitas sumber membatasi rentang, bukan penggunaan penuh otomatis.')
def capacity76(c):
 level=0
 for delta in [6,-4,2,-4]:
  level=min(c,level+delta) if delta>0 else level+delta
  if level<0:return False
 return True
ck(76,min(c for c in range(12) if capacity76(c)),6,'6 satuan','Dua siang/malam, kebutuhan memindahkan surplus melalui penyimpan.')
plans=[(a,3-a,4*a+2*(3-a),2*a+4*(3-a)) for a in range(4)]
ck(77,[(a,b) for a,b,l,h in plans if l>=8 and h>=8],[(1,2),(2,1)],'Dua A dan satu B','Seluruh pembagian tiga paket dan dua batas keluaran.')
ck(78,(10+4,8+5+1),(14,14),'Tidak ada kelebihan','Simpanan awal menyumbang keluaran; tidak membuktikan alat nyata tanpa data.')
ck(79,((6-2)*2,(6-6),(6-4),10-(6-2)*2-(6-4)),(8,0,2,0),'P 8, Q 0, R 2','Jumlah bagian tiap wadah dan kenaikan suhu masing-masing; aturan model eksplisit.')
ck(80,((7,8+4,1),(8,8+3,1)),((7,12,1),(8,11,1)),'Pengganti menambah gerak akhir 1','Pembagian keluaran dua tahap termasuk panas tahap awal; diagram semantik diperiksa terpisah.')
ck(81,(2*4+5*1,2*3+5*2),(13,16),'A memakai 13','Pemakaian setelan dikali lama yang sesuai.')
ck(82,(9-6,4+5-6),(3,3),'Tambahan 3','Hasil panas, kapasitas tangkap, defisit dan panas tersebar.')
ck(83,((15-11)/2,(11-5)/3,5//2),(2,2,2),'Dua menit penuh','Rata-rata kedua selang dan kelanjutan bersyarat; tidak membuktikan laju setiap saat.')
# 84 kualitatif: cahaya buatan/urutan terbuka-tertutup dan batas generalisasi, manual.
coverage={'K':{'M'},'L':{'G'},'N':{'M','G'},'O':{'P'},'R':{'M','P'},'S':{'G','P'}}
cost={'K':3,'L':4,'N':2,'O':3,'R':5,'S':4}
solutions=[(sum(cost[x] for x in c),set(c)) for k in range(1,7) for c in combinations(coverage,k) if set.union(*(coverage[x] for x in c))=={'M','G','P'}]
best=min(v for v,c in solutions)
ck(85,(best,[c for v,c in solutions if v==best]),(5,[{'N','O'}]),'N dan O','Seluruh subset video dan biaya, hanya hubungan yang dinyatakan tercakup.')
ck(86,(Fraction(20-3-1-1,2),Fraction(20-3-3,2)),(Fraction(15,2),Fraction(7)),'P, masing-masing 7 setengah','Jalur bersama dan dua cabang; pembagian ulang diasumsikan tersedia.')
ck(87,(4+9-10,10+5-(4+9)),(3,2),'Akhir 3 cocok','Tiga catatan terverifikasi dan perbaikan catatan akhir.')
valid=[]
for order in permutations([3,4,5]):
 level=6-order[0];level=min(6,level+6)
 if level>=order[1]+order[2]:valid.append(order)
ck(88,valid,[],'Jalankan tugas 5 dahulu','Seluruh enam urutan tugas; tak ada urutan cukup karena penyangga kapasitas.')
ck(89,(2*3,3*3,6),(6,9,6),'Isi 6 dan pakai A','Kebutuhan malam dan batas simpanan; kemampuan panel tidak wajib dipakai semua.')
ck(90,((2*2+6,2*3+4),(2+2*6,3+2*4)),((10,10),(14,11)),'Pada rencana pertama','Dua komposisi pekerjaan dan seri versus lebih hemat secara ketat.')
items={'P':(2,5),'Q':(2,4),'R':(1,2),'S':(3,6)}
feasible=[(sum(items[x][1] for x in c),len(c),c) for n in range(5) for c in combinations(items,n) if sum(items[x][0] for x in c)<=4]
best=max(x[0] for x in feasible);winners=[x for x in feasible if x[0]==best]
ck(91,(best,winners),(9,[(9,2,('P','Q'))]),'P dan Q','Semua subset dengan budget, tujuan penghematan kemudian jumlah barang.')
ck(92,(8-5,11-8,14-3),(3,3,11),'G 11 cocok','Dua selisih dan prediksi bersyarat; tak membuktikan aturan universal.')
# Setiap keadaan A/B lengkap; AND dan OR berbeda pada dua keadaan tepat satu sakelar tertutup.
ors=[a or b for a,b in product([False,True],repeat=2)];ands=[a and b for a,b in product([False,True],repeat=2)]
ck(93,(ors,ands,True or False,True and False),([False,True,True,True],[False,False,False,True],True,False),'Dua jalur alternatif','Tabel dua jalur model, bukan uji pemasangan listrik rumah.')
# 94 kualitatif: tidak ada aturan penjumlahan bebas pada tabel yang belum diuji, dibaca manual.
mid=[(a,b) for a,b in product(range(1,4),repeat=2) if 2*(2+a+b+1)==20-8]
ck(95,mid,[(1,2),(2,1)],'Pada dua menit tengah','Empat menit, konsumsi lampu identik, sedikitnya satu menyala setiap menit; identitas tak ditentukan.')
ratios={k:Fraction(g,m) for k,m,g in [('A',10,6),('B',5,3),('C',10,5),('D',15,9),('E',6,4)]}
ck(96,([k for k in 'BCDE' if ratios[k]==ratios['A']],[k for k in 'BCDE' if ratios[k]>ratios['A']]),(['B','D'],['E']),'B dan D sama','Bagian masukan setara dan pembanding lebih besar, bukan banyak satuan keluaran.')
ck(97,(20==9+8+3,[(a,a+3) for a in [0,5]]),(True,[(0,3),(5,8)]),'Ketiganya cocok','Perubahan simpanan tidak menentukan nilai awal/akhir masing-masing.')
def guarantees98(reserve,capacity):
 for days in [(2,6),(6,2)]:
  level=reserve
  if level>capacity:return False
  for incoming in days:
   level=min(capacity,level+incoming)-4
   if level<0:return False
 return True
valid98=[(r,c) for r,c in product(range(9),range(1,10)) if guarantees98(r,c)]
ck(98,(min(r for r,c in valid98),min(c for r,c in valid98),guarantees98(2,6)),(2,6,True),'Cadangan 2, kapasitas 6','Dua urutan siang, cadangan dan kapasitas minimum masing-masing serta pencapaian bersama.')
batteries99=[4,6,8];jobs99=[5,5,7]
def assignments99(values):return [order for order in permutations(range(3)) if all(values[b]>=need for b,need in zip(order,jobs99))]
solutions99=[]
for added in range(8):
 for which in range(3):
  values=batteries99[:];values[which]+=added
  if assignments99(values):solutions99.append((added,which))
minimum99=min(a for a,b in solutions99)
ck(99,(bool(assignments99(batteries99)),minimum99,[which for added,which in solutions99 if added==minimum99]),(False,1,[0]),'Tambahkan 1 pada P','Seluruh pemasangan baterai-tugas dan tambahan tunggal minimum; total cukup belum menjamin pembagian satu-ke-satu.')
A={'X':(7,5),'W':(6,4)};B={'U':(6,4),'V':(4,2)}
feasible=[(a,b,ga+lb,12-ea-eb) for a,(ea,ga) in A.items() for b,(eb,lb) in B.items() if ea+eb<=12 and ga>=4 and lb>=2]
ck(100,(feasible,max(v[2] for v in feasible),[v for v in feasible if v[2]==max(w[2] for w in feasible)]),([('X','V',7,1),('W','U',8,0),('W','V',6,2)],8,[('W','U',8,0)]),'W dan U','Seluruh empat pasangan: tiga layak, satu melampaui sumber, optimasi keluaran bukan minimum masukan.')
result={'sha256_csv':hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest(),'checks':len(checks),'nomor':[x['nomor'] for x in checks],'models':checks,'manual_only_hard':[68,84,94],'limitations':'Pemeriksaan aspek angka/keadaan terbatas; tidak membuktikan teks, pengecoh, fakta semua alat nyata, usia atau sulit empiris.'}
(p/'model-hasil.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,default=lambda x:float(x) if isinstance(x,Fraction) else sorted(x))+'\n')
print(json.dumps({k:result[k] for k in ['checks','nomor','sha256_csv']}))
