from author import *
from itertools import combinations,product
from math import comb,factorial,isqrt
for t in range(5):
 a=t+3;b=t+2
 def q(n,l,d,p,v,w,c,prob=False):calc(9,n,l,f'{d}-{t}',p,v,w,c,prob)
 def emit(n,l,items):
  for d,p,v,w,c in items:q(n,l,d,p,v,w,c)
 # 1. Eksponen dan akar; easy prerequisites selected separately where available.
 emit(1,'mudah',[
 ('akar',f'Tentukan akar kuadrat utama {a*a}.',a,'Akar utama tidak negatif dan kuadratnya harus sama dengan bilangan semula.',{'kind':'sqrt','n':a*a}),
 ('pangkat',f'Berapa hasil 2^{a} × 2²?',2**(a+2),'Basis sama dikalikan dengan menjumlahkan eksponen.',{'kind':'power','a':2,'exponent':a+2}),
 ('rasio',f'Berapa hasil 5^{a+1}/5^{a}?',5,'Kurangi eksponen karena basis sama dan tidak nol.',{'kind':'division','a':5**(a+1),'b':5**a}),
 ('nol',f'Bilangan {a+8} dipangkatkan nol. Berapa nilainya?',1,'Basis bukan nol sehingga pangkat nol bernilai satu.',{'kind':'identity','a':1}),
 ('negatif',f'Berapa nilai (−{a})³?',-a**3,'Tiga faktor negatif menghasilkan hasil negatif; tanda termasuk dalam kurung.',{'kind':'power','a':-a,'exponent':3}),
 ('notasi',f'Bentuk {a}×10³ menyatakan bilangan berapa?',a*1000,'Kalikan koefisien dengan seribu; eksponen menunjukkan banyak faktor sepuluh.',{'kind':'mul','a':a,'b':1000})])
 emit(1,'sedang',[
 ('akar-banding',f'Bilangan bulat terbesar yang lebih kecil daripada √{(a+5)**2-1} adalah berapa?',a+4,'Bilangan dalam akar terletak di antara dua kuadrat berurutan; akar belum mencapai a+5.',{'kind':'floor_sqrt','n':(a+5)**2-1}),
 ('rasional',f'Jika x=√{3*a*a}, berapa x²/3?',a*a,'Kuadrat akar utama mengembalikan bilangan dalam akar; bagi hasilnya dengan tiga.',{'kind':'division','a':3*a*a,'b':3}),
 ('resiprok',f'Berapa nilai {a}^(−1)+({a}²)^(-1)?',F(a+1,a*a),'Samakan penyebut 1/a dan 1/a² menjadi a².',{'kind':'reciprocal_sum','values':[a,a*a]}),
 ('notasi-koreksi',f'{a}×10⁴ dikalikan 4×10². Sesudah koefisien dibakukan pada 1≤k<10, berapa eksponen sepuluhnya?',7,'Koefisien 4a berada antara 12 dan 28, sehingga dibagi sepuluh dan eksponen 6 menjadi 7.',{'kind':'scientific_exponent','coefficient':4*a,'exponent':6}),
 ('persamaan-eksponen',f'3^(2x−1)=3^{2*a+3}. Berapa x?',a+2,'Basis positif bukan satu bersifat satu-ke-satu, sehingga 2x−1=2a+3.',{'kind':'affine_inverse','m':2,'b':-1,'y':2*a+3}),
 ('campur',f'Hitung (√{a*a}+√{(a+1)**2})².',(2*a+1)**2,'Masing-masing akar adalah a dan a+1, lalu jumlahnya baru dikuadratkan.',{'kind':'power','a':2*a+1,'exponent':2})])
 emit(1,'sulit',[
 ('kuadrat-himpun',f'Dari bilangan 1 sampai {30*a}, berapa kuadrat sempurna yang akarnya bukan kelipatan 3?',sum(k*k<=30*a and k%3!=0 for k in range(1,isqrt(30*a)+1)),'Hitung akar bulat yang kuadratnya dalam batas, kemudian keluarkan akar kelipatan tiga.',{'kind':'square_root_filter','maximum':30*a,'mod':3}),
 ('kuadrat-beda',f'Bilangan bulat positif x>y memiliki x²−y²={8*a} dan x−y=2. Berapa nilai xy?',4*a*a-1,'x+y=4a, sehingga x=2a+1 dan y=2a−1. Hasil kali 4a²−1.',{'kind':'square_difference_product','difference':8*a,'gap':2}),
 ('satuan',f'Apa digit satuan 3^{30+t}+7^{30+t}?',(pow(3,30+t,10)+pow(7,30+t,10))%10,'Gunakan pola pangkat modulo 10 pada kedua suku, lalu ambil digit satuan jumlah.',{'kind':'sum_modular','terms':[[3,30+t],[7,30+t]],'mod':10}),
 ('akar-distribusi',f'x=√{2*a*a}, y=√{2*(a+2)**2}. Berapa (x+y)²?',2*(2*a+2)**2,'Jumlah akar adalah (2a+2)√2; kuadratnya 2(2a+2)². Akar jumlah tidak boleh dipisah sembarangan.',{'kind':'power_times','base':2*a+2,'exponent':2,'factor':2}),
 ('kuadrat-interval',f'Ada berapa bilangan bulat n dengan {a}≤√n<{a+3}?',(a+3)**2-a*a,'Kuadratkan batas nonnegatif: a²≤n<(a+3)². Rentang inklusif kiri dan eksklusif kanan memiliki selisih sebanyak itu.',{'kind':'integer_count','lo':a*a,'hi':(a+3)**2-1}),
 ('produk-basis',f'4^x=2^{2*a} dan 8^y=2^{3*a+3}. Berapa x+y?',2*a+1,'Ubah basis menjadi 2. Diperoleh x=a dan y=a+1, sehingga jumlah 2a+1.',{'kind':'add','a':a,'b':a+1}),
 ('eksponen-hemat',f'Satu lembar dilipat sehingga jumlah lapis selalu dua kali lipat tiap langkah pada model ideal. Setelah {a} langkah ada 2^{a} lapis. Berapa langkah tambahan agar lapis menjadi 8 kali jumlah itu?',3,'Delapan sama dengan 2³. Faktor kelipatan menentukan tambahan langkah, bukan jumlah lapis awal.',{'kind':'identity','a':3}),
 ('akar-batas',f'Berapa bilangan bulat x dengan |x|<{a+3} dan x²≥{a*a}?',6,'Nilai mutlak yang boleh adalah a,a+1,a+2. Masing-masing memiliki dua tanda dan tidak nol.',{'kind':'signed_square_count','low':a*a,'upper_abs':a+3})])
 # 2. Pengayaan transisi persamaan kuadrat; koefisien sederhana, asumsi real eksplisit.
 emit(2,'mudah',[
 ('faktor-akar',f'(x−{a})(x−{a+2})=0. Berapa akar yang lebih kecil?',a,'Hasil kali nol berarti salah satu faktor nol; dua akar a dan a+2.',{'kind':'quadratic_stat','coeff':[1,-2*a-2,a*(a+2)],'stat':'min'}),
 ('akar-negatif',f'(x+{a})(x−2)=0. Berapa akar negatifnya?',-a,'Faktor x+a nol pada x=−a, sedangkan faktor kedua memberi 2.',{'kind':'quadratic_stat','coeff':[1,a-2,-2*a],'stat':'min'}),
 ('jumlah-akar',f'Persamaan x²−{2*a+1}x+{a*(a+1)}=0 mempunyai dua akar. Berapa jumlahnya?',2*a+1,'Dari faktor (x−a)(x−a−1), jumlah akar 2a+1; dapat pula memakai −b/a.',{'kind':'quadratic_stat','coeff':[1,-2*a-1,a*(a+1)],'stat':'sum'}),
 ('produk-akar',f'Akar persamaan (x−{a})(x+2)=0 adalah r dan s. Berapa rs?',-2*a,'Akar a dan −2 memiliki hasil kali −2a, sesuai suku tetap persamaan monik.',{'kind':'quadratic_stat','coeff':[1,2-a,-2*a],'stat':'product'}),
 ('akar-nol',f'x(x−{a})=0. Berapa akar selain nol?',a,'Selain x=0, faktor kedua nol ketika x=a.',{'kind':'identity','a':a}),
 ('kembar',f'(x−{a})²=0. Ada berapa nilai x real berbeda yang memenuhi?',1,'Akar ganda tetap satu nilai berbeda, yaitu a; kemultiplikasian tidak sama dengan banyak nilai.',{'kind':'quadratic_stat','coeff':[1,-2*a,a*a],'stat':'count'})])
 emit(2,'sedang',[
 ('akar-kuadrat',f'x²={a*a}. Berapa jumlah kuadrat semua akar real berbeda?',2*a*a,'Ada akar a dan −a; masing-masing kuadrat a². Jangan hanya mengambil akar utama.',{'kind':'quadratic_stat','coeff':[1,0,-a*a],'stat':'square_sum'}),
 ('substitusi-parameter',f'x²−{a+4}x+k=0 mempunyai akar x=2. Berapa k?',2*a+4,'Masukkan x=2: 4−2(a+4)+k=0, sehingga k=2a+4.',{'kind':'quadratic_missing_constant','root':2,'b':-a-4}),
 ('luas-persegi',f'Persegi panjang luas {a*(a+3)} cm² mempunyai panjang 3 cm lebih dari lebar. Berapa lebarnya?',a,'Lebar positif memenuhi w(w+3)=a(a+3). Faktorisasi memberi w=a atau w=−a−3; ukuran negatif ditolak.',{'kind':'rectangle_from_area','area':a*(a+3),'difference':3}),
 ('discriminant',f'Berapa diskriminan persamaan x²−{2*a}x+{a*a-4}=0? Gunakan D=b²−4ac.',16,'D=4a²−4(a²−4)=16. Rumus yang diberikan perlu memakai tanda b dengan benar.',{'kind':'discriminant','coeff':[1,-2*a,a*a-4]}),
 ('nilai-akar',f'Akar persamaan (x−{a})(x−{a+3})=0 adalah r<s. Berapa s−r?',3,'Akar a dan a+3 berjarak 3; bukan selisih kuadrat atau jumlah akar.',{'kind':'quadratic_stat','coeff':[1,-2*a-3,a*(a+3)],'stat':'gap'}),
 ('jumlah-kebalikan',f'Akar r,s dari x²−{a+2}x+{2*a}=0 tidak nol. Berapa 1/r+1/s?',F(a+2,2*a),'Gunakan (r+s)/(rs). Jumlah a+2 dan hasil kali 2a, sehingga tidak perlu mencari akar satu per satu.',{'kind':'quadratic_stat','coeff':[1,-a-2,2*a],'stat':'reciprocal_sum'})])
 emit(2,'sulit',[
 ('kuadrat-akar',f'Akar r,s dari x²−{2*a+1}x+{a*(a+1)}=0. Berapa r²+s²?',2*a*a+2*a+1,'r²+s²=(r+s)²−2rs. Gunakan jumlah dan hasil kali tanpa membulatkan akar.',{'kind':'quadratic_stat','coeff':[1,-2*a-1,a*(a+1)],'stat':'square_sum'}),
 ('interval-solusi',f'Ada berapa bilangan bulat x yang memenuhi (x−{a})(x−{a+6})<0?',5,'Hasil kali negatif ketika x di antara dua akar secara ketat; nilai a+1 sampai a+5 berjumlah lima.',{'kind':'negative_product_count','roots':[a,a+6]}),
 ('syarat-akar-kembar',f'Persamaan x²−{2*a}x+k=0 mempunyai akar real kembar. Berapa k?',a*a,'Akar kembar membutuhkan D=0: (2a)²−4k=0. Jadi k=a².',{'kind':'double_root_constant','b':-2*a}),
 ('akar-bulat-positif',f'Persamaan x²−{2*a+3}x+k=0 mempunyai dua akar bulat positif berbeda. Berapa nilai k terbesar yang mungkin?',(a+1)*(a+2),'Jumlah dua akar tetap ganjil 2a+3. Hasil kali terbesar tercapai pada pasangan positif berbeda paling dekat: a+1 dan a+2.',{'kind':'max_distinct_root_product','sum':2*a+3}),
 ('luas-jalur',f'Persegi bersisi {a+4} cm diberi bingkai di bagian dalam dengan lebar seragam w. Daerah tengah luas {a*a} cm². Berapa w?',2,'Sisi tengah a+4−2w harus positif dan kuadratnya a². Sisi positif a memberi w=2; akar negatif tidak layak.',{'kind':'inner_frame','outer':a+4,'innerarea':a*a}),
 ('kuadrat-resiprok',f'x+1/x={a}, x real bukan nol. Berapa x²+1/x²?',a*a-2,'Kuadrat hubungan memberi x²+2+1/x²=a². Kurangi dua; a≥3 memungkinkan x real.',{'kind':'square_minus_two','value':a}),
 ('akar-dalam-batas',f'Persamaan (x−{a})(x+{a+1})=0. Berapa akar yang berada pada interval −{a}≤x≤{a}?',1,'Akar positif a termasuk batas. Akar −a−1 lebih kecil dari batas kiri dan tidak dihitung.',{'kind':'roots_in_interval','coeff':[1,1,-a*(a+1)],'lo':-a,'hi':a}),
 ('ekstraneous',f'Untuk x real, √(x+{a})=x−{a}. Berapa banyak solusi yang mungkin berada pada x<{a}?',0,'Ruas kiri tidak negatif, sehingga ruas kanan x−a harus ≥0. Semua x<a gugur sebelum pengkuadratan.',{'kind':'identity','a':0})])
 # 3. Pengayaan fungsi kuadrat: puncak, simetri, domain dan model maksimum.
 emit(3,'mudah',[
 ('nilai',f'f(x)=x²+{a}. Berapa f(2)?',a+4,'Ganti x dengan 2 dan kuadratkan sebelum menambahkan konstanta.',{'kind':'quadratic_eval','coeff':[1,0,a],'x':2}),
 ('minimum',f'f(x)=(x−{a})²+3 untuk x real. Berapa nilai minimumnya?',3,'Kuadrat selalu tidak negatif; nilai 0 tercapai pada x=a, sehingga minimum 3.',{'kind':'vertex_value','coeff':[1,-2*a,a*a+3]}),
 ('sumbu',f'Grafik y=(x−{a})² mempunyai sumbu simetri x=k. Berapa k?',a,'Bentuk kuadrat berpusat pada x=a; dua titik dengan jarak sama darinya memiliki nilai y sama.',{'kind':'vertex_x','coeff':[1,-2*a,a*a]}),
 ('potong-y',f'y=x²−{a}x+{a+2}. Berapa ordinat perpotongan dengan sumbu y?',a+2,'Pada sumbu y, x=0. Dua suku yang mengandung x menjadi nol.',{'kind':'quadratic_eval','coeff':[1,-a,a+2],'x':0}),
 ('terbuka',f'y=−x²+{a} memiliki nilai terbesar berapa?',a,'Karena −x²≤0, nilai terbesar dicapai pada x=0 dan bernilai a.',{'kind':'vertex_value','coeff':[-1,0,a]}),
 ('simetris',f'f(x)=(x−{a})². Jika x={a+2}, berapa f(x)?',4,'Jarak masukan ke pusat simetri 2; kuadratnya 4.',{'kind':'quadratic_eval','coeff':[1,-2*a,a*a],'x':a+2})])
 emit(3,'sedang',[
 ('puncak',f'y=x²−{2*a}x+{a*a+5}. Berapa jumlah koordinat titik puncaknya?',a+5,'Lengkapi kuadrat menjadi (x−a)²+5. Titik puncak (a,5), sehingga jumlah koordinat a+5.',{'kind':'vertex_sum','coeff':[1,-2*a,a*a+5]}),
 ('range-terbatas',f'f(x)=(x−{a})² pada domain {a-2}≤x≤{a+3}. Berapa nilai maksimum?',9,'Bandingkan jarak kedua batas ke pusat a. Jarak terbesar 3, sehingga maksimum 9.',{'kind':'quadratic_interval_max','coeff':[1,-2*a,a*a],'lo':a-2,'hi':a+3}),
 ('dua-nol',f'Grafik y=(x−{a})(x−{a+4}) memotong sumbu x pada dua titik. Berapa jarak kedua titik?',4,'Kedua titik mempunyai ordinat nol dan absis a serta a+4. Jaraknya selisih absis 4.',{'kind':'root_gap','coeff':[1,-2*a-4,a*(a+4)]}),
 ('cermin-parabola',f'f(x)=(x−{a})²+1. Diketahui f(p)=f({a+3}) dan p≠{a+3}. Berapa p?',a-3,'Masukan berjarak sama pada dua sisi sumbu simetri a: a+3 dan a−3.',{'kind':'reflected_input','center':a,'input':a+3}),
 ('translasi-vertikal',f'y=x²−{2*a}x+{a*a} digeser turun 4 satuan. Berapa nilai minimum grafik baru?',-4,'Grafik semula (x−a)² berminimum 0; pergeseran turun 4 mengubah minimum menjadi −4.',{'kind':'identity','a':-4}),
 ('luas-model',f'Persegi panjang berpagar dengan keliling {4*a} m mempunyai lebar x. Luas L=x({2*a}−x). Berapa L saat x={a-1}?',a*a-1,'Substitusi memberi (a−1)(a+1)=a²−1. Domain ukuran positif tetap terpenuhi.',{'kind':'quadratic_eval','coeff':[-1,2*a,0],'x':a-1})])
 emit(3,'sulit',[
 ('maksimum-bulat',f'Dua bilangan bulat positif x,y berjumlah {2*a+1}. Berapa hasil kali terbesar?',a*(a+1),'Model x(2a+1−x) berpuncak pada setengah ganjil. Dua pilihan bulat terdekat a dan a+1 memberi maksimum a(a+1).',{'kind':'max_product','sum':2*a+1}),
 ('parameter-puncak',f'f(x)=x²−{2*a}x+k mempunyai nilai minimum 7. Berapa k?',a*a+7,'Lengkapi kuadrat: f=(x−a)²+k−a². Syarat minimum 7 memberi k=a²+7.',{'kind':'add','a':a*a,'b':7}),
 ('integer-below',f'Ada berapa masukan bulat x yang membuat (x−{a})²<16?',7,'Jarak bulat dari pusat kurang dari 4, yaitu −3 sampai 3. Ada tujuh masukan.',{'kind':'quadratic_integer_below','center':a,'limit':16}),
 ('dua-kondisi',f'f(x)=x²+bx+c, f(0)={a}, dan f(1)={a+3}. Berapa nilai f(2)?',a+8,'c=a dan 1+b+a=a+3 memberi b=2. Maka f(2)=4+4+a.',{'kind':'quadratic_from_values','f0':a,'f1':a+3,'x':2}),
 ('dinding-pagar',f'Tiga sisi kebun persegi panjang dipagari; sisi keempat menempel dinding. Pagar tersedia {4*a} m. Jika lebar tegak lurus dinding x, luas x({4*a}−2x). Berapa luas maksimum dalam m²?',2*a*a,'Model luas =−2(x−a)²+2a². Lebar a dan panjang 2a layak, sehingga maksimum 2a².',{'kind':'three_side_garden','fence':4*a}),
 ('interval-min',f'f(x)=(x−{a+4})²+2 pada domain 0≤x≤{a}. Berapa nilai minimum?',18,'Puncak berada di luar domain di kanan. Masukan terdekat yang diizinkan x=a, jaraknya 4, sehingga nilai 18.',{'kind':'quadratic_interval_min','coeff':[1,-2*(a+4),(a+4)**2+2],'lo':0,'hi':a}),
 ('tinggi-model',f'Model ketinggian h(t)=−t²+{2*a}t+1, untuk 0≤t≤{2*a}. Berapa selisih tinggi maksimum dengan h(0)?',a*a,'Puncak pada t=a dengan h=a²+1; kurangi tinggi awal 1. Ini model matematika, bukan spesifikasi gerak nyata.',{'kind':'vertex_minus_initial','coeff':[-1,2*a,1]}),
 ('garis-parabola',f'y=x² dan y={a}x memotong pada dua titik. Berapa jumlah semua absis perpotongannya?',a,'x²=ax memberi x(x−a)=0. Absis 0 dan a berjumlah a.',{'kind':'quadratic_stat','coeff':[1,-a,0],'stat':'sum'})])
 # 4. Kesebangunan/kongruensi.
 emit(4,'mudah',[
 ('rasio',f'Dua segitiga sebangun memiliki sisi bersesuaian {a} dan {2*a} cm. Jika sisi lain pada segitiga kecil 5 cm, berapa sisi pasangannya?',10,'Faktor panjang 2 diterapkan pada sisi bersesuaian, bukan pada sudut.',{'kind':'similar_side','side':5,'original':a,'image':2*a}),
 ('keliling',f'Bangun B merupakan pembesaran bangun A dengan faktor 3. Keliling A={a+7} cm. Berapa keliling B?',3*(a+7),'Semua sisi dikalikan faktor sama sehingga keliling juga dikalikan tiga.',{'kind':'mul','a':3,'b':a+7}),
 ('luas',f'Dua persegi bersisi {a} cm dan {2*a} cm. Berapa rasio luas besar terhadap kecil?',4,'Faktor panjang dua memberi faktor luas empat.',{'kind':'identity','a':4}),
 ('sudut',f'Segitiga ABC sebangun DEF, dengan A↔D dan B↔E. Jika sudut A={30+a}°, berapa sudut D?',30+a,'Sudut bersesuaian pada bangun sebangun sama besar.',{'kind':'identity','a':30+a}),
 ('skala',f'Gambar benda berskala 1:{a}. Panjang pada gambar 4 cm. Berapa panjang sebenarnya?',4*a,'Panjang nyata sama dengan ukuran gambar dikalikan penyebut skala.',{'kind':'mul','a':4,'b':a}),
 ('kongruen',f'Dua segitiga kongruen memiliki sisi bersesuaian x dan {a+5} cm. Berapa x?',a+5,'Kongruensi mempertahankan bentuk dan ukuran sehingga sisi bersesuaian sama panjang.',{'kind':'identity','a':a+5})])
 emit(4,'sedang',[
 ('luas-skala',f'Dua segitiga sebangun memiliki perbandingan sisi 2:3. Luas kecil {4*a} cm². Berapa luas besar?',9*a,'Perbandingan luas 4:9; luas besar 4a×9/4=9a.',{'kind':'similar_area_fraction','area':4*a,'small':2,'large':3}),
 ('sejajar',f'D pada AB, E pada AC, dan DE sejajar BC. AD={a}, DB={2*a}, BC=12 cm. Berapa DE?',4,'AD/AB=a/(3a)=1/3. Kesebangunan memberi DE=12/3=4.',{'kind':'similar_side','side':12,'original':3*a,'image':a}),
 ('tinggi',f'Bayangan tiang {a} m sepanjang {2*a} m. Bayangan pohon pada saat yang sama 18 m, pada tanah datar dengan sinar sejajar. Berapa tinggi pohon?',9,'Rasio tinggi terhadap bayangan 1:2. Terapkan pada bayangan pohon; model memenuhi kesebangunan.',{'kind':'similar_side','side':18,'original':2*a,'image':a}),
 ('perimeter-diff',f'Dua segitiga sebangun berskala kecil:besar=1:2. Keliling keduanya berjumlah {9*a} cm. Berapa keliling kecil?',3*a,'Jika kecil P, besar 2P. Jumlah 3P=9a memberi P=3a.',{'kind':'division','a':9*a,'b':3}),
 ('faktor-dari-luas',f'Bangun sebangun mempunyai luas {a*a} dan {9*a*a} cm². Berapa faktor panjang kecil ke besar?',3,'Faktor panjang adalah akar rasio luas: √9=3.',{'kind':'identity','a':3}),
 ('proporsi-urut',f'ABC sebangun DEF dengan A↔D,B↔E,C↔F. AB={a}, BC={a+2}, DE={3*a}. Berapa EF?',3*(a+2),'AB sesuai DE memberi faktor tiga; BC sesuai EF, sehingga EF=3(a+2).',{'kind':'similar_side','side':a+2,'original':a,'image':3*a})])
 emit(4,'sulit',[
 ('luas-di-dalam',f'DE sejajar BC dalam segitiga ABC, dengan AD:DB=2:1. Luas ABC={9*a} cm². Berapa luas daerah di luar ADE tetapi di dalam ABC?',5*a,'AD/AB=2/3 sehingga luas ADE=4/9 luas ABC=4a. Sisanya 9a−4a=5a.',{'kind':'nested_triangle_area','whole':9*a,'num':2,'den':3}),
 ('luas-ke-keliling',f'Dua segitiga sebangun luasnya berbanding 4:9. Selisih keliling {a} cm. Berapa jumlah kelilingnya?',5*a,'Rasio keliling 2:3. Selisih satu bagian a, sehingga jumlah lima bagian 5a.',{'kind':'mul','a':5,'b':a}),
 ('bisektor-model',f'D pada BC. Diketahui AB:AC=2:3 dan AD membagi sudut A sama besar. Untuk latihan ini, gunakan BD/DC=AB/AC. Jika BC={5*a}, berapa BD?',2*a,'Rasio BD:DC=2:3, total lima bagian. BD mengambil dua bagian dari BC.',{'kind':'division_times','total':5*a,'num':2,'den':5}),
 ('sisi-sama-perimeter',f'Segitiga kecil bersisi {a}, {a+1}, {a+2} cm. Segitiga besar sebangun memiliki keliling {9*a+9} cm. Berapa sisi terbesarnya?',3*(a+2),'Keliling kecil 3a+3; faktor pembesaran tiga. Sisi terbesar a+2 ikut dikalikan tiga.',{'kind':'similar_side','side':a+2,'original':3*a+3,'image':9*a+9}),
 ('dua-skala',f'Segitiga A ke B diperbesar 3/2, lalu B ke C diperkecil 2/3. Luas A={a+10} cm². Berapa luas C?',a+10,'Faktor panjang gabungan satu, sehingga faktor luas juga satu. Dua perubahan tidak dijumlahkan.',{'kind':'identity','a':a+10}),
 ('kongruensi-luas',f'Dua segitiga kongruen masing-masing mempunyai alas {2*a} cm dan tinggi 3 cm. Digabung tanpa tumpang tindih. Berapa luas gabungannya?',6*a,'Luas tiap segitiga 1/2×2a×3=3a. Dua luas berjumlah 6a, tanpa menganggap bentuk gabungan tertentu.',{'kind':'mul','a':6,'b':a}),
 ('rasio-panjanglebar',f'Foto asli {3*a}×{2*a} cm diperkecil tanpa mengubah proporsi sehingga lebarnya menjadi {a} cm. Berapa panjang barunya?',F(3*a,2),'Lebar turun dari 2a ke a, faktor setengah; panjang 3a menjadi 3a/2.',{'kind':'similar_side','side':3*a,'original':2*a,'image':a}),
 ('congruence-counter',f'Dua segitiga masing-masing bersudut 40°,60°,80°. Satu memiliki sisi terpanjang {a+5} cm; sisi terpanjang segitiga lain dua kali itu. Berapa faktor panjang pertama ke kedua?',2,'Sudut sama membuktikan kesebangunan, bukan ukuran sama. Data sisi terpanjang memberi faktor dua dan menunjukkan tidak kongruen.',{'kind':'identity','a':2})])
 # 5. Koefisien π dipakai bila diminta eksplisit; ukuran dan jenis permukaan disebut.
 emit(5,'mudah',[
 ('keliling',f'Lingkaran berjari-jari {a} cm mempunyai keliling kπ cm. Berapa k?',2*a,'Keliling 2πr; koefisien π adalah 2r.',{'kind':'circle_coefficient','measure':'circumference','r':a}),
 ('luas',f'Lingkaran berjari-jari {a} cm mempunyai luas kπ cm². Berapa k?',a*a,'Luas πr²; angka yang diminta adalah kuadrat jari-jari.',{'kind':'circle_coefficient','measure':'area','r':a}),
 ('tabung-volume',f'Tabung berjari-jari {a} cm dan tinggi 4 cm mempunyai volume kπ cm³. Berapa k?',4*a*a,'Volume tabung πr²h; kalikan kuadrat jari-jari dengan tinggi.',{'kind':'cylinder_coefficient','measure':'volume','r':a,'h':4}),
 ('selimut',f'Tabung berjari-jari 2 cm dan tinggi {a} cm memiliki luas selimut kπ cm². Berapa k?',4*a,'Selimut 2πrh tidak mencakup alas dan tutup.',{'kind':'cylinder_coefficient','measure':'lateral','r':2,'h':a}),
 ('bola',f'Bola berjari-jari {a} cm mempunyai luas permukaan kπ cm². Gunakan L=4πr². Berapa k?',4*a*a,'Masukkan jari-jari ke rumus yang diberikan; jangan memakai rumus volume.',{'kind':'sphere_coefficient','measure':'area','r':a}),
 ('diameter',f'Diameter lingkaran {2*a} cm. Berapa jari-jarinya?',a,'Jari-jari setengah diameter, bukan dua kali diameter.',{'kind':'division','a':2*a,'b':2})])
 emit(5,'sedang',[
 ('kerucut',f'Kerucut berjari-jari {a} cm dan tinggi 6 cm mempunyai volume kπ cm³. Berapa k?',2*a*a,'Volume kerucut sepertiga πr²h; tinggi tegak berbeda dari garis pelukis.',{'kind':'cone_volume_coefficient','r':a,'h':6}),
 ('tabung-total',f'Tabung tertutup berjari-jari {a} cm dan tinggi 5 cm mempunyai luas total kπ cm². Berapa k?',2*a*a+10*a,'Jumlahkan dua alas 2πr² dan selimut 2πrh.',{'kind':'cylinder_coefficient','measure':'total','r':a,'h':5}),
 ('busur',f'Juring 90° pada lingkaran berjari-jari {2*a} cm mempunyai panjang busur kπ cm. Berapa k?',a,'Busur seperempat keliling: 90/360×2π×2a=aπ.',{'kind':'arc_coefficient','r':2*a,'angle':90}),
 ('juring',f'Juring 120° berjari-jari {3*a} cm memiliki luas kπ cm². Berapa k?',3*a*a,'Luas juring sepertiga luas lingkaran berjari-jari 3a.',{'kind':'sector_coefficient','r':3*a,'angle':120}),
 ('bola-volume',f'Bola berjari-jari 3 cm mempunyai volume kπ cm³. Berapa k? Gunakan V=4πr³/3; dalam varian ini benda ditempatkan di kotak sisi {a+6} cm.',36,'Volume bergantung jari-jari bola, bukan ukuran kotak selama tidak menanyakan ruang sisa.',{'kind':'sphere_coefficient','measure':'volume','r':3}),
 ('tinggi-tabung',f'Tabung berjari-jari {a} cm mempunyai volume {7*a*a}π cm³. Berapa tingginya?',7,'Bagi volume dengan luas alas πa²; faktor π dan a² saling menghilangkan.',{'kind':'division','a':7*a*a,'b':a*a})])
 emit(5,'sulit',[
 ('rongga-tabung',f'Tabung luar berjari-jari {a+1} cm dan tinggi 4 cm diberi rongga silinder tembus berjari-jari {a} cm. Volume bahan kπ cm³. Berapa k?',4*(2*a+1),'Kurangi dua volume dengan tinggi sama: 4((a+1)²−a²)π. Ini volume bahan, bukan luas permukaan dalam.',{'kind':'hollow_cylinder_coefficient','outer':a+1,'inner':a,'h':4}),
 ('hemisfer-tertutup',f'Setengah bola berjari-jari {a} cm ditutup bidang lingkaran alas. Luas total kπ cm². Berapa k?',3*a*a,'Permukaan lengkung setengah bola 2πr² ditambah alas πr² memberi 3πr².',{'kind':'hemisphere_closed_coefficient','r':a}),
 ('gabung-kerucut',f'Tabung tinggi 4 cm dan kerucut tinggi 3 cm mempunyai jari-jari sama {a} cm, digabung pada satu alas penuh. Volume gabungan kπ cm³. Berapa k?',5*a*a,'Volume tabung 4a²π dan kerucut a²π. Karena tidak tumpang tindih isi, jumlahnya 5a²π.',{'kind':'cylinder_cone_volume','r':a,'cylinder_h':4,'cone_h':3}),
 ('kerucut-selimut',f'Kerucut mempunyai jari-jari {3*a} cm dan tinggi {4*a} cm. Luas selimut kπ cm². Berapa k?',15*a*a,'Garis pelukis √((3a)²+(4a)²)=5a. Selimut πrs=15a²π; tinggi bukan garis pelukis.',{'kind':'cone_lateral_coefficient','r':3*a,'h':4*a}),
 ('faktor-volume',f'Sebuah bola berjari-jari {a} cm diperbesar sehingga jari-jari tiga kali semula. Berapa rasio volume baru terhadap volume lama?',27,'Volume berskala pangkat tiga rasio panjang; 3³=27, bukan 9.',{'kind':'power','a':3,'exponent':3}),
 ('air-bola',f'Bola berjari-jari 3 cm tercelup penuh dalam tabung berjari-jari {a+3} cm, tanpa tumpah. Berapa kenaikan tinggi air dalam cm?',F(36,(a+3)**2),'Volume bola 36π. Kenaikan tinggi sama dengan volume itu dibagi luas alas π(a+3)².',{'kind':'sphere_cylinder_rise','sphere_r':3,'cylinder_r':a+3}),
 ('juring-keliling',f'Juring 90° berjari-jari {2*a} cm memiliki keliling berupa dua radius ditambah busur. Jika π=22/7, berapa kelilingnya dalam cm?',F(4*a)+F(22*a,7),'Dua radius berjumlah 4a dan busur seperempat keliling aπ. Keliling juring tidak sama dengan panjang busur saja.',{'kind':'sector_perimeter','r':2*a,'angle':90,'pi':'22/7'}),
 ('rasio-tinggi',f'Dua tabung bervolume sama. Jari-jari A dua kali B; tinggi A={a} cm. Berapa tinggi B?',4*a,'Luas alas A empat kali B. Agar volume sama, tinggi B empat kali A.',{'kind':'mul','a':4,'b':a})])
 # 6. Transformasi dan koordinat.
 emit(6,'mudah',[
 ('geser-x',f'P=({a},4) digeser (−2,3). Berapa absis bayangannya?',a-2,'Komponen mendatar translasi hanya ditambahkan pada absis.',{'kind':'sub','a':a,'b':2}),
 ('cermin-y',f'P=({a},−3) dicerminkan pada sumbu y. Berapa absis bayangannya?',-a,'Pencerminan sumbu y mengubah tanda absis, mempertahankan ordinat.',{'kind':'mul','a':-1,'b':a}),
 ('putar-180',f'P=({a},2) diputar 180° berpusat O. Berapa ordinat bayangannya?',-2,'Putaran 180° membawa (x,y) ke (−x,−y).',{'kind':'identity','a':-2}),
 ('dilatasi',f'P=({a},1) didilatasi faktor 3 berpusat O. Berapa absis bayangannya?',3*a,'Dilatasi berpusat O mengalikan kedua koordinat dengan faktor.',{'kind':'mul','a':3,'b':a}),
 ('jarak',f'A=(0,0), B=({a},0). Keduanya dicerminkan pada sumbu x. Berapa jarak kedua bayangan?',a,'Kedua titik pada sumbu x tetap dan jaraknya a.',{'kind':'identity','a':a}),
 ('titik-tengah',f'A=({a},2), B=({a+4},6). Berapa absis titik tengah AB?',a+2,'Absis titik tengah adalah rata-rata kedua absis.',{'kind':'division','a':2*a+4,'b':2})])
 emit(6,'sedang',[
 ('rotasi90',f'P=({a},−4) diputar 90° berlawanan jarum jam terhadap O. Berapa jumlah koordinat hasilnya?',a+4,'Aturan (x,y)→(−y,x) memberi (4,a).',{'kind':'transform_sum','point':[a,-4],'operations':[['rotate90']]}),
 ('cermin-garis',f'P=({a},2) dicerminkan pada garis y=x. Berapa ordinat hasilnya?',a,'Pencerminan y=x menukar absis dan ordinat.',{'kind':'identity','a':a}),
 ('pusat',f'P=({a},4) didilatasi faktor 2 berpusat C=(1,1). Berapa ordinat bayangannya?',7,'Ordinat baru 1+2(4−1)=7, bukan 2×4 karena pusat bukan O.',{'kind':'identity','a':7}),
 ('translasi-hilang',f'P=({a},2) ditranslasi menjadi Q=({a+5},−1). Berapa jumlah dua komponen vektor translasinya?',2,'Vektor Q−P=(5,−3), jumlah komponen 2.',{'kind':'identity','a':2}),
 ('luas',f'Persegi luas {a*a} cm² didilatasi faktor 2. Berapa luas bayangannya?',4*a*a,'Luas berubah menurut kuadrat faktor panjang, menjadi empat kali.',{'kind':'mul','a':4,'b':a*a}),
 ('cermin-vertikal',f'P=({a},5) dicerminkan pada garis x=1. Berapa absis hasilnya?',2-a,'Titik dan bayangannya mempunyai titik tengah absis 1, sehingga x′=2−a.',{'kind':'sub','a':2,'b':a})])
 hardops=[('rotasi-lalu-cermin',[a,3],[['rotate90'],['reflect_y']]),('geser-lalu-putar',[a,-1],[['translate',-2,5],['rotate180']]),('dua-pusat',[a,2],[['scale_center',2,1,1],['reflect_horizontal',3]]),('cermin-dua-garis',[a,4],[['reflect_vertical',1],['reflect_vertical',4]])]
 for d,start,ops in hardops:
  x,y=start
  for op in ops:
   if op[0]=='rotate90':x,y=-y,x
   elif op[0]=='reflect_y':x=-x
   elif op[0]=='translate':x+=op[1];y+=op[2]
   elif op[0]=='rotate180':x,y=-x,-y
   elif op[0]=='scale_center':x=op[2]+op[1]*(x-op[2]);y=op[3]+op[1]*(y-op[3])
   elif op[0]=='reflect_horizontal':y=2*op[1]-y
   else:x=2*op[1]-x
  human={'rotasi-lalu-cermin':'diputar 90° berlawanan jarum jam berpusat O, lalu dicerminkan pada sumbu y','geser-lalu-putar':'digeser (−2,5), lalu diputar 180° berpusat O','dua-pusat':'didilatasi faktor 2 berpusat (1,1), lalu dicerminkan pada y=3','cermin-dua-garis':'dicerminkan pada x=1, lalu pada x=4'}[d]
  q(6,'sulit',d,f'P=({start[0]},{start[1]}) {human}. Berapa jumlah koordinat akhirnya?',x+y,'Terapkan setiap transformasi pada hasil sebelumnya. Urutan dan pusat tidak boleh ditukar.',{'kind':'transform_sum','point':start,'operations':ops})
 emit(6,'sulit',[
 ('skala-negatif',f'Segitiga luas {a} cm² didilatasi faktor −2, lalu faktor 3 dengan pusat sama. Berapa luas akhirnya?',36*a,'Faktor panjang gabungan −6, sehingga faktor luas 36. Tanda negatif tidak membuat luas negatif.',{'kind':'mul','a':36,'b':a}),
 ('rotasi-siklus',f'P=({a},−2) diputar 90° searah jarum jam {4*a+3} kali terhadap O. Berapa jumlah koordinat akhir?',a+2,'Sisa putaran tiga searah setara satu berlawanan: (a,−2) menjadi (2,a).',{'kind':'repeated_clockwise','point':[a,-2],'turns':4*a+3}),
 ('jarak-cermin',f'P=({a},3) dan bayangannya oleh cermin x=1 berjarak berapa?',2*(a-1),'Jarak titik ke garis cermin a−1. Titik ke bayangan dua kali jarak tersebut.',{'kind':'mul','a':2,'b':a-1}),
 ('pusat-setengah',f'Dilatasi faktor 2 membawa P=(1,2) ke Q=({2*a+1},{2*a+2}). Berapa jumlah koordinat pusatnya?',-4*a+3,'Q=2P−C memberi C=2P−Q=(1−2a,2−2a). Jumlah 3−4a.',{'kind':'dilation_center_sum','P':[1,2],'Q':[2*a+1,2*a+2],'factor':2})])
 # 7. Data: frekuensi, statistik yang tepat, dan keterbatasan.
 data=[a,a+1,a+2,a+3,a+9]
 emit(7,'mudah',[
 ('rerata',f'Data {data}. Berapa reratanya?',F(sum(data),5),'Jumlahkan semua nilai dan bagi lima, termasuk nilai terbesar.',{'kind':'mean','data':data}),
 ('median',f'Data terurut {data}. Berapa mediannya?',a+2,'Lima data memiliki median pada urutan ketiga.',{'kind':'median','data':data}),
 ('jangkauan',f'Data {data}. Berapa jangkauannya?',9,'Jangkauan adalah terbesar dikurangi terkecil.',{'kind':'range','data':data}),
 ('frekuensi',f'Data {data+[a,a]}. Berapa kali nilai {a} muncul?',3,'Hitung seluruh kemunculan nilai yang ditanya, bukan banyak nilai berbeda.',{'kind':'count_equal','data':data+[a,a],'value':a}),
 ('total-frek',f'Nilai 2 muncul {a} kali dan nilai 5 muncul 3 kali. Ada berapa data?',a+3,'Banyak data sama dengan jumlah frekuensi kedua kategori.',{'kind':'add','a':a,'b':3}),
 ('jumlah-rerata',f'{a+2} data mempunyai rerata 6. Berapa jumlah nilainya?',6*(a+2),'Jumlah data sama dengan rerata dikali banyak data.',{'kind':'mul','a':6,'b':a+2})])
 emit(7,'sedang',[
 ('tertimbang',f'Nilai 3 muncul {a} kali dan 7 muncul {a+2} kali. Berapa reratanya?',F(10*a+14,2*a+2),'Kalikan nilai dengan frekuensi, jumlahkan, lalu bagi total frekuensi.',{'kind':'weighted_mean','counts':[a,a+2],'means':[3,7]}),
 ('ubah-rerata',f'Pada lima data {data}, nilai terbesar dinaikkan 10. Berapa kenaikan rerata?',2,'Jumlah naik 10 dan banyak data tetap 5, sehingga rerata naik dua.',{'kind':'identity','a':2}),
 ('data-hilang',f'Empat nilai {a}, {a+2}, x, {a+6} mempunyai rerata {a+3}. Berapa x?',a+4,'Jumlah sasaran 4(a+3); kurangi jumlah tiga nilai yang diketahui.',{'kind':'missing_mean_value','count':4,'mean':a+3,'known':[a,a+2,a+6]}),
 ('gabung',f'Kelompok A: {a} data, rerata 4. Kelompok B: {a} data, rerata 8. Berapa rerata gabungan?',6,'Banyak data sama sehingga rerata gabungan tengah 4 dan 8, yakni 6.',{'kind':'weighted_mean','counts':[a,a],'means':[4,8]}),
 ('persen-kategori',f'Dari {10*a} responden, {3*a} memilih kegiatan A. Berapa persen responden memilih A?',30,'Persentase = bagian/total×100, sehingga 3a/10a×100=30.',{'kind':'percentage','part':3*a,'total':10*a}),
 ('median-enam',f'Enam data terurut {a}, {a+1}, {a+3}, {a+5}, {a+7}, {a+9}. Berapa median?',a+4,'Untuk enam data, median rata-rata anggota ketiga dan keempat.',{'kind':'median','data':[a,a+1,a+3,a+5,a+7,a+9]})])
 emit(7,'sulit',[
 ('gabung-berbobot',f'Kelompok P berisi {a} data dengan rerata 3, Q {2*a} data dengan rerata 9. Berapa selisih rerata gabungan terhadap rerata sederhana kedua rerata kelompok?',1,'Rerata gabungan 7, sedangkan rata-rata 3 dan 9 adalah 6. Perbedaan ukuran kelompok memerlukan bobot.',{'kind':'weighted_minus_unweighted','counts':[a,2*a],'means':[3,9]}),
 ('hapus-nilai',f'{a+5} data mempunyai rerata 10. Satu data 16 dihapus. Berapa rerata yang tersisa?',F(10*(a+5)-16,a+4),'Kurangi jumlah dengan nilai yang dihapus, dan kurangi penyebut satu. Mengurangi 16 dari rerata adalah keliru.',{'kind':'remove_from_mean','count':a+5,'mean':10,'removed':16}),
 ('frekuensi-hilang',f'Nilai 4 muncul {a} kali dan 10 muncul k kali. Rerata seluruh data 7. Berapa k?',a,'4a+10k=7(a+k) memberi 3k=3a; frekuensi kedua sama dengan a.',{'kind':'missing_frequency','v1':4,'f1':a,'v2':10,'mean':7}),
 ('transform-data',f'Data {data} diubah dengan aturan y=3x−2. Berapa median data baru?',3*(a+2)-2,'Transformasi dengan koefisien positif mempertahankan urutan. Terapkan 3x−2 pada median lama.',{'kind':'transformed_median','data':data,'m':3,'b':-2}),
 ('outlier-median',f'Data {data}. Nilai terbesar diganti {a+100}. Berapa perubahan median?',0,'Anggota tengah tetap a+2; perubahan nilai ujung tidak mengubah urutan tiga anggota awal.',{'kind':'median_change','old':data,'new':[a,a+1,a+2,a+3,a+100]}),
 ('sampel-unit',f'{a} orang masing-masing memberi dua pilihan kegiatan. Total pilihan A=3, B={2*a-3}. Berapa seluruh pilihan yang sah dalam rekap?',2*a,'Unit adalah pilihan, bukan orang. Dua pilihan per orang memberi 2a; ini tidak mengungkap banyak orang unik per kategori.',{'kind':'mul','a':2,'b':a}),
 ('syarat-bulat',f'Lima bilangan bulat mempunyai rerata {a+4}. Empat nilainya {a}, {a+2}, {a+5}, {a+6}. Berapa nilai kelima?',a+7,'Jumlah sasaran 5a+20 dikurangi empat nilai yang berjumlah 4a+13 memberi a+7.',{'kind':'missing_mean_value','count':5,'mean':a+4,'known':[a,a+2,a+5,a+6]}),
 ('koreksi-frekuensi',f'Laporan {a+5} data bererata 8 ternyata memasukkan satu nilai 15 dua kali. Seharusnya satu salinan dihapus. Berapa jumlah nilai data yang benar?',8*(a+5)-15,'Yang dikurangi satu nilai 15 dari jumlah awal; banyak data juga turun satu bila hendak menghitung rerata baru.',{'kind':'sub','a':8*(a+5),'b':15})])
 # 8. Peluang gabungan, pilihan bersyarat dan pencacahan.
 for d,p,v,w,c in [
 ('kartu',f'Kartu 1 sampai {2*a} dipilih seragam. Berapa peluang nomor genap?',F(1,2),'Ada a nomor genap dari total 2a kartu.',{'kind':'number_probability','maximum':2*a,'mod':2}),
 ('merah',f'Kotak memuat {a} merah dan {2*a} biru, ukuran sama dan pemilihan seragam. Berapa peluang merah?',F(1,3),'Bagian merah a dari total 3a.',{'kind':'division','a':a,'b':3*a}),
 ('komplemen',f'Peluang kejadian A pada model adalah 1/{a}. Berapa peluang bukan A?',1-F(1,a),'Kejadian dan komplemennya berjumlah peluang satu.',{'kind':'complement','p':str(F(1,a))}),
 ('ruang-dadu',f'Satu dadu adil enam sisi dilempar {1} kali dan kartu 1 sampai {a} dipilih independen. Ada berapa pasangan hasil yang mungkin?',6*a,'Aturan kali memberi enam pilihan dadu kali a pilihan kartu.',{'kind':'mul','a':6,'b':a}),
 ('pasti',f'Kartu 1 sampai {a+5} dipilih seragam. Berapa peluang nomornya lebih kecil dari {a+6}?',1,'Semua nomor yang tersedia memenuhi syarat.',{'kind':'identity','a':1}),
 ('mustahil',f'Kartu 1 sampai {a+5} dipilih seragam. Berapa peluang memperoleh nomor {a+6}?',0,'Nomor yang ditanya tidak ada dalam ruang sampel.',{'kind':'identity','a':0})]:q(8,'mudah',d,p,v,w,c,True if d not in['ruang-dadu']else False)
 for d,p,v,w,c in [
 ('dua-indep',f'Dua kotak masing-masing memuat {a} merah dan {a} biru. Dipilih satu dari tiap kotak secara seragam dan independen. Berapa peluang keduanya merah?',F(1,4),'Peluang merah tiap kotak 1/2. Karena independen, hasil kali 1/4.',{'kind':'product_probability','p':['1/2','1/2']}),
 ('tanpa-kembali',f'Kotak berisi {a} merah dan {a} biru. Dua diambil tanpa pengembalian. Berapa peluang keduanya merah?',F(a-1,2*(2*a-1)),'Peluang merah pertama 1/2, lalu (a−1)/(2a−1). Pengambilan kedua bergantung hasil pertama.',{'kind':'two_red','red':a,'blue':a}),
 ('dua-koin',f'Dua koin adil dilempar bersamaan dalam percobaan ke-{a}. Berapa peluang tepat satu gambar?',F(1,2),'Dari empat pasangan setara, AG dan GA memenuhi; GG dan AA tidak.',{'kind':'identity','a':'1/2'}),
 ('atau',f'Kartu 1 sampai {6*a} dipilih seragam. Berapa peluang nomornya habis dibagi 2 atau 3?',F(2,3),'Kelipatan dua ada 3a, tiga 2a, irisan enam a. Gabungan 4a dari 6a.',{'kind':'number_union','maximum':6*a,'mods':[2,3]}),
 ('sum-dadu',f'Dua dadu adil dilempar. Berapa peluang jumlahnya {a+2}?',F(sum(x+y==a+2 for x in range(1,7)for y in range(1,7)),36),'Daftarkan pasangan berurutan yang jumlahnya sesuai; setiap pasangan peluang 1/36.',{'kind':'dice_total','total':a+2}),
 ('dengan-kembali',f'Kotak berisi {a} merah dan {2*a} biru. Bola diambil, dikembalikan, lalu diacak dan diambil lagi. Berapa peluang dua biru?',F(4,9),'Pengembalian menjaga peluang biru 2/3 pada kedua pengambilan yang independen.',{'kind':'product_probability','p':['2/3','2/3']})]:q(8,'sedang',d,p,v,w,c,True)
 for d,p,v,w,c in [
 ('minimal-satu',f'Dari {a} merah dan 2 biru dipilih dua tanpa pengembalian secara seragam. Berapa peluang setidaknya satu merah?',1-F(1,comb(a+2,2)),'Gunakan komplemen dua biru, yang hanya mempunyai satu pasangan dari C(a+2,2).',{'kind':'at_least_one_red','red':a,'blue':2}),
 ('bersyarat-genap',f'Kartu 1 sampai {6*a} dipilih seragam. Diketahui nomor genap. Berapa peluang nomor itu kelipatan 3?',F(1,3),'Ruang sampel menjadi 3a bilangan genap; yang juga kelipatan tiga ada a kelipatan enam.',{'kind':'conditional_numbers','maximum':6*a,'condition_mod':2,'target_mod':3}),
 ('satu-tiap-warna',f'Kotak berisi {a} merah dan {a+1} biru. Dipilih dua tanpa pengembalian. Berapa peluang warnanya berbeda?',F(a*(a+1),comb(2*a+1,2)),'Pasangan beda warna berjumlah a(a+1), dibagi seluruh pasangan dua bola.',{'kind':'different_colors','red':a,'blue':a+1}),
 ('diketahui-satu',f'Dua dadu adil dilempar dan diketahui jumlah {a+3}. Berapa peluang mata pertama 2?',F(sum(x==2 and x+y==a+3 for x in range(1,7)for y in range(1,7)),sum(x+y==a+3 for x in range(1,7)for y in range(1,7))),'Batasi ke pasangan dengan jumlah yang diketahui; kemudian hitung yang komponen pertama 2.',{'kind':'conditional_dice','total':a+3,'first':2}),
 ('tiga-tanpa',f'Kotak berisi {a} merah dan 3 biru. Dipilih tiga sekaligus secara seragam. Berapa peluang semuanya biru?',F(1,comb(a+3,3)),'Tepat satu himpunan tiga biru tersedia. Penyebut seluruh kombinasi tiga dari a+3 bola.',{'kind':'all_blue_three','red':a,'blue':3}),
 ('urutan-kartu',f'Dua kartu berbeda dipilih berurutan dari nomor 1 sampai {a+3}, tanpa pengembalian. Berapa peluang nomor pertama lebih kecil daripada kedua?',F(1,2),'Setiap pasangan urutan menaik dipasangkan dengan urutan menurun. Tidak ada hasil sama karena tanpa pengembalian.',{'kind':'identity','a':'1/2'}),
 ('syarat-himpun',f'Dari {a+6} siswa, 4 anggota A, 5 anggota B, dan 2 anggota keduanya. Satu anggota B dipilih seragam. Berapa peluang ia anggota A?',F(2,5),'Syarat B membuat penyebut 5, dengan irisan 2. Jumlah seluruh kelas tidak menjadi penyebut.',{'kind':'division','a':2,'b':5}),
 ('dua-tahap',f'Kotak A dipilih dengan peluang 1/2, B juga 1/2. Peluang merah dari A=1/{a}, dari B=2/{a}. Setelah kotak dipilih, satu bola diambil. Berapa peluang memperoleh merah?',F(3,2*a),'Jumlahkan peluang dua jalur yang saling lepas: (1/2)(1/a)+(1/2)(2/a).',{'kind':'total_probability','weights':['1/2','1/2'],'p':[str(F(1,a)),str(F(2,a))]})]:q(8,'sulit',d,p,v,w,c,True)
if __name__=='__main__':finish(__file__)
