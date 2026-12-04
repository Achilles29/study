"""Pemeriksaan independen aspek model. Bukan pembuktian biologi atau seluruh semantik."""
from pathlib import Path
import csv,hashlib,itertools,json,heapq
from fractions import Fraction
p=Path(__file__).parent
rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')))
checks=[]
def ck(n,value,expected,prefix,scope):
 assert value==expected,(n,value,expected)
 q=rows[n-1];answer=q[q['kunci'].lower()]
 assert answer.startswith(prefix),(n,answer,prefix)
 checks.append(dict(nomor=n,hasil=value,lingkup=scope))
ck(61,0<4<=6,True,'Hasil R','Kontra terhadap penutup selalu menghalangi, hanya aspek pola 0 vs4.')
ck(62,(12==12,Fraction(12,16)>Fraction(12,18)),(True,True),'Jumlah berkecambah sama','Jumlah akhir dan bagian dari yang tiba, bukan kausalitas.')
transfers=[('A1','A2',2),('A1','B1',1),('A2','B1',3),('B1','B1',1),('B1','A1',2)]
good=[(a,b,n) for a,b,n in transfers if a[0]==b[0]]
ck(63,(sum(n for a,b,n in good),sorted({a for a,b,n in good})),(3,['A1','B1']),'Tiga butir','Kecocokan model, bukan semua spesies.')
factors={'P':(1,1),'Q':(0,1),'R':(1,0),'S':(0,0)}
ck(64,([i for i in range(2) if factors['P'][i]!=factors['Q'][i]],[i for i in range(2) if factors['P'][i]!=factors['R'][i]]),([0],[1]),'P–Q','Pasangan satu faktor.')
ck(65,(sum(abs(x) for x in [4,-3]),sum([4,-3])),(7,1),'Perjalanan 7','Jarak lintasan vs perpindahan model.')
actual=[False,False,False,True]
predictions={'semua_tidak_mampu':[False]*4,'kulit_saja':[False,True,False,True],'suhu_saja':[False,False,True,True]}
ck(66,[k for k,v in predictions.items() if v==actual],[],'Ketiga penjelasan','Kecocokan tiga ramalan deterministik yang eksplisit, bukan sebab biologi dibuktikan.')
sol=[x for x in itertools.product(range(3),repeat=4) if sum(x)==6];d=[x.count(2) for x in sol]
ck(67,(min(d),max(d)),(2,3),'Paling sedikit 2','Enumerasi semua isi empat buah.')
ck(68,((6-5,1-0),(6-1,5-0)),((1,1),(5,5)),'Akses hewan menambah 1','Empat keadaan model.')
ck(69,max(t for t in range(6) if 3<=t+3<=5 and t+3<=4),1,'Menit 1','Batas inklusif yang diberikan.')
dist={'P':[2,8,8],'Q':[4,4,4],'R':[3,3,6]}
ck(70,([k for k,v in dist.items() if min(v)>=3],[k for k,v in dist.items() if sum(x>=6 for x in v)>=2]),(['Q','R'],['P']),'Q dan R','Dua kriteria berbeda.')
ck(71,[k for k,v in sorted({'A':Fraction(2,8),'B':Fraction(2,4),'C':Fraction(3,3)}.items(),key=lambda t:t[1],reverse=True)],['C','B','A'],'C paling besar','Perbandingan bagian, tidak menghitung buah.')
start=[t for t in range(8) if 5-t in [2,3] and 7-t in [3,4] and 6-t in [2,3,4]]
ck(72,start,[3],'Mulai hari 3','Irisan tiga waktu tunggu model.')
# Dijkstra perpindahan unit di antara petak: keluar dari kelebihan diperlukan.
ck(73,(max(0,6-2),max(0,4-3)+max(0,3-0)),(4,4),'Empat','Batas bawah kelebihan dan konstruksi tempat kosong.')
live=[3+2+sum(x) for x in itertools.product([0,1],repeat=2) if sum(1-v for v in x)<=1]
ck(74,(3+6,min(live),max(live)),(9,6,7),'Sembilan berpindah','Enumerasi dua benih belum diuji dengan batas satu rusak.')
stock={'P':5,'Q':0};stock['P']-=2;stock['Q']+=3;stock['P']-=1;stock['Q']-=2
ck(75,(stock['P'],stock['Q'],1),(2,1,1),'Masih 2 P','Pelacakan kartu asal serbuk.')
light=[('gelap','terang','hijau'),('terang','gelap','pucat'),('gelap','gelap','pucat'),('terang','terang','hijau')]
ck(76,all((later=='terang')==(color=='hijau') for before,later,color in light),True,'Awal berkecambah','Kesesuaian pola warna dengan kolom cahaya akhir; bukan fisiologi dibuktikan.')
accept=[{'A','B'},{'B','C'},{'C'},{'A'}];possible=[]
for count in range(1,4):
 for packs in itertools.combinations('ABC',count):
  for assignments in itertools.product(packs,repeat=4):
   if all(a in allow for a,allow in zip(assignments,accept)) and max(assignments.count(t) for t in packs)<=2:possible.append(packs)
 if possible:break
ck(77,sorted(set(possible)),[('A','C')],'A dan C','Kecocokan dan kapasitas paket.')
ck(78,(6-4,3-1,3<4),(2,2,True),'Pada bobot sama','Dua perbandingan terkendali dan satu silang.')
cases=[(False,False,0),(True,False,0),(True,False,0),(True,True,5)]
ck(79,(all((fruit>0)==brush for brush,pollen,fruit in cases),all((fruit>0)==pollen for brush,pollen,fruit in cases)),(False,True),'Dugaan sentuhan','Kecocokan ramalan sentuhan-saja vs pola bahan; tidak membuktikan generalisasi sebab.')
ck(80,(10+8+6-6,2+6+3,10+8+6-6-(2+6+3)),(18,11,7),'Delapan belas','Dedup kedatangan dan jumlah akhir.')
fruited=[sum(v>0 for v in z)+6 for z in itertools.product(range(5),repeat=3) if sum(z)==6]
ck(81,(3+12,min(fruited),max(fruited)),(15,8,9),'Seluruhnya 15','Semua pembagian enam buah P dengan batas empat bunga tiap tanaman.')
ck(82,(9-5,9-2),(4,7),'Baru 4','Kumulatif, kejadian baru, dan hidup.')
sol=[4+sum(v) for v in itertools.product([0,1],repeat=6) if all(v[j]+v[j+1]>=1 for j in [0,2,4]) and sum(v)<=5]
ck(83,(min(sol),max(sol)),(7,9),'Paling sedikit 7','Enumerasi enam benih dengan petunjuk kelompok.')
ck(84,[1+b for b in [0,1]],[1,2],'Satu sampai 2','Satu buah A teramati, B mungkin, C tidak memenuhi syarat.')
ck(85,(10-2,15-2-5),(8,8),'Kenaikan 5 gram','Mass balance dengan wadah dan tambahan air.')
q=[v for v in range(10) if v<=8-3 and 0<=9-v<=6]
ck(86,(min(q),max(q)),(3,5),'Paling sedikit 3','Batas asal pada lokasi sama waktu.')
ck(87,(2-1,4-1),(1,3),'Setidaknya 1','Masing-masing batas bawah; tidak mengklaim kedua minimum dicapai sekaligus.')
# alive & all_conditions -> germination by4; known alive +not germination rules out all_conditions.
valid=[(alive,conditions) for alive,conditions in itertools.product([False,True],repeat=2) if alive and not(alive and conditions)]
ck(88,valid,[(True,False)],'Anggapan bahwa seluruh','Implikasi model eksplisit, bukan mendiagnosis faktor nyata.')
flows=[('P1','P2'),('P1','Q1'),('Q2','P2'),('Q1','P1'),('P2','Q1')];ok=[(a,b) for a,b in flows if a[0]!=b[0]]
ck(89,(len(ok),len({b for a,b in ok})),(4,3),'Empat pemindahan','Tanaman asal/penerima serta dedup penerima.')
ck(90,[born for born in range(20) if 8+born-4-2==7],[5],'Ada 5 buah baru','Konservasi buah, tidak membuktikan jumlah kunjungan.')
# Shortest-route full state: collected bitmask, current load bitmask, delivered bitmask.
edges={('O','P'):3,('O','Q'):4,('O','R'):5,('P','Q'):2,('Q','R'):2,('P','R'):4}
weights={**edges,**{(b,a):w for (a,b),w in edges.items()}}
bits={'P':1,'Q':2,'R':4};heap=[(0,'O',0,0,0)];seen={}
while heap:
 d,node,taken,load,delivered=heapq.heappop(heap);state=(node,taken,load,delivered)
 if d>=seen.get(state,10**9):continue
 seen[state]=d
 if node=='O' and delivered==7:ans=d;break
 if node=='O' and load:heapq.heappush(heap,(d,node,taken,0,delivered|load));continue
 bit=bits.get(node,0)
 if bit and not(taken&bit) and load.bit_count()<2:heapq.heappush(heap,(d,node,taken|bit,load|bit,delivered))
 for other in 'OPQR':
  if (node,other) in weights:heapq.heappush(heap,(d+weights[node,other],other,taken,load,delivered))
ck(91,ans,17,'17 km','Dijkstra dengan kapasitas dan penyerahan pos; dapat melewati lokasi tanpa mengambil.')
#92 is qualitative causal reasoning. No arithmetic pass presented as a causal proof.
pred={ (wing,light):(wing,light) for wing,light in itertools.product([False,True],repeat=2)}
ck(93,[k for k,(s,r) in pred.items() if s!=r],[(False,True),(True,False)],'Bersayap-berat','Dua uji yang membedakan ramalan.')
containers=[]
for perm in itertools.permutations(['putih','cokelat','campuran']):
 if all(v!=label for v,label in zip(perm,['putih','cokelat','campuran'])) and perm[2] in ['putih','campuran']:containers.append(perm)
ck(94,containers,[('cokelat','campuran','putih')],'A cokelat','Label salah dan pengambilan putih dari C.')
ck(95,[w for w in range(10) if -3+w==1],[4],'4 m ke timur','Penjumlahan perpindahan pada model eksplisit.')
initial_ids=set('ABCDEFGH');first=set('ABCDE');second_participants=initial_ids-first;second_new=set('FG')
ck(96,(len(first|second_new),len(second_participants),len(second_new),len(first&second_new)),(7,3,2,0),'Total tujuh individu','Pelacakan individu dan penyebut tahap; kelayakan inferensi sebab dibaca manual.')
ck(97,(sum(min(a,b) for a,b in zip([2,2,2],[1,3,3])),sum(min(a,b) for a,b in zip([1,2,3],[1,3,3]))),(5,6),'Dari lima','Pembagian dan hambatan tempat.')
ck(98,sorted([-1,0+3-1,4+3-1]),[-1,2,6],'Biji P yang dilepas belakangan','Posisi asal dan waktu lepas masing-masing.')
fruit_table={('P','A'):3,('P','B'):0,('Q','B'):3}
ck(99,(any(v>0 for (donor,recipient),v in fruit_table.items() if donor=='P'),any(v>0 for (donor,recipient),v in fruit_table.items() if recipient=='B'),('Q','A') in fruit_table),(True,True,False),'Kedua dugaan ditolak','Kontra terhadap dua klaim universal dan sel yang belum diuji; bukan pembuktian fisiologi.')
choices={}
for A,B,C in itertools.product([0,1],repeat=3):
 if 2*A+2*B+3*C<=3:choices[(A,B,C)]=min((2+2*A+C)*3,4+3*B+C)
ck(100,(max(choices.values()),[k for k,v in choices.items() if v==max(choices.values())]),(6,[(0,1,0)]),'Enam kecambah dengan B','Enumerasi seluruh tindakan dengan kupon dan dua hambatan.')
result={'sha256_csv':hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest(),'checks':len(checks),'nomor': [x['nomor'] for x in checks],'batas':'39 aspek model pada39butir;92 kualitatif diperiksa manual. Model bukan pembuktian fisiologi, kelengkapan semantik, atau mutu pengecoh.','hasil':checks}
(p/'model-hasil.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['checks','nomor','sha256_csv']}))
