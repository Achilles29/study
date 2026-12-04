"""Grade7 mathematics. Distinct task designs; numeric variants are declared, not disguised as independent designs."""
from fractions import Fraction as F
from collections import Counter
from itertools import product,combinations
import math,json,re
from pathlib import Path
HERE=Path(__file__).resolve().parent
BANK={n:[]for n in range(1,9)}
def num(x):
 x=F(x)
 return str(x.numerator)if x.denominator==1 else f'{x.numerator}/{x.denominator}'
def add(n,level,skill,prompt,answer,wrong,why,check=None):
 def algebra(v):
  v=str(v);m=re.fullmatch(r'(-?\d+)x \+ (-?\d+)( cm)?',v)
  if not m:return v
  a,b=int(m[1]),int(m[2]);tail=m[3]or''
  if a==0:return str(b)+tail
  term='x'if a==1 else'-x'if a==-1 else f'{a}x'
  return term+(f' + {b}'if b>0 else f' − {-b}'if b<0 else'')+tail
 answer=algebra(answer);wrong=list(dict.fromkeys(algebra(w)for w in wrong if algebra(w)!=answer))
 assert len(wrong)>=3,(n,skill,prompt,answer,wrong)
 BANK[n].append(dict(difficulty={'e':'mudah','m':'sedang','h':'sulit'}[level],prompt=prompt,answer=answer,wrong=wrong[:3],explanation=why,source={'kind':'baru','subject':'matematika','grade':'smp_7','material':n,'skill':skill,'design':skill},certificate=check))
def calc(n,level,skill,prompt,answer,why,unit='',deltas=(-2,-1,1,2,3),check=None):
 ans=F(answer);tail=(' '+unit)if unit else''
 candidates=[ans+F(d)for d in deltas]
 if n==8 and not unit:
  assert 0<=ans<=1
  candidates=[x for x in candidates if 0<=x<=1]+[F(0),F(1),F(1,2),F(1,3),F(2,3),F(1,4),F(3,4)]
 add(n,level,skill,prompt,num(ans)+tail,[num(x)+tail for x in candidates],why,check)
def run():
 for t in range(5):
  # Unit1: six easy, six medium, eight hard designs; each five numerical variants.
  a=7+t;b=3+t;c=2+t
  calc(1,'e','urutan negatif',f'Pada garis bilangan, mana yang terletak paling kiri: −{a}, −{b}, 0, dan {c}?',-a,f'Bilangan paling kiri bernilai paling kecil. Karena {a}>{b}, maka −{a}<−{b}<0<{c}.',deltas=(1,2,a,a+c))
  calc(1,'e','penjumlahan berlainan tanda',f'Suhu mula-mula −{a} °C, lalu naik {a+b} °C. Berapa suhu akhirnya?',b,f'Naik berarti bertambah: −{a}+{a+b}={b} °C.','°C')
  calc(1,'e','jarak dari nol',f'Sebuah titik berada di koordinat −{a+2}. Berapa jaraknya dari nol pada garis bilangan?',a+2,f'Jarak selalu tidak negatif; nilai mutlak −{a+2} adalah {a+2}.','satuan')
  calc(1,'e','perkalian tanda',f'Tentukan hasil (−{b}) × {c+1}.',-b*(c+1),f'Negatif dikalikan positif bernilai negatif; {b}×{c+1}={b*(c+1)}.')
  calc(1,'e','pecahan negatif',f'Mana yang lebih kecil antara −1/{t+2} dan 0? Pilih nilai tersebut.',F(-1,t+2),f'−1/{t+2} terletak di kiri nol sehingga lebih kecil.',deltas=(1,F(1,t+2),2,3))
  calc(1,'e','pembagian bilangan negatif',f'Hitung (−{(t+4)*6}) ÷ (−6).',t+4,'Pembagian dua bilangan negatif menghasilkan bilangan positif. Besarnya diperoleh dari pembagian nilai mutlak keduanya.')
  calc(1,'m','operasi bertingkat',f'Berapakah {a} − {b} × (−{c})?',a+b*c,f'Kerjakan perkalian dahulu: {b}×(−{c})=−{b*c}. Maka {a}−(−{b*c})={a+b*c}.')
  calc(1,'m','selisih ketinggian',f'Ikan berada {a} m di bawah permukaan air dan burung {b} m di atasnya. Berapa selisih ketinggian keduanya?',a+b,f'Koordinatnya −{a} dan {b}; selisih {b}−(−{a})={a+b} m.','m')
  r=F(t+1,t+3);s=F(1,t+2)
  calc(1,'m','operasi pecahan bertanda',f'Tentukan nilai −{num(r)} + {num(s)}.',-r+s,f'Samakan penyebut kedua pecahan dan pertahankan tanda negatif. Hasilnya {num(-r+s)}.',deltas=(F(1,2),1,-1,2))
  calc(1,'m','titik tengah rasional',f'Dua titik pada garis bilangan berkoordinat −{a} dan {b}. Berapa koordinat titik tepat di tengahnya?',F(b-a,2),f'Titik tengah mempunyai koordinat (−{a}+{b})/2={num(F(b-a,2))}.',deltas=(F(1,2),1,-1,2))
  calc(1,'m','saldo bertanda',f'Catatan kas menunjukkan saldo −Rp{(t+2)*10000}. Setelah menerima Rp{(t+5)*10000} dan membayar Rp{(t+1)*10000}, berapa saldo akhirnya?',(2-t)*10000,f'Jumlahkan pemasukan dan kurangi pembayaran: −{(t+2)*10000}+{(t+5)*10000}−{(t+1)*10000}={(2-t)*10000}.','rupiah',deltas=(-10000,10000,20000,30000))
  calc(1,'m','distributif bilangan',f'Tanpa mengalikan satu per satu, tentukan {a} × {b+10} − {a} × {b}.',a*10,f'Faktorkan {a}: {a}×({b+10}−{b})={a}×10={a*10}.')
  k=t+3
  vals=[x for x in range(-30,31)if abs(x-2)+abs(x+3)==2*k+5]
  calc(1,'h','jarak ganda',f'Bilangan bulat x memenuhi jarak x ke 2 ditambah jarak x ke −3 sama dengan {2*k+5}. Berapa jumlah semua nilai x yang mungkin?',sum(vals),f'Di antara −3 dan 2 jumlah jarak selalu 5. Di luar interval, persamaan menghasilkan x={-k-3} atau x={k+2}; jumlahnya −1.',check={'kind':'enumeration','values':vals,'answer':sum(vals)})
  N=12+t;vs=[x for x in range(-N,N+1)if x%3==0 and x%2!=0]
  calc(1,'h','irisan syarat bilangan',f'Berapa banyak bilangan bulat ganjil yang habis dibagi 3 dalam interval −{N} ≤ x ≤ {N}?',len(vs),f'Bilangan yang memenuhi adalah '+', '.join(map(str,vs))+f'. Ada {len(vs)} bilangan.',check={'kind':'enumeration','values':vs,'answer':len(vs)})
  target=5+t;vs=[(x,y)for x in range(-10,11)for y in range(-10,11)if x<y and x+y==target and y-x==7]
  # Make parity valid by choosing difference with target parity.
  diff=7 if target%2 else 8;vs=[(x,y)for x in range(-20,21)for y in range(-20,21)if x<y and x+y==target and y-x==diff]
  x,y=vs[0]
  calc(1,'h','pasangan jumlah dan selisih',f'Dua bilangan bulat berjumlah {target}. Bilangan yang lebih besar dikurangi yang lebih kecil adalah {diff}. Berapa hasil kali kedua bilangan?',x*y,f'Menjumlahkan kedua hubungan memberi bilangan besar ({target}+{diff})/2={y}; bilangan kecil {x}. Hasil kalinya {x*y}.',check={'kind':'enumeration','values':vs,'answer':x*y})
  p=t+2;lim=5+t;vs=[x for x in range(-100,101)if -lim<F(x,p)<lim]
  calc(1,'h','batas pecahan terbuka',f'Berapa banyak bilangan bulat x yang membuat −{lim} < x/{p} < {lim}?',len(vs),f'Kalikan dengan {p}>0: −{lim*p}<x<{lim*p}. Bilangan bulat dari {-lim*p+1} hingga {lim*p-1} berjumlah {len(vs)}.',check={'kind':'enumeration','values':vs,'answer':len(vs)})
  steps=[-3,t+5,-2,t+1];sums=[sum(steps[:i])for i in range(1,5)];init=1-min([0]+sums)
  calc(1,'h','saldo minimum semua tahap',f'Empat perubahan saldo berurutan ialah −3, +{t+5}, −2, dan +{t+1} koin. Berapa saldo awal bulat terkecil agar saldo selalu sekurang-kurangnya 1 koin, termasuk sebelum perubahan pertama?',init,f'Saldo kumulatif terhadap awal adalah 0, '+', '.join(map(str,sums))+f'. Nilai terendah {min([0]+sums)}, sehingga saldo awal minimal {init}.', 'koin',check={'kind':'prefix','offsets':sums,'answer':init})
  den=t+3;lo=F(-2,den);hi=F(3,den);vs=[F(x,den*2)for x in range(-20,21)if lo<F(x,den*2)<hi]
  calc(1,'h','rasional di interval',f'Pecahan x/{den*2}, dengan x bilangan bulat, terletak tepat di antara −2/{den} dan 3/{den}. Ada berapa nilai x?',len(vs),f'Dengan penyebut {den*2}, batasnya −4/{den*2} dan 6/{den*2}. Pembilang bulat yang diizinkan adalah −3 sampai 5, yaitu 9 nilai.',check={'kind':'enumeration','values':list(map(str,vs)),'answer':len(vs)})
  seq=[(-1)**i*i for i in range(1,2*(t+5)+1)]
  calc(1,'h','pengelompokan jumlah bertanda',f'Hitung −1 + 2 − 3 + 4 − ⋯ − {2*(t+5)-1} + {2*(t+5)}.',sum(seq),f'Pasangkan (−1+2), (−3+4), dan seterusnya. Ada {t+5} pasangan bernilai 1, sehingga jumlahnya {t+5}.',check={'kind':'sum','terms':seq,'answer':sum(seq)})
  nums=[-a,-b,c,t+6];ps=[x*y for x,y in combinations(nums,2)];best=max(ps)
  calc(1,'h','optimasi perkalian tanda',f'Dari kartu bernomor −{a}, −{b}, {c}, dan {t+6}, dipilih dua kartu berbeda. Berapa hasil kali terbesar yang dapat diperoleh?',best,f'Perkalian dua negatif memberi {a*b}, dua positif memberi {c*(t+6)}, sedangkan pasangan berlainan tanda negatif. Jadi nilai terbesar {best}.',check={'kind':'enumeration','values':ps,'answer':best})
  # Unit2 ratios.
  a=t+2;b=t+5;k=3+t
  calc(2,'e','rasio diketahui satu bagian',f'Perbandingan pita merah dan biru adalah {a} : {b}. Jika pita merah {a*k} cm, berapa panjang pita biru?',b*k,f'Satu bagian panjangnya {a*k}÷{a}={k} cm; pita biru {b}×{k}={b*k} cm.','cm')
  calc(2,'e','rasio dari total',f'Dua rak memuat buku dengan perbandingan {a} : {b}. Jumlahnya {(a+b)*4} buku. Berapa buku di rak pertama?',a*4,f'Total {a+b} bagian. Satu bagian 4 buku, sehingga rak pertama {a}×4={a*4} buku.','buku')
  calc(2,'e','skala panjang',f'Pada denah berskala 1 : {500+t*100}, panjang pagar 4 cm. Berapa panjang pagar sebenarnya dalam meter?',F(4*(500+t*100),100),f'Panjang sebenarnya 4×{500+t*100} cm, lalu dibagi 100 untuk menjadi meter.','m')
  calc(2,'e','harga senilai',f'{t+3} buku sejenis berharga Rp{(t+3)*4000}. Berapa harga {t+6} buku tanpa diskon?',(t+6)*4000,'Harga satu buku Rp4000. Banyak buku dikalikan harga satuan.','rupiah',deltas=(-8000,-4000,4000,8000))
  calc(2,'e','laju satuan',f'Sepeda menempuh {12*(t+2)} km dalam {t+2} jam dengan laju tetap. Berapa lajunya?',12,f'Laju = jarak ÷ waktu = {12*(t+2)} ÷ {t+2} = 12 km/jam.','km/jam')
  calc(2,'e','resep sederhana',f'Untuk {t+2} gelas sari buah diperlukan {2*(t+2)} sendok sirup. Dengan resep sama, berapa sendok untuk {t+5} gelas?',2*(t+5),'Setiap gelas memakai dua sendok sirup, sehingga banyak gelas dikalikan dua.','sendok')
  calc(2,'m','berbalik nilai pekerja',f'{t+3} pekerja menyelesaikan pekerjaan dalam 12 hari. Bila kemampuan setiap pekerja sama dan pekerjaan dapat dibagi merata, berapa hari yang dibutuhkan {2*(t+3)} pekerja?',6,'Pekerja menjadi dua kali lipat, sehingga waktu menjadi setengah: 12÷2=6 hari.','hari')
  calc(2,'m','campuran dua bahan',f'Campuran mengandung tepung dan gula dengan rasio {a} : {b}. Jika tepung {a*20} g, berapa massa seluruh campuran?',(a+b)*20,f'Satu bagian 20 g. Massa total ({a}+{b})×20={(a+b)*20} g.','g',deltas=(-40,-20,20,40))
  calc(2,'m','denah dua skala',f'Jarak pada peta 1 : 20000 adalah {t+2} cm. Berapa jarak yang sama pada peta 1 : 5000?',4*(t+2),'Penyebut skala diperkecil empat kali, sehingga jarak pada peta menjadi empat kali lebih besar.','cm')
  calc(2,'m','rasio selisih',f'Uang Ari dan Beni berbanding {a} : {b}. Selisih uang mereka Rp{(b-a)*7000}. Berapa uang Ari?',a*7000,f'Selisih {b-a} bagian bernilai Rp{(b-a)*7000}; satu bagian Rp7000. Uang Ari {a}×7000.','rupiah',deltas=(-14000,-7000,7000,14000))
  calc(2,'m','laju dan sisa waktu',f'Sebuah mesin mencetak 24 kartu per menit. Pesanan {24*(t+5)} kartu harus selesai. Setelah mesin bekerja {t+2} menit, berapa menit lagi diperlukan pada laju yang sama?',3,f'Waktu total {t+5} menit; yang telah berlalu {t+2} menit. Sisa waktunya 3 menit.','menit')
  calc(2,'m','persen sebagai proporsi',f'Sebanyak {t+2} dari setiap 10 tiket berwarna hijau. Jika pola itu berlaku pada 250 tiket, berapa tiket hijau?',25*(t+2),f'250 terdiri atas 25 kelompok sepuluh; tiket hijau {t+2}×25={25*(t+2)}.','tiket',deltas=(-50,-25,25,50))
  A=2+t;B=5+t;x=6;newA=A*x+12;newB=B*x+12;ratio=F(newA,newB)
  calc(2,'h','rasio setelah penambahan sama',f'Jumlah kelereng merah dan biru mula-mula berbanding {A} : {B}. Setelah masing-masing ditambah 12, perbandingannya menjadi {ratio.numerator} : {ratio.denominator}. Berapa jumlah kelereng mula-mula?',(A+B)*x,f'Misalkan satu bagian k. Persamaan {ratio.denominator}({A}k+12)={ratio.numerator}({B}k+12) memberi k=6. Jumlah awal ({A}+{B})×6={(A+B)*6}.','kelereng',check={'kind':'ratio','initial':[A*x,B*x],'added':12,'target':str(ratio),'answer':(A+B)*x})
  work=(t+3)*12;done=(t+3)*4;remain=work-done;new=2*(t+3)
  calc(2,'h','pekerja berganti di tengah',f'{t+3} pekerja direncanakan menuntaskan pekerjaan dalam 12 hari. Sesudah 4 hari, jumlah pekerja menjadi {new}. Dengan produktivitas sama, berapa hari total sejak mulai sampai selesai?',8,f'Pekerjaan tersisa setara {remain} hari-orang. Dengan {new} pekerja perlu 4 hari lagi. Total 4+4=8 hari.','hari',check={'kind':'work','total':work,'done':done,'workers':new,'answer':8})
  side=t+3
  calc(2,'h','luas pada skala',f'Lahan persegi digambar dengan sisi {side} cm pada denah 1 : 200. Berapa luas lahan sebenarnya?',4*side*side,f'Sisi sebenarnya {2*side} m. Luasnya ({2*side})²={4*side*side} m²; faktor luas adalah kuadrat faktor panjang.','m²')
  fast=12+t*2;slow=fast-4;distance=fast*slow
  calc(2,'h','selisih waktu perjalanan',f'Dua pesepeda menempuh rute {distance} km dengan laju tetap {fast} km/jam dan {slow} km/jam. Berapa selisih lama perjalanan mereka?',4,f'Waktu pertama {distance}÷{fast}={slow} jam; kedua {distance}÷{slow}={fast} jam. Selisihnya 4 jam.','jam')
  prices=[(3+t,18+6*t),(4+t,28+7*t),(5+t,40+8*t),(6+t,54+9*t)];best=min(prices,key=lambda p:F(p[1],p[0]))
  add(2,'h','membandingkan paket satuan',f'Empat paket berisi berturut-turut '+', '.join(f'{q} pulpen seharga Rp{p*1000}'for q,p in prices)+'. Jika kualitas sama dan seluruh isi dipakai, paket mana yang harga per pulpennya paling rendah?',f'{best[0]} pulpen seharga Rp{best[1]*1000}',[f'{q} pulpen seharga Rp{p*1000}'for q,p in prices if(q,p)!=best],f'Harga per pulpen berturut-turut Rp6000, Rp7000, Rp8000, dan Rp9000. Yang paling rendah paket pertama.')
  r=t+2
  calc(2,'h','rasio rantai tiga kelompok',f'Banyak buku A : B = 2 : {r}, sedangkan B : C = {2*r} : 5. Jika jumlah ketiganya {4+2*r+5} × 6 buku, berapa buku C?',30,f'Samakan bagian B: A:B:C=4:{2*r}:5. Total {9+2*r} bagian, satu bagian 6 buku; C=30 buku.','buku',deltas=(-12,-6,6,12))
  target=3+t
  calc(2,'h','debit dua keran',f'Keran A mengisi bak dalam {target*6} menit dan keran B dalam {target*3} menit. Keduanya mengalir tetap ke bak kosong tanpa kebocoran. Berapa menit hingga bak penuh jika dibuka bersama?',target*2,f'Debit gabungan 1/{target*6}+1/{target*3}=1/{target*2} bak per menit, sehingga perlu {target*2} menit.','menit')
  calc(2,'h','bagian campuran yang dibuang',f'Larutan mengandung sari buah : air = 2 : 3 dengan volume {5*(t+4)} L. Sebanyak 5 L larutan homogen dikeluarkan lalu diganti 5 L air. Berapa liter sari buah tersisa?',2*(t+3),f'Sari mula-mula {2*(t+4)} L. Lima liter yang dikeluarkan mengandung 2 L sari; sisa {2*(t+3)} L. Air tambahan tidak menambah sari.','L')
  # Unit3 algebra.
  a=t+2;b=t+5;x=t+3
  add(3,'e','koefisien',f'Pada bentuk {a}x + {b}, berapa koefisien x?',a,[b,a+b,1],'Koefisien adalah faktor pengali variabel x, bukan konstanta.')
  calc(3,'e','substitusi satu variabel',f'Jika x={x}, berapa nilai {a}x + {b}?',a*x+b,f'Ganti x dengan {x}: {a}×{x}+{b}={a*x+b}.')
  add(3,'e','suku sejenis',f'Suku mana yang sejenis dengan {a}p?',f'{b}p',[f'{b}q',f'{b}p²',str(b)],'Suku sejenis memiliki variabel dan pangkat yang sama, yaitu p berpangkat satu.')
  add(3,'e','model harga',f'Satu buku berharga x rupiah. Bagaimana menyatakan harga {a} buku dan sebuah pena seharga {b*1000} rupiah?',f'{a}x + {b*1000}',[f'{a} + {b*1000}x',f'({a}+{b*1000})x',f'{a}x − {b*1000}'],'Harga buku dijumlahkan sebanyak banyak buku, lalu ditambah harga pena.')
  add(3,'e','menjumlahkan suku sejenis',f'Sederhanakan {a}y + {b}y.',f'{a+b}y',[f'{a*b}y',f'{a+b}y²',f'{a+b}'],f'Jumlahkan koefisien: ({a}+{b})y={a+b}y.')
  add(3,'e','konstanta',f'Tentukan suku konstanta pada {a}m − {b}.',-b,[b,a,a-b],'Suku tanpa variabel adalah konstanta; tanda negatif tetap melekat padanya.')
  add(3,'m','distributif positif',f'Bentuk mana yang setara dengan {a}(x + {b})?',f'{a}x + {a*b}',[f'{a}x + {b}',f'x + {a*b}',f'{a}x − {a*b}'],'Faktor di luar kurung mengalikan kedua suku di dalam kurung.')
  add(3,'m','tanda negatif pada kurung',f'Sederhanakan {a+4}x − ({a}x + {b}).',f'4x − {b}',[f'4x + {b}',f'{2*a+4}x − {b}',f'4x − {a*b}'],'Tanda minus di depan kurung mengubah tanda setiap suku di dalamnya; koefisien x lalu digabungkan.')
  calc(3,'m','substitusi dua variabel',f'Diketahui p=−{a} dan q={b}. Tentukan 2p − 3q.',-2*a-3*b,f'Ganti p dan q dengan nilainya: 2(−{a})−3({b})={-2*a}−{3*b}={-2*a-3*b}.')
  add(3,'m','keliling dalam aljabar',f'Persegi panjang memiliki panjang x+{a} cm dan lebar x cm. Bentuk kelilingnya adalah …',f'4x + {2*a} cm',[f'2x + {a} cm',f'4x + {a} cm',f'2x + {2*a} cm'],'Keliling 2×(panjang+lebar)=2×(2x+a), sehingga kedua suku dikalikan dua.')
  add(3,'m','faktorisasi sederhana',f'Bentuk faktor dari {a}x + {a*b} ialah …',f'{a}(x + {b})',[f'{a}(x + {a*b})',f'x({a} + {a*b})',f'{a}(x − {b})'],'Faktor bersama kedua suku adalah bilangan di depan x; membagi kedua suku dengannya memberi isi kurung.')
  calc(3,'m','perubahan nilai ekspresi',f'Nilai x bertambah 3. Berapa pertambahan nilai bentuk {a}x − {b}?',3*a,f'Konstanta tetap. Pertambahan nilai ekspresi {a}×3={3*a}.')
  add(3,'h','ekuivalensi untuk semua nilai',f'Klaim mana yang benar untuk setiap x: bentuk {a}(2x−3)−{b}(x−1) setara dengan …',f'{2*a-b}x + {b-3*a}',[f'{2*a-b}x + {b+3*a}',f'{2*a+b}x + {b-3*a}',f'{2*a-b}x + {3*a-b}'],f'Perluas menjadi {2*a}x−{3*a}−{b}x+{b}. Gabungkan menjadi ({2*a-b})x+({b-3*a}).',{'kind':'polynomial','lhs':[2*a-b,b-3*a],'rhs':[2*a-b,b-3*a]})
  calc(3,'h','selisih model tarif',f'Tarif A adalah {a*1000}x+{b*1000} rupiah, sedangkan tarif B {a*1000}x+{(b+4)*1000} rupiah. Nilai x menyatakan jarak. Berapa selisih tarif B dikurangi A untuk jarak berapa pun?',4000,'Suku yang memuat x sama dan saling menghilangkan. Selisih hanya konstanta: 4000 rupiah.','rupiah',deltas=(-2000,-1000,1000,2000))
  calc(3,'h','nilai gabungan tanpa menentukan variabel',f'Diketahui {a}x + {b}y = {a*b}. Berapa nilai {3*a}x + {3*b}y − {t+7}?',3*a*b-(t+7),f'Dua suku pertama adalah tiga kali bentuk yang nilainya diketahui. Hasilnya 3×{a*b}−{t+7}={3*a*b-t-7}.')
  add(3,'h','generalisasi pola batang',f'Deret persegi berdampingan dibuat dari batang. Persegi pertama memakai 4 batang; setiap persegi berikutnya berbagi satu sisi sehingga hanya menambah 3 batang. Setelah deret n persegi dibuat, {a} batang tambahan dipasang sebagai penyangga terpisah. Berapa total batang?',f'3n + {a+1}',[f'4n + {a}',f'3n + {a}',f'4n + {a+1}'],'Deret memakai 4+3(n−1)=3n+1 batang. Tambahkan banyak penyangga pada konstanta.')
  add(3,'h','parameter identitas',f'Jika {a}(x+2)+k setara dengan {a}x+{b*3} untuk semua x, berapa k?',b*3-2*a,[b*3+2*a,b*3-a,b*3],'Kembangkan kurung. Konstanta 2a+k harus sama dengan konstanta ruas kanan; kurangi 2a.')
  add(3,'h','menguji kesalahan identitas',f'Seseorang menulis {a}(x+{b})={a}x+{b}. Nilai x manakah yang dapat membuat persamaan itu benar?', 'Tidak ada nilai x',[f'x = {b}', 'Hanya x = 0', 'Semua nilai x'],f'Kurangi kedua ruas dengan {a}x. Tersisa {a*b}={b}, yang salah karena {a}>1 dan {b}≠0. Mengganti x tidak memperbaikinya.')
  add(3,'h','pengurangan dua bentuk majemuk',f'Dua bentuk P={a}x+{b} dan Q=({a+2})x−{t+1}. Tentukan 2Q−2P.',f'4x − {2*(b+t+1)}',[f'4x + {2*(b+t+1)}',f'2x − {b+t+1}',f'{4*a+4}x − {2*(b+t+1)}'],'Kalikan masing-masing bentuk dengan dua, lalu kurangkan seluruh P, termasuk konstantanya.')
  calc(3,'h','invariansi ekspresi',f'Untuk bilangan x apa pun, hitung nilai {a}(x+{b}) − ({a}−1)x − x.',a*b,f'Koefisien x adalah {a}−({a}−1)−1=0. Yang tersisa konstanta {a}×{b}={a*b}.')
  # Unit4 equations and inequalities.
  a=t+2;x=t+4;b=t+3;c=a*x+b
  calc(4,'e','persamaan penjumlahan',f'Tentukan x jika x + {b} = {x+b}.',x,'Kurangi kedua ruas dengan bilangan yang ditambahkan pada x.')
  calc(4,'e','persamaan perkalian',f'Bilangan x memenuhi {a}x = {a*x}. Berapa x?',x,f'Bagi kedua ruas dengan {a}, yang bukan nol.')
  calc(4,'e','cek solusi',f'Manakah nilai yang memenuhi x − {b} = {x-b}?',x,f'Tambahkan {b} pada kedua ruas sehingga x={x}.')
  calc(4,'e','persamaan satu tahap negatif',f'Jika x + {a} = −{b}, berapa x?',-a-b,f'Kurangi kedua ruas dengan {a}: x=−{b}−{a}={-a-b}.')
  calc(4,'e','persamaan pembagian',f'Tentukan x dari x/{a} = {b}.',a*b,f'Kalikan kedua ruas dengan {a}: x={a*b}.')
  add(4,'e','makna batas inklusif',f'Suatu nilai x paling sedikit {a+5}. Penulisan pertidaksamaannya adalah …',f'x ≥ {a+5}',[f'x > {a+5}',f'x ≤ {a+5}',f'x < {a+5}'],'Paling sedikit berarti batasnya ikut diperbolehkan dan nilainya boleh lebih besar.')
  calc(4,'m','linear dua tahap',f'Selesaikan {a}x + {b} = {c}.',x,f'Kurangi {b}, lalu bagi {a}: x=({c}−{b})/{a}={x}.')
  calc(4,'m','variabel kedua ruas',f'Nilai x memenuhi {a+3}x − {b} = {a}x + {3*x-b}. Berapa x?',x,'Pindahkan suku variabel ke satu ruas dan konstanta ke ruas lain. Selisih koefisien adalah 3.')
  calc(4,'m','kurung dalam persamaan',f'Tentukan x bila {a}(x−{b}) = {a*(x-b)}.',x,f'Bagi kedua ruas dengan {a}, lalu tambahkan {b}.')
  add(4,'m','pertidaksamaan koefisien positif',f'Selesaikan {a}x + {b} < {c}.',f'x < {x}',[f'x > {x}',f'x ≤ {x}',f'x < {c+b}'],'Kurangi kedua ruas dengan konstanta dan bagi dengan koefisien positif; arah tanda tetap.')
  add(4,'m','pertidaksamaan koefisien negatif',f'Jika −{a}x ≥ −{a*x}, maka …',f'x ≤ {x}',[f'x ≥ {x}',f'x < {x}',f'x > {x}'],'Membagi kedua ruas dengan bilangan negatif membalik arah tanda; batas tetap termasuk.')
  calc(4,'m','model umur',f'Umur kakak {a} tahun lebih tua daripada adik. Jumlah umur mereka {2*x+a} tahun. Berapa umur adik?',x,f'Misalkan umur adik x. Maka x+(x+{a})={2*x+a}; dua kali umur adik {2*x}.','tahun')
  budget=10000*(t+5);fee=7000;price=6000;ans=(budget-fee)//price
  calc(4,'h','anggaran diskret',f'Biaya tetap pengiriman Rp{fee}. Setiap buku Rp{price}. Dengan anggaran Rp{budget}, paling banyak berapa buku utuh yang dapat dibeli?',ans,f'Batas 7000+6000n≤{budget}; n≤{num(F(budget-fee,price))}. Karena n bulat, maksimum {ans}.','buku',check={'kind':'integer_bound','budget':budget,'fee':fee,'price':price,'answer':ans})
  lo=t+2;hi=t+8;vs=[z for z in range(-20,30)if 2*z+1>2*lo and 3*z-2<=3*hi-2]
  calc(4,'h','irisan dua pertidaksamaan',f'Berapa banyak bilangan bulat x yang memenuhi 2x+1>{2*lo} sekaligus 3x−2≤{3*hi-2}?',len(vs),f'Batas pertama memberi x>{num(F(2*lo-1,2))}; batas kedua x≤{hi}. Jadi x={lo}, …, {hi}, berjumlah {len(vs)}.',check={'kind':'enumeration','values':vs,'answer':len(vs)})
  calc(4,'h','persamaan pecahan dua ruas',f'Selesaikan (x−{t+1})/3 + (x+{t+3})/2 = {num(F(x-(t+1),3)+F(x+t+3,2))}.',x,'Kalikan seluruh persamaan dengan KPK penyebut, yaitu 6. Gabungkan lima suku x dan selesaikan. Substitusi kembali memastikan kedua ruas sama.')
  calc(4,'h','jumlah bilangan berurutan',f'Jumlah empat bilangan bulat berurutan ialah {4*x+6}. Berapa bilangan terkecil?',x,f'Bilangan itu n,n+1,n+2,n+3. Maka 4n+6={4*x+6}, sehingga n={x}.')
  costA=2000*(t+2);costB=costA+1000;fixedA=30000;fixedB=10000
  calc(4,'h','titik impas tarif',f'Tarif cetak A Rp30000 ditambah Rp{costA} per buku. Tarif B Rp10000 ditambah Rp{costB} per buku. Untuk berapa buku kedua tarif sama?',20,f'30000+{costA}n=10000+{costB}n. Selisih biaya tetap 20000 sama dengan 1000n, jadi n=20.','buku',deltas=(-10,-5,5,10))
  calc(4,'h','bilangan dari perubahan saldo',f'Suatu bilangan dikurangi {b}, hasilnya dikali {a}, lalu ditambah 7. Nilai akhir {a*(x-b)+7}. Berapa bilangan semula?',x,f'Balik proses: kurangi 7, bagi {a}, kemudian tambahkan {b}. Hasilnya {x}.')
  add(4,'h','persamaan tanpa solusi',f'Apa himpunan penyelesaian {a}(x+2)={a}x+{2*a+1}?','Tidak ada penyelesaian',['Semua bilangan real','Hanya x = 0','Hanya x = 1'],f'Kedua suku {a}x hilang saat dikurangkan. Tersisa {2*a}={2*a+1}, sebuah pernyataan salah.')
  bound=t+6;vs=[n for n in range(0,100)if 5*n+3<5*bound+3 and n%2==0]
  calc(4,'h','batas ketat dan paritas',f'Bilangan bulat tak negatif n memenuhi 5n+3<{5*bound+3} dan n genap. Berapa nilai n terbesar?',max(vs),f'Pertidaksamaan menyederhana menjadi n<{bound}. Bilangan genap tak negatif terbesar di bawah batas itu adalah {max(vs)}.',check={'kind':'enumeration','values':vs,'answer':max(vs)})
  # Unit5 lines, angles, triangles.
  a=25+t*5;b=40+t*3
  calc(5,'e','sudut pelurus',f'Dua sudut membentuk garis lurus. Salah satunya {a}°. Berapa besar sudut lainnya?',180-a,f'Sudut berpelurus berjumlah 180°, maka 180−{a}={180-a}°.','°')
  calc(5,'e','sudut penyiku',f'Sudut {a}° dan sudut x saling berpenyiku. Berapa x?',90-a,f'Sudut berpenyiku berjumlah 90°, sehingga x=90−{a}={90-a}°.','°')
  calc(5,'e','bertolak belakang',f'Dua garis berpotongan. Sudut di seberang sudut {b}° tepat bertolak belakang dengannya. Berapa besarnya?',b,'Sudut yang bertolak belakang sama besar.','°')
  calc(5,'e','jumlah sudut segitiga',f'Dua sudut segitiga adalah {a}° dan {b}°. Tentukan sudut ketiganya.',180-a-b,f'Jumlah sudut segitiga 180°. Kurangi dengan kedua sudut yang diketahui.','°')
  calc(5,'e','segitiga sama kaki',f'Sudut puncak segitiga sama kaki {2*a}°. Berapa besar masing-masing sudut alasnya?',90-a,f'Kedua sudut alas sama besar: (180−{2*a})/2={90-a}°.','°')
  calc(5,'e','sehadap pada garis sejajar',f'Dua garis sejajar dipotong sebuah garis transversal. Salah satu sudut {b+20}°. Berapa sudut sehadapnya?',b+20,'Pada dua garis sejajar, sudut-sudut sehadap sama besar.','°')
  calc(5,'m','sudut luar segitiga',f'Sebuah sudut luar segitiga berpelurus dengan sudut dalam di satu titik sudut. Dua sudut dalam yang tidak berdekatan dengannya {a}° dan {b}°. Berapa sudut luar tersebut?',a+b,'Sudut luar segitiga sama dengan jumlah dua sudut dalam yang tidak berdekatan dengannya.','°')
  calc(5,'m','rasio sudut segitiga',f'Sudut-sudut segitiga berbanding 1 : 2 : {t+3}. Berapa sudut terkecil?',F(180,t+6),f'Jumlah bagian {t+6}; satu bagian 180/{t+6}={num(F(180,t+6))}°.','°')
  calc(5,'m','sudut dalam sepihak',f'Pada dua garis sejajar yang dipotong transversal, sepasang sudut dalam sepihak berukuran {a+50}° dan x. Berapa x?',130-a,'Sudut dalam sepihak pada dua garis sejajar berjumlah 180°.','°')
  calc(5,'m','sudut mengelilingi titik',f'Tiga sudut mengelilingi satu titik tanpa tumpang tindih berukuran {a+40}°, {b+60}°, dan x. Berapa x?',360-(a+40)-(b+60),'Jumlah sudut satu putaran adalah 360°. Kurangi kedua sudut yang diketahui.','°')
  calc(5,'m','linear pelurus',f'Sudut {2+t}x° dan {3+t}x° berpelurus. Berapa x?',F(180,5+2*t),f'({2+t}+{3+t})x=180, sehingga x=180/{5+2*t}.')
  c=t+4;vs=[z for z in range(1,100)if abs((10+c)-c)<z<(10+c)+c]
  calc(5,'m','ketaksamaan segitiga',f'Dua sisi segitiga {c} cm dan {c+10} cm. Berapa panjang bulat terkecil yang mungkin untuk sisi ketiga?',11,f'Sisi ketiga harus lebih besar daripada selisih, yaitu 10 cm, dan lebih kecil daripada jumlah kedua sisi. Panjang bulat terkecil 11 cm.','cm',check={'kind':'enumeration','values':vs,'answer':min(vs)})
  v=20+t*2
  calc(5,'h','bisektor dan sudut luar',f'Segitiga ABC memiliki ∠A={2*v}° dan ∠B={v+10}°. Garis pembagi ∠C membentuk sudut yang sama besar. Berapa besar masing-masing bagian ∠C?',F(170-3*v,2),f'∠C=180−{2*v}−{v+10}={170-3*v}°. Karena dibagi sama besar, tiap bagian {num(F(170-3*v,2))}°.','°')
  r=t+2
  calc(5,'h','sudut luar dengan rasio',f'Sudut luar di C pada segitiga ABC adalah {20*(r+1)}°. Sudut A dan B berbanding {r} : 1. Berapa besar sudut C di dalam segitiga?',180-20*(r+1),f'Sudut luar berpelurus dengan ∠C: ∠C=180−{20*(r+1)}={180-20*(r+1)}°. Rasio A:B memberi A={20*r}°, B=20°, konsisten dengan jumlahnya.','°')
  target=30+t*2
  calc(5,'h','segitiga siku-siku dengan hubungan sudut',f'Pada segitiga siku-siku, sudut lancip terbesar {90-2*target}° lebih besar daripada sudut lancip terkecil. Berapa sudut terkecil?',target,f'Jika sudut kecil x, sudut besar x+{90-2*target}. Jumlah keduanya 90°, sehingga 2x={2*target} dan x={target}°.','°')
  base=t+5;per=3*base+3;solutions=[(x,x,per-2*x)for x in range(1,per)if per-2*x>0 and 2*x>per-2*x and per-2*x!=x]
  calc(5,'h','banyak segitiga sama kaki bulat',f'Segitiga sama kaki memiliki keliling {per} cm dan panjang sisi bulat. Segitiga sama sisi tidak dihitung. Berapa kemungkinan panjang pasangan sisi yang sama?',len(solutions),f'Misalkan pasangan sisi x dan alas {per}−2x. Syarat: alas positif dan alas<2x; keluarkan alas=x. Pasangan sisi yang mungkin: '+', '.join(str(q[0])for q in solutions)+'.',check={'kind':'enumeration','values':solutions,'answer':len(solutions)})
  coeff=t+2;x=12
  calc(5,'h','sudut bertolak belakang aljabar',f'Dua sudut bertolak belakang berukuran ({coeff+3}x−7)° dan ({coeff}x+29)°. Berapa besar sudut yang berpelurus dengan keduanya?',180-((coeff+3)*12-7),f'Samakan sudut bertolak belakang: 3x=36, jadi x=12. Sudut itu {(coeff+3)*12-7}°, sehingga pelurusnya {180-((coeff+3)*12-7)}°.','°')
  top=40+t*4
  calc(5,'h','dua sudut luar segitiga',f'Dua sudut luar segitiga, masing-masing berpelurus dengan dua sudut dalam yang berbeda, berukuran {180-top}° dan {180-(top+10)}°. Berapa sudut dalam ketiganya?',180-top-(top+10),f'Dua sudut dalam pertama {top}° dan {top+10}°. Sudut ketiga 180−{top}−{top+10}={180-2*top-10}°.','°')
  n=t+5;vs=[z for z in range(1,4*n)if abs((n+2)-n)<z<n+n+2 and z%2==0]
  calc(5,'h','banyak panjang dengan paritas',f'Dua sisi segitiga {n} cm dan {n+2} cm. Panjang sisi ketiga merupakan bilangan genap positif. Berapa banyak nilai yang mungkin?',len(vs),f'Panjang sisi ketiga harus memenuhi 2<x<{2*n+2}. Nilai genap yang boleh: '+', '.join(map(str,vs))+'.',check={'kind':'enumeration','values':vs,'answer':len(vs)})
  z=15+t*3
  calc(5,'h','penalaran sudut alas dengan tambahan',f'Sudut puncak segitiga sama kaki {z}° lebih besar daripada setiap sudut alas. Berapa sudut puncaknya?',F(180+2*z,3),f'Jika setiap sudut alas x, sudut puncak x+{z}. Maka 3x+{z}=180 dan sudut puncak (180+2×{z})/3.','°')
  # Unit6 perimeter and area.
  p=t+8;l=t+3
  calc(6,'e','keliling persegi panjang',f'Persegi panjang berukuran {p} cm × {l} cm. Berapa kelilingnya?',2*(p+l),'Keliling dua kali jumlah panjang dan lebar.','cm')
  calc(6,'e','luas persegi panjang',f'Sampul buku berbentuk persegi panjang berukuran {p+2} cm × {l+1} cm. Berapa luasnya?',(p+2)*(l+1),'Luas persegi panjang adalah panjang dikalikan lebar.','cm²')
  calc(6,'e','luas segitiga',f'Segitiga memiliki alas {2*l} cm dan tinggi tegak lurus alas {p} cm. Hitung luasnya.',l*p,f'Luas segitiga adalah setengah hasil kali alas dan tinggi: ½×{2*l}×{p}={l*p} cm².','cm²')
  calc(6,'e','sisi persegi dari keliling',f'Keliling persegi {4*(t+6)} m. Berapa panjang sisinya?',t+6,'Persegi mempunyai empat sisi sama panjang. Bagi keliling dengan empat.','m')
  calc(6,'e','satuan luas',f'Luas kebun {t+2} m². Berapa luasnya dalam cm²?',10000*(t+2),'Satu meter sama dengan 100 cm, sehingga satu meter persegi 100×100=10000 cm².','cm²',deltas=(-20000,-10000,10000,20000))
  calc(6,'e','luas jajargenjang',f'Jajargenjang memiliki alas {p} cm, tinggi {l} cm, dan sisi miring {l+2} cm. Berapa luasnya?',p*l,'Luas jajargenjang memakai alas dan tinggi tegak lurus, bukan sisi miring.','cm²')
  calc(6,'m','luas trapesium',f'Sisi sejajar trapesium {p} cm dan {p+4} cm; tingginya {2*l} cm. Berapa luasnya?',(2*p+4)*l,'Jumlah kedua sisi sejajar dikalikan tinggi, lalu dibagi dua.','cm²')
  calc(6,'m','gabungan tanpa tumpang tindih',f'Dua persegi panjang berukuran {p}×{l} cm dan {p}×2 cm disambung tanpa tumpang tindih sepanjang sisi {p} cm. Berapa luas gabungannya?',p*(l+2),'Luas gabungan sama dengan jumlah luas kedua bagian karena tidak ada tumpang tindih.','cm²')
  calc(6,'m','keliling gabungan sisi bersama',f'Dua persegi bersisi {l} cm dan {l+2} cm ditempelkan sepanjang {l} cm pada batasnya. Keduanya tidak tumpang tindih. Berapa keliling gabungan?',4*l+4*(l+2)-2*l,'Jumlahkan kedua keliling, lalu kurangi dua kali panjang sisi yang menjadi batas dalam.','cm')
  calc(6,'m','bingkai ke dalam',f'Karton persegi panjang {p+4} cm × {l+4} cm diberi bingkai selebar 2 cm ke arah dalam di keempat sisi. Berapa luas bagian tengah yang tidak tertutup?',p*l,f'Ukuran tengah berkurang 4 cm pada panjang dan lebar, menjadi {p}×{l} cm.','cm²')
  calc(6,'m','keliling dari luas dan panjang',f'Persegi panjang memiliki luas {p*l} m² dan panjang {p} m. Berapa kelilingnya?',2*(p+l),f'Lebar={p*l}/{p}={l} m. Keliling=2×({p}+{l})={2*(p+l)} m.','m')
  calc(6,'m','ubin luas habis dibagi',f'Lantai {p} m × {l} m ditutup ubin persegi bersisi 50 cm. Tanpa celah, berapa ubin utuh yang diperlukan?',4*p*l,'Setiap satu meter panjang memuat dua ubin, sehingga banyak ubin (2p)×(2l)=4pl.','ubin')
  width=t+2;P=t+12;L=t+8
  calc(6,'h','jalan luar persegi panjang',f'Taman {P} m × {L} m dikelilingi jalan selebar {width} m di luar taman. Sudut jalan ikut diisi sehingga batas luar tetap persegi panjang. Berapa luas jalan?',(P+2*width)*(L+2*width)-P*L,f'Ukuran luar {P+2*width}×{L+2*width}. Kurangi luas taman dari luas luar: {(P+2*width)*(L+2*width)}−{P*L}={(P+2*width)*(L+2*width)-P*L} m².','m²')
  calc(6,'h','luas berubah proporsional',f'Panjang persegi panjang {P} cm dan lebar {L} cm. Panjang diperbesar dua kali, sedangkan lebar dikurangi setengahnya. Berapa selisih luas baru terhadap luas semula?',0,'Faktor perubahan luas 2×½=1. Luas tetap, sehingga selisih nol.','cm²')
  cut=t+2
  calc(6,'h','potongan sudut dan keliling',f'Dari sudut lembar persegi panjang {P} cm × {L} cm dipotong persegi bersisi {cut} cm. Semua potongan berada di satu sudut dan mengikuti arah sisi. Berapa keliling bangun tersisa?',2*(P+L),f'Dua sisi luar sepanjang {cut} cm hilang, tetapi dua sisi potongan dengan jumlah panjang sama muncul. Keliling tetap {2*(P+L)} cm.','cm')
  s=t+6;area=2*s*s
  calc(6,'h','optimasi persegi panjang bulat',f'Sebuah persegi panjang memiliki keliling {4*s+2} cm. Kedua sisinya panjang bulat positif. Berapa luas terbesarnya?',s*(s+1),f'Jumlah panjang dan lebar {2*s+1}. Hasil kali terbesar terjadi pada dua bilangan yang paling dekat, yaitu {s} dan {s+1}. Luas {s*(s+1)} cm².','cm²',check={'kind':'maximum_product','sum':2*s+1,'answer':s*(s+1)})
  A=(t+4)*6;B=(t+5)*4;ov=t+3
  calc(6,'h','tumpang tindih dua bagian',f'Dua bidang berluas {A} cm² dan {B} cm² bertumpang tindih seluas {ov} cm². Berapa luas wilayah yang tertutup tepat satu bidang?',A+B-2*ov,'Luas yang tertutup tepat satu bidang mengecualikan bagian irisan dari masing-masing bidang: A+B−2×irisan.','cm²')
  k=t+2
  calc(6,'h','rasio luas dan tinggi',f'Dua segitiga memiliki tinggi sama. Alas segitiga pertama {2*k} cm dan kedua {3*k} cm. Luas gabungan keduanya {5*k*4} cm² dan tidak bertumpang tindih. Berapa tinggi bersama itu?',8,f'Jumlah luas=½×({2*k}+{3*k})×h={5*k*4}. Maka h=8 cm.','cm')
  big=t+8;small=t+2
  calc(6,'h','keliling lubang',f'Pelat persegi bersisi {big} cm mempunyai lubang persegi bersisi {small} cm sepenuhnya di tengah. Berapa jumlah panjang seluruh tepi pelat, termasuk tepi lubang?',4*(big+small),'Tepi yang dihitung mencakup keliling luar dan keliling dalam. Jumlahkan 4×sisi luar dengan 4×sisi lubang.','cm')
  pa=t+8;le=t+4;h=t+2
  calc(6,'h','luas sama keliling berbeda',f'Persegi panjang berukuran {pa} cm × {le} cm. Sebuah segitiga beralas {2*pa} cm mempunyai luas yang sama. Berapa tinggi tegak lurus segitiga itu?',le,f'½×{2*pa}×h={pa*le}, sehingga {pa}h={pa*le} dan h={le} cm.','cm')
  # Unit7 statistics.
  d=[t+2,t+5,t+5,t+7,t+11];total=sum(d)
  calc(7,'e','membaca jumlah data',f'Catatan banyak pengunjung lima hari berturut-turut adalah '+', '.join(map(str,d))+'. Berapa jumlah pengunjung kelima hari itu?',total,'Jumlahkan semua frekuensi yang dicatat.','orang')
  calc(7,'e','membaca modus',f'Data nilai '+', '.join(map(str,d))+'. Berapa modusnya?',t+5,'Modus adalah nilai yang paling sering muncul; nilai tengah yang berulang dua kali menjadi modus.')
  calc(7,'e','median lima nilai',f'Lima tinggi bibit dalam cm, setelah diurutkan, adalah '+', '.join(map(str,d))+'. Berapa mediannya?',t+5,'Untuk lima data terurut, median adalah data ketiga.','cm')
  calc(7,'e','jangkauan data',f'Data lama membaca dalam menit adalah '+', '.join(map(str,d))+'. Berapa jangkauannya?',9,f'Jangkauan=nilai terbesar−terkecil={t+11}−{t+2}=9.','menit')
  calc(7,'e','rata-rata empat data',f'Banyak buku yang dipinjam empat kelas: {t+3}, {t+5}, {t+7}, {t+9}. Berapa rata-ratanya?',t+6,'Jumlah keempat data dibagi empat.','buku')
  calc(7,'e','frekuensi dari daftar',f'Data ukuran sepatu: {t+30}, {t+31}, {t+30}, {t+32}, {t+30}, {t+31}. Berapa frekuensi ukuran {t+30}?',3,'Hitung berapa kali ukuran yang ditanyakan muncul dalam daftar.','siswa')
  calc(7,'m','nilai hilang dari rata-rata',f'Rata-rata empat nilai adalah {t+10}. Tiga nilai yang diketahui {t+8}, {t+10}, dan {t+11}. Berapa nilai keempat?',t+11,f'Total yang diperlukan 4×{t+10}={4*(t+10)}. Kurangi jumlah tiga nilai yang diketahui.')
  calc(7,'m','median genap',f'Data terurut adalah {t+2}, {t+4}, {t+7}, {t+8}, {t+12}, {t+16}. Berapa mediannya?',F(2*t+15,2),'Untuk enam data, median merupakan rata-rata data ketiga dan keempat.')
  calc(7,'m','rata-rata frekuensi',f'Skor {t+4} muncul dua kali, skor {t+6} tiga kali, dan skor {t+10} sekali. Berapa rata-rata keenam skor itu?',F(2*(t+4)+3*(t+6)+(t+10),6),'Jumlahkan hasil kali setiap nilai dengan frekuensinya, lalu bagi jumlah frekuensi, yaitu 6.')
  calc(7,'m','perubahan rata-rata',f'Lima data mempunyai rata-rata {t+12}. Setiap data ditambah {t+2}. Berapa rata-rata barunya?',2*t+14,'Jika setiap data ditambah bilangan yang sama, rata-ratanya bertambah sebesar bilangan itu.')
  calc(7,'m','persentase bagian data',f'Dari 40 peminjam buku, {4*(t+2)} meminjam buku sains. Berapa persen peminjam buku sains?',10*(t+2),f'Persentase = {4*(t+2)}/40×100% = {10*(t+2)}%.','%')
  calc(7,'m','selisih frekuensi dua kategori',f'Survei menunjukkan {t+14} siswa memilih jalan kaki, {t+8} bersepeda, dan {t+5} naik bus. Berapa lebihnya pemilih jalan kaki dibanding bersepeda?',6,'Kurangi frekuensi kedua kategori yang dibandingkan.','siswa')
  mean=t+12;new=t+14;n=t+4;x=(n+1)*new-n*mean
  calc(7,'h','data tambahan mengubah mean',f'Rata-rata {n} data adalah {mean}. Satu data baru ditambahkan sehingga rata-rata menjadi {new}. Berapa nilai data tambahan?',x,f'Total baru {(n+1)*new}; total lama {n*mean}. Selisihnya {x} adalah data tambahan.')
  N=4+t;av1=10+t;M=6+t;av2=15+t;av=F(N*av1+M*av2,N+M)
  calc(7,'h','rata-rata dua kelompok berbobot',f'Kelompok A terdiri atas {N} siswa dengan rata-rata {av1}; kelompok B {M} siswa dengan rata-rata {av2}. Berapa rata-rata gabungannya?',av,f'Total nilai {N}×{av1}+{M}×{av2}={N*av1+M*av2}; bagi {N+M}, sehingga {num(av)}.')
  base=t+3;vs=[z for z in range(base,base+13)if sorted([base,base+2,z,base+8,base+12])[2]==base+6]
  calc(7,'h','nilai hilang dari median',f'Lima data adalah {base}, {base+2}, x, {base+8}, dan {base+12}. Nilai x bilangan bulat dari {base} hingga {base+12}. Median kelima data {base+6}. Berapa x?',base+6,'Dua data diketahui berada di bawah median dan dua di atasnya. Agar data tengah sama dengan median yang diminta, x harus tepat bernilai median.',check={'kind':'enumeration','values':vs,'answer':vs[0]})
  data=[t+2,t+4,t+6,t+8];baddata=data.copy();baddata[1]+=12
  calc(7,'h','koreksi pencatatan',f'Empat hasil ukur semestinya '+', '.join(map(str,data))+f', tetapi hasil kedua salah dicatat menjadi {baddata[1]}. Berapa penurunan rata-rata setelah kesalahan diperbaiki?',3,'Satu data terlalu besar 12. Menguranginya 12 menurunkan total 12, sehingga rata-rata empat data turun 12/4=3.')
  data=[t+1,t+3,t+3,t+5,t+8];shift=3+t
  calc(7,'h','jangkauan transformasi',f'Data awal '+', '.join(map(str,data))+f'. Setiap nilai dikalikan {shift}, lalu ditambah 7. Berapa jangkauan data baru?',7*shift,'Penambahan yang sama tidak mengubah selisih terbesar-terkecil. Perkalian positif mengalikan jangkauan awal 7 dengan faktor pengali.')
  n=t+4;mean=t+10;rem=t+4
  calc(7,'h','rata-rata setelah satu data dihapus',f'{n} data mempunyai rata-rata {mean}. Satu data bernilai {rem} dihapus. Berapa rata-rata sisanya?',F(n*mean-rem,n-1),'Total semula adalah banyak data dikalikan rata-rata. Kurangi data yang dihapus, lalu bagi dengan banyak data yang tersisa.')
  base=t+2;data=[base,base+2,base+3,base+7];vs=[z for z in range(0,50)if F(sum(data)+z,5)==base+4]
  calc(7,'h','rerata dan jangkauan tambahan',f'Empat data '+', '.join(map(str,data))+f'. Ditambahkan bilangan bulat x agar rata-rata lima data {base+4}. Berapa jangkauan kelima data setelah penambahan?',max(data+vs)-min(data+vs),f'Total lima data harus {5*(base+4)}; maka x={vs[0]}. Setelah diurutkan, jangkauan {max(data+vs)}−{min(data+vs)}={max(data+vs)-min(data+vs)}.',check={'kind':'enumeration','values':vs,'answer':max(data+vs)-min(data+vs)})
  low=t+3;high=t+8;count=t+6;k=3;total=low*(count-k)+high*k
  calc(7,'h','frekuensi tak diketahui',f'Sebanyak {count} data hanya bernilai {low} atau {high}. Jumlah seluruhnya {total}. Ada berapa data yang bernilai {high}?',k,f'Jika semua bernilai {low}, total {low*count}. Kelebihan {total-low*count} berasal dari kenaikan {high-low} per data tinggi, jadi ada {k}.')
  # Unit8 probability. Each equally likely condition is explicit.
  r=t+2;b=t+4;g=t+3;N=r+b+g
  calc(8,'e','peluang warna',f'Kantong berisi {r} bola merah dan {b} bola biru yang sama ukuran. Satu bola diambil acak dengan peluang sama untuk setiap bola. Berapa peluang merah?',F(r,r+b),'Peluang merah sama dengan banyak bola merah dibagi seluruh bola.',deltas=(F(1,r+b),F(-1,r+b),1,2))
  calc(8,'e','dadu kejadian tunggal',f'Dadu adil bernomor 1–6 dilempar. Berapa peluang muncul angka {t+1}?',F(1,6),'Ada satu hasil yang diminta dari enam hasil sama mungkin.',deltas=(F(1,6),F(2,6),F(3,6),F(4,6)))
  maxn=8+2*t;ev=list(range(2,maxn+1,2))
  calc(8,'e','kartu genap',f'Kartu bernomor 1 sampai {maxn} diacak. Satu kartu dipilih dengan peluang sama. Berapa peluang mendapat nomor genap?',F(1,2),f'Ada {len(ev)} nomor genap dari {maxn} kartu; peluangnya 1/2.',deltas=(F(1,maxn),F(-1,maxn),F(1,4),F(-1,4)))
  calc(8,'e','kejadian mustahil',f'Sebuah kotak hanya memuat {r} kelereng merah dan {b} kelereng putih. Satu kelereng diambil. Berapa peluang mendapat kelereng hijau?',0,'Tidak ada kelereng hijau, sehingga kejadian itu mustahil dan peluangnya nol.',deltas=(F(1,4),F(1,2),1,2))
  calc(8,'e','frekuensi relatif',f'Dalam {20*(t+2)} lemparan koin, sisi angka muncul {8*(t+2)} kali. Berapa frekuensi relatif sisi angka?',F(2,5),'Frekuensi relatif = jumlah kemunculan dibagi banyak percobaan; hasilnya 8/20=2/5.',deltas=(F(1,10),F(-1,10),F(1,5),F(-1,5)))
  calc(8,'e','peluang kejadian pasti',f'Roda putar mempunyai {t+4} sektor sama besar, seluruhnya berwarna biru. Berapa peluang penunjuk berhenti pada biru?',1,'Semua hasil yang mungkin berwarna biru. Kejadian pasti mempunyai peluang 1.',deltas=(F(-1,4),F(-1,2),-1,F(-3,4)))
  calc(8,'m','komplemen warna',f'Kantong berisi {r} bola merah, {b} biru, dan {g} hijau, sama ukuran. Satu bola dipilih acak secara merata. Berapa peluang bola itu bukan biru?',F(r+g,N),'Bukan biru mencakup merah dan hijau. Jumlahkan keduanya dan bagi total.',deltas=(F(1,N),F(-1,N),F(2,N),F(-2,N)))
  limit=t+1
  calc(8,'m','dadu batas angka',f'Dadu adil 1–6 dilempar sekali. Berapa peluang hasilnya lebih besar daripada {limit}?',F(6-limit,6),f'Hasil yang memenuhi ada {6-limit} dari enam.',deltas=(F(1,6),F(-1,6),F(2,6),F(-2,6)))
  trials=40*(t+2);count=10*(t+2)
  calc(8,'m','prediksi berdasarkan empiris',f'Dalam {trials} percobaan, lampu indikator model menyala {count} kali. Jika frekuensi relatif itu dipakai untuk memperkirakan hasil 200 percobaan serupa berikutnya, berapa perkiraan banyak lampu menyala?',50,'Frekuensi relatif 1/4. Perkiraan 200×1/4=50, bukan jaminan jumlah tepat.','kali')
  n=10+2*t;win=t+3
  calc(8,'m','sektor sama besar',f'Roda putar mempunyai {n} sektor sama besar, {win} berlabel hadiah. Dalam 120 putaran, berapa frekuensi harapan mendapat hadiah?',F(120*win,n),'Frekuensi harapan = banyak percobaan × peluang teoretis. Nilainya boleh berupa pecahan karena merupakan rata-rata harapan.','kali')
  maxn=t+12;mult=[i for i in range(1,maxn+1)if i%3==0]
  calc(8,'m','kelipatan dalam kartu',f'Satu kartu dipilih merata dari nomor 1–{maxn}. Berapa peluang nomornya kelipatan 3?',F(len(mult),maxn),f'Nomor yang memenuhi '+', '.join(map(str,mult))+f'; peluang {len(mult)}/{maxn}.',deltas=(F(1,maxn),F(-1,maxn),F(2,maxn),F(-2,maxn)))
  calc(8,'m','gabungan percobaan empiris',f'Percobaan pertama menghasilkan {t+4} sukses dari 20 percobaan. Percobaan kedua {t+6} sukses dari 30 percobaan. Berapa frekuensi relatif sukses gabungan?',F(2*t+10,50),'Jumlahkan kemunculan sukses, lalu bagi jumlah percobaan; jangan merata-ratakan dua frekuensi relatif tanpa bobot.',deltas=(F(1,50),F(-1,50),F(3,50),F(-3,50)))
  # challenging counted sample spaces, with replacement assumptions explicitly separated.
  n=8+t;space=[(i,j)for i in range(1,n+1)for j in range(1,n+1)if i!=j];wins=[p for p in space if sum(p)%2==0]
  calc(8,'h','dua kartu tanpa pengembalian',f'Kartu bernomor 1–{n}. Dua kartu berbeda diambil berturut-turut tanpa pengembalian, setiap pilihan tersisa sama mungkin. Berapa peluang jumlah kedua nomor genap?',F(len(wins),len(space)),f'Jumlah genap terjadi bila kedua nomor sama-sama ganjil atau sama-sama genap. Dengan {((n+1)//2)} ganjil dan {n//2} genap, pasangan terurut yang memenuhi {len(wins)} dari {len(space)}.',deltas=(F(1,len(space)),F(-1,len(space)),F(2,len(space)),F(-2,len(space))),check={'kind':'sample_space','space':space,'wins':wins,'answer':str(F(len(wins),len(space)))})
  target=4+t;space=list(product(range(1,7),repeat=2));wins=[p for p in space if sum(p)==target]
  calc(8,'h','jumlah dua dadu',f'Dua dadu adil 1–6 dilempar secara independen. Berapa peluang jumlah mata dadunya {target}?',F(len(wins),36),f'Ada 36 pasangan terurut sama mungkin. Pasangan yang berjumlah {target}: '+', '.join(map(str,wins))+f'; peluangnya {len(wins)}/36.',deltas=(F(1,36),F(-1,36),F(2,36),F(-2,36)),check={'kind':'sample_space','space':space,'wins':wins,'answer':str(F(len(wins),36))})
  r=t+2;b=2*r
  calc(8,'h','menentukan isi dari peluang',f'Kantong berisi {r} bola merah dan beberapa bola biru, semua sama ukuran. Peluang merah pada satu pengambilan merata adalah 1/3. Berapa bola biru di dalamnya?',b,f'{r}/({r}+b)=1/3, sehingga total {3*r} dan bola biru {2*r}.','bola')
  r=t+2;b=t+5;k=3
  calc(8,'h','peluang setelah penambahan',f'Kotak berisi {r} tiket merah dan {b} tiket putih. Ditambahkan {k} tiket merah. Satu tiket kemudian dipilih merata. Berapa peluang mendapat merah?',F(r+k,r+b+k),'Banyak tiket merah dan total tiket sama-sama bertambah tiga. Gunakan jumlah setelah penambahan.',deltas=(F(1,r+b+k),F(-1,r+b+k),F(2,r+b+k),F(-2,r+b+k)))
  n=12+t;space=list(range(1,n+1));wins=[z for z in space if z%2==0 or z%3==0]
  calc(8,'h','gabungan kejadian beririsan',f'Satu kartu dipilih merata dari nomor 1–{n}. Berapa peluang nomornya habis dibagi 2 atau 3, termasuk yang habis dibagi keduanya?',F(len(wins),n),f'Nomor yang memenuhi: '+', '.join(map(str,wins))+f'. Kelipatan 6 dihitung sekali; peluang {len(wins)}/{n}.',deltas=(F(1,n),F(-1,n),F(2,n),F(-2,n)),check={'kind':'sample_space','space':space,'wins':wins,'answer':str(F(len(wins),n))})
  N=40+10*t;success=14+3*t;future=10
  calc(8,'h','menggabung frekuensi target',f'Dari {N} percobaan diperoleh {success} sukses. Dilakukan 10 percobaan lagi. Agar frekuensi relatif gabungan tepat {num(F(success+5,N+10))}, berapa sukses yang diperlukan dalam 10 percobaan tambahan?',5,f'Total sukses yang ditargetkan ({N}+10)×{num(F(success+5,N+10))}={success+5}. Kurangi sukses semula {success}; diperlukan 5.','sukses')
  r=t+3;b=t+2;space=list(product(range(r+b),repeat=2));wins=[z for z in space if (z[0]<r)!=(z[1]<r)]
  calc(8,'h','dua warna dengan pengembalian',f'Tas berisi {r} bola merah dan {b} bola biru sama ukuran. Dua kali pengambilan acak dilakukan; bola pertama dikembalikan dan tas diaduk sebelum pengambilan kedua. Berapa peluang mendapat dua warna berbeda?',F(len(wins),len(space)),f'Ada dua urutan: merah-biru dan biru-merah. Peluangnya 2×{r}/{r+b}×{b}/{r+b}={num(F(len(wins),len(space)))}.',deltas=(F(1,len(space)),F(-1,len(space)),F(2,len(space)),F(-2,len(space))),check={'kind':'sample_space','space':space,'wins':wins,'answer':str(F(len(wins),len(space)))})
  toss=t+3;space=list(product([0,1],repeat=toss));wins=[z for z in space if sum(z)==1]
  calc(8,'h','koin tepat satu angka',f'Koin adil dilempar {toss} kali secara independen. Berapa peluang sisi angka muncul tepat satu kali?',F(toss,2**toss),f'Ada 2^{toss}={2**toss} urutan sama mungkin. Tepat satu angka dapat menempati salah satu dari {toss} posisi, sehingga peluang {toss}/{2**toss}.',deltas=(F(1,2**toss),F(-1,2**toss),F(2,2**toss),F(-2,2**toss)),check={'kind':'sample_space','space':space,'wins':wins,'answer':str(F(toss,2**toss))})
 for n,items in BANK.items():
  assert Counter(q['difficulty']for q in items)=={'mudah':30,'sedang':30,'sulit':40},(n,Counter(q['difficulty']for q in items))
  assert len({q['prompt']for q in items})==100,n
 return BANK
if __name__=='__main__':
 bank=run();(HERE/'MATH-AUTHORING.json').write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n');print({n:len(a)for n,a in bank.items()})
