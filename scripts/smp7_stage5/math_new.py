"""Exact arithmetic and finite-search tasks, with declared numerical variants."""
from core import *
from fractions import Fraction as F
from itertools import combinations,permutations,product
from math import gcd,lcm,comb
BANK={i:[]for i in range(1,9)}
def fmt(x):return str(F(x))
def add(n,t,k,level,prompt,ans,why,cert,unit=''):
 ans=F(ans);tail=(' '+unit)if unit else'';wrong=[ans+d for d in [1,-1,2,-2,3,4]if ans<0 or ans+d>=0]
 if unit=='peluang':tail='';wrong=[x for x in [ans+F(1,12),ans-F(1,12),F(0),F(1),F(1,2),F(1,3),F(2,3),F(1,4)]if 0<=x<=1 and x!=ans]
 wrong=list(dict.fromkeys(wrong));assert len(wrong)>=3
 BANK[n].append({'difficulty':{'e':'mudah','m':'sedang','h':'sulit'}[level],'prompt':prompt,'answer':fmt(ans)+tail,'wrong':[fmt(x)+tail for x in wrong[:3]],'explanation':why,'source':{'kind':'baru','subject':'matematika-olimpiade','grade':'smp_7','material':n,'design':k,'variant':t+1,'authoring_file':'scripts/smp7_stage5/math_new.py','authoring_file_sha256':digest(Path(__file__))},'certificate':dict(cert,value=str(ans))})
def run():
 for t in range(10):
  a=t+3;b=t+5
  def q(material,design,level,prompt,answer,reason,**cert):add(material,t,design,level,prompt,answer,reason,cert)
  # 1. Competing rules, differences, sums and positional constraints.
  q(1,'aritmetika','e',f'Pola dimulai {a}, {a+4}, {a+8}, lalu selalu bertambah 4. Berapa suku ke-6?',a+20,f'Lima langkah penambahan dari suku pertama: {a}+5×4={a+20}.',kind='linear',a=a,d=4,index=6)
  q(1,'kuadrat','e',f'Aturan pola adalah kuadrat bilangan posisi, kemudian ditambah {a}. Berapa suku pada posisi 5?',25+a,f'Posisi 5 menghasilkan 5²+{a}={25+a}.',kind='square',index=5,offset=a)
  q(1,'selang','e',f'Urutan bilangan mempunyai aturan tambah {a} pada setiap langkah, mulai dari 2. Berapa beda suku ke-7 dengan suku ke-4?',3*a,f'Selisih posisi tiga langkah, masing-masing {a}; selisih nilainya {3*a}.',kind='linear_diff',d=a,gap=3)
  q(1,'rekursi','m',f'Dua suku pertama ialah 1 dan {a}. Setiap suku berikutnya jumlah dua sebelumnya. Berapa suku kelima?',2+3*a,f'Suku ketiga {a+1}, keempat {2*a+1}, kelima {3*a+2}.',kind='fibonacci',initial=[1,a],index=5)
  q(1,'suku-hilang','m',f'Pola aritmetika memiliki suku kedua {a+5} dan suku kelima {a+17}. Berapa suku pertama?',a+1,f'Tiga selang bernilai 12 sehingga beda 4. Suku pertama {a+5}−4={a+1}.',kind='arithmetic_recover',second=a+5,fifth=a+17)
  q(1,'selisih-tingkat-dua','m',f'Suku pertama {a}; selisih berikut berturut-turut 3,5,7,9. Berapa suku kelima?',a+24,f'Jumlah empat selisih 3+5+7+9=24; tambahkan ke {a}.',kind='sum_steps',start=a,steps=[3,5,7,9])
  q(1,'jumlah-pasangan','h',f'Aturan suku ke-n adalah {a}n+2. Berapa jumlah suku pertama sampai suku ke-12?',a*78+24,f'Jumlah posisi 1 sampai 12 adalah 78. Maka jumlah suku {a}×78+12×2={a*78+24}.',kind='series',a=a,b=2,count=12)
  q(1,'aturan-tandingan','h',f'Aturan A memberi f(n)=n²+{a}; aturan B memberi g(n)=n²+{a}+(n−1)(n−2)(n−3). Keduanya cocok pada n=1,2,3. Berapa selisih g(4)−f(4)?',6,'Bagian n² dan konstanta saling menghapus. Pada n=4 tersisa 3×2×1=6. Tiga kecocokan belum menentukan aturan tunggal.',kind='polynomial_difference',roots=[1,2,3],at=4)
  vals=[x for x in range(1,60)if (a*x+2)%7==3]
  q(1,'posisi-bersyarat','h',f'Pada pola u(n)={a}n+2, posisi yang dicari memenuhi 1≤n≤59 dan u(n) bersisa 3 saat dibagi 7. Ada berapa posisi seperti itu?',len(vals),'Periksa kongruensi '+str(a)+'n+2≡3 (mod 7) pada batas posisi. Posisi yang memenuhi: '+(', '.join(map(str,vals))or'tidak ada')+'.',kind='congruence',a=a,b=2,mod=7,residue=3,lo=1,hi=59)
  N=t+6
  q(1,'jumlah-ganjil','h',f'Susun N={N} baris titik; baris ke-k memuat 2k−1 titik. Sebuah lubang menghilangkan tepat satu titik dari setiap baris bernomor genap. Berapa titik tersisa?',N*N-N//2,f'Jumlah N bilangan ganjil pertama N²={N*N}. Ada {N//2} baris genap, sehingga tersisa {N*N-N//2}.',kind='odd_rows',N=N)
  # 2. Factorization and constrained grouping.
  q(2,'fpb','e',f'Berapa banyak kelompok identik paling banyak dari {6*a} kartu merah dan {9*a} biru jika semua kartu dibagi habis?',3*a,f'Banyak kelompok maksimum FPB({6*a},{9*a})={3*a}.',kind='gcd',a=6*a,b=9*a)
  q(2,'kpk','e',f'Dua lampu model berkedip tiap {a} detik dan {2*a} detik. Keduanya baru saja berkedip bersama. Berapa detik hingga bersama lagi?',2*a,f'Waktu bersama berikutnya KPK({a},{2*a})={2*a} detik.',kind='lcm',a=a,b=2*a)
  q(2,'faktor','e',f'Bilangan {a*7} pasti habis dibagi 7. Berapa hasil baginya?',a,f'{a*7}÷7={a}. Faktor pembagi diperiksa dari perkalian 7×{a}.',kind='division',dividend=a*7,divisor=7)
  q(2,'faktor-bersama','m',f'Semua {12*a} benda P dan {18*a} benda Q dibagi ke {6*a} paket identik. Berapa total benda dalam satu paket?',5,f'P per paket 2 dan Q per paket 3; total 5. Semua benda tetap terbagi habis.',kind='per_group',a=12*a,b=18*a,groups=6*a)
  q(2,'sisa-kelompok','m',f'{5*a+2} benda dikelompokkan per 5. Berapa kelompok lengkap yang terbentuk?',a,f'Pembagian {5*a+2}=5×{a}+2 memberi {a} kelompok lengkap dan dua sisa.',kind='quotient',N=5*a+2,k=5)
  q(2,'banyak-pembagi','m',f'Berapa pembagi positif bilangan {2**(t+2)*3**2}?',3*(t+3),f'Faktorisasi 2^{t+2}×3². Pilihan pangkat berjumlah ({t+2}+1)(2+1)={3*(t+3)}.',kind='divisor_count',N=2**(t+2)*9)
  N=70+3*t;v=[x for x in range(1,N+1)if x%4==0 or x%6==0]
  q(2,'inklusi-eksklusi','h',f'Dari bilangan 1 sampai {N}, berapa yang habis dibagi 4 atau 6, termasuk yang memenuhi keduanya?',len(v),f'Hitung kelipatan 4 dan 6, lalu kurangi kelipatan 12 yang terhitung ganda: {N//4}+{N//6}−{N//12}={len(v)}.',kind='divisibility_union',N=N,a=4,b=6)
  limit=40+t;v=[x for x in range(1,limit+1)if gcd(x,12)==1]
  q(2,'relatif-prima','h',f'Ada berapa bilangan positif paling banyak {limit} yang relatif prima terhadap 12?',len(v),'Bilangan sasaran tidak habis dibagi 2 maupun 3. Daftarnya '+', '.join(map(str,v))+'.',kind='coprime',N=limit,k=12)
  prod=(t+2)*36;v=[(x,prod//x)for x in range(1,prod+1)if prod%x==0 and x<=prod//x and gcd(x,prod//x)==2]
  q(2,'pasang-faktor','h',f'Bilangan positif x≤y memenuhi xy={prod} dan FPB(x,y)=2. Ada berapa pasangan (x,y)?',len(v),'Daftar pasangan faktor kemudian saring FPB tepat 2: '+(', '.join(map(str,v))or'tidak ada')+'.',kind='factor_pairs',N=prod,gcd=2)
  N=40+t;v=[x for x in range(1,N+1)if x%3==1 and x%5==2]
  q(2,'sisa-serentak','h',f'Bilangan 1≤x≤{N} bersisa 1 saat dibagi 3 dan 2 saat dibagi 5. Berapa jumlah semua x yang memenuhi?',sum(v),'Bilangan yang memenuhi kedua syarat: '+', '.join(map(str,v))+f'. Jumlahnya {sum(v)}.',kind='remainder_sum',N=N,a=3,ra=1,b=5,rb=2)
  # 3. Rational numbers, indirect proportions.
  q(3,'bagian','e',f'Berapa 3/4 dari {4*a}?',3*a,f'Bagi {4*a} dengan 4 lalu kali 3, menghasilkan {3*a}.',kind='fraction_of',N=4*a,p=3,q=4)
  q(3,'persen','e',f'{a} dari {5*a} kartu berwarna hijau. Berapa persen kartu hijau?',20,'Bagian hijau 1/5; dalam persen sama dengan 20%.',kind='percent',part=a,total=5*a)
  q(3,'penyebut','e',f'Pecahan {a}/{2*a} senilai dengan x/10. Berapa x?',5,'Pecahan awal senilai 1/2, sehingga x/10=1/2 dan x=5.',kind='proportion',a=a,b=2*a,den=10)
  q(3,'bagian-sisa','m',f'Dari pita {6*a} cm, 1/3 dipakai lalu 1/2 dari sisa dipakai lagi. Berapa cm tersisa?',2*a,f'Sesudah pemakaian pertama sisa {4*a}; setengahnya tersisa {2*a} cm.',kind='successive_remaining',N=6*a,fractions=['1/3','1/2'])
  q(3,'rasio-rantai','m',f'A:B=2:3 dan B:C=6:{a}. Jika B=12, berapa C?',2*a,f'Satu bagian rasio kedua =12÷6=2 sehingga C=2×{a}={2*a}.',kind='ratio_chain',B=12,b=6,c=a)
  q(3,'dua-persen','m',f'Harga {100*a} token naik 20%, kemudian turun 20% dari harga baru. Berapa harga akhirnya?',96*a,'Perubahan berurutan mengalikan 6/5 lalu 4/5; hasilnya 24/25 dari semula, bukan kembali ke awal.',kind='percent_steps',N=100*a,up=20,down=20)
  q(3,'sisa-balik','h',f'Seorang murid memakai 1/3 uangnya, lalu 1/4 dari sisanya. Uang akhir {a*10} token. Berapa uang mula-mula?',a*20,'Sisa akhir (2/3)(3/4)=1/2 dari awal. Jadi uang awal dua kali sisa akhir.',kind='inverse_remaining',final=a*10,fractions=['1/3','1/4'])
  q(3,'rata-laju','h',f'Perjalanan pergi dan pulang menempuh jarak sama. Laju pergi {a} satuan/jam dan pulang {2*a}. Berapa laju rata-rata seluruh perjalanan?',F(4*a,3),'Ambil jarak d tiap arah. Total jarak 2d dan waktu d/a+d/(2a)=3d/(2a); bagi keduanya memberi 4a/3.',kind='equal_distance_speed',a=a,b=2*a)
  q(3,'rasio-bertambah','h',f'Merah:biru semula 2:5. Setelah masing-masing ditambah {a}, rasionya 1:2. Berapa jumlah semula?',7*a,f'Misalkan jumlah 2k dan 5k. 2(2k+{a})=5k+{a}, sehingga k={a}; total {7*a}.',kind='ratio_added',a=2,b=5,added=a,target='1/2')
  q(3,'campuran-kadar','h',f'Larutan model {10*a} g berkadar zat P 20% dicampur {5*a} g berkadar 50%. Massa dianggap aditif dan tidak bereaksi. Berapa persen kadar P gabungan?',30,f'Massa P {2*a}+{F(5*a,2)}={F(9*a,2)} g dari {15*a} g; kadarnya 30%.',kind='concentration',masses=[10*a,5*a],rates=['1/5','1/2'])
  # 4. Angle invariants with stated geometrical assumptions.
  x=30+t
  q(4,'pelurus','e',f'Dua sudut berpelurus. Salah satunya {x}°. Berapa sudut lainnya?',180-x,'Sudut berpelurus berjumlah 180°, sehingga sudut yang dicari 180° dikurangi sudut diketahui.',kind='supplement',x=x)
  q(4,'penyiku','e',f'Dua sudut berjumlah 90°. Jika satu {x}°, berapa yang lain?',90-x,'Kurangkan sudut yang diketahui dari 90°; jumlah keduanya tetap sudut siku-siku.',kind='complement',x=x)
  q(4,'bertolak-belakang','e',f'Dua garis berpotongan. Satu sudut {x}°. Berapa sudut yang bertolak belakang dengannya?',x,'Sudut bertolak belakang pada dua garis berpotongan mempunyai besar sama.',kind='vertical',x=x)
  q(4,'segitiga','m',f'Dua sudut dalam segitiga adalah {x}° dan 50°. Berapa sudut ketiga?',130-x,'Jumlah sudut dalam segitiga pada bidang datar adalah 180°. Kurangi dua sudut yang diketahui.',kind='triangle',angles=[x,50])
  q(4,'sejajar','m',f'Dua garis sejajar dipotong garis lain. Satu sudut dalam {x}°. Berapa sudut dalam sepihak pasangannya?',180-x,'Sudut dalam sepihak pada dua garis sejajar berjumlah 180°.',kind='supplement',x=x)
  q(4,'rasio-sudut','m',f'Dua sudut berpelurus berbanding 2:{a}. Berapa sudut yang lebih kecil?',F(360,a+2),f'Total {a+2} bagian bernilai 180°. Sudut dua bagian ialah 360/{a+2} derajat.',kind='angle_ratio',ratios=[2,a],total=180)
  q(4,'sudut-luar','h',f'Segitiga mempunyai sudut luar pada C sebesar {100+t}°. Sudut dalam A dua kali sudut B. Berapa sudut A?',F(2*(100+t),3),'Sudut luar C sama dengan A+B. Karena A=2B, A mengambil 2/3 jumlah tersebut.',kind='exterior_ratio',exterior=100+t,ratio=[2,1])
  n=5+t
  q(4,'jumlah-sudut-poligon','h',f'Sebuah segi-{n} cembung dibagi dengan diagonal dari satu titik sudut. Berapa jumlah sudut dalamnya?',180*(n-2),f'Terbentuk {n-2} segitiga, masing-masing berjumlah 180°; total {180*(n-2)}°.',kind='polygon',n=n)
  q(4,'sudut-bisektor','h',f'Dua sudut bersebelahan pada satu garis lurus besarnya {x}° dan {180-x}°. Keduanya dibagi dua oleh garis bagi internal. Berapa sudut di antara kedua garis bagi?',90,'Setengah jumlah sudut berpelurus adalah 180°/2=90°, berapa pun pembagian awalnya.',kind='bisectors',angle=x)
  n=3+t;M=n*(n-1)//2
  q(4,'garis-titik-potong','h',f'{n} garis pada bidang tidak ada yang sejajar dan tidak ada tiga yang berpotongan pada titik sama. Berapa titik potongnya?',M,'Setiap pasangan garis memberi satu titik potong berbeda. Banyak pasangan n(n−1)/2.',kind='line_intersections',n=n)
  # 5. Count without overcounting; roles and forbidden pairs explicit.
  q(5,'aturan-kali','e',f'Ada {a} pilihan sampul dan 3 pilihan pengikat. Tepat satu sampul dan satu pengikat dipilih; semua pasangan diizinkan. Berapa pilihan?',3*a,'Setiap sampul mempunyai tiga pasangan pengikat, sehingga kalikan jumlah pilihannya.',kind='product',factors=[a,3])
  q(5,'peran','e',f'{a} orang dapat menjadi ketua; setelah ketua dipilih, {a-1} orang lain dapat menjadi pencatat. Satu orang tidak boleh memegang dua peran. Ada berapa susunan pengurus?',a*(a-1),'Peran dibedakan, sehingga ada a pilihan ketua dan a−1 pencatat.',kind='ordered_two',n=a)
  q(5,'pasangan','e',f'Dari {a} buku berbeda dipilih dua tanpa memperhatikan urutan. Ada berapa pilihan pasangan?',comb(a,2),'Pasangan terurut dihitung dua kali; bagi a(a−1) dengan dua.',kind='choose',n=a,r=2)
  q(5,'kode','m',f'Kode mempunyai dua posisi yang diisi simbol bernomor 1 sampai {a}. Kedua posisi harus memakai simbol berbeda. Berapa kode yang memenuhi syarat?',a*(a-1),'Posisi pertama punya a pilihan, posisi kedua harus berbeda sehingga punya a−1 pilihan.',kind='ordered_two',n=a)
  q(5,'blok-berdampingan','m',f'{a} orang berbeda berbaris. Dua orang tertentu wajib berdampingan. Ada berapa susunan?',2*__import__('math').factorial(a-1),'Satukan dua orang tertentu sebagai satu blok: (a−1)! susunan blok dan orang lain; isi blok dua urutan.',kind='adjacent',n=a)
  q(5,'grid-rute','m',f'Dari (0,0) ke ({t+2},2), setiap langkah hanya satu satuan ke kanan atau ke atas. Ada berapa lintasan?',comb(t+4,2),'Tentukan dua posisi langkah atas dari seluruh langkah; sisanya langkah kanan.',kind='grid_paths',x=t+2,y=2)
  n=4+t;good_count=__import__("math").factorial(n)//2
  q(5,'urutan-relatif','h',f'{n} kartu berbeda disusun berjajar. Kartu A harus berada di kiri B, tetapi tidak harus berdampingan. Ada berapa susunan?',good_count,'Menukar posisi A dan B memasangkan setiap susunan sah dengan satu susunan tidak sah. Tepat separuh dari n! susunan memenuhi.',kind='relative_order',n=n)
  n=5+t;v=[c for c in combinations(range(n),3)if not(0 in c and 1 in c)]
  q(5,'tim-larangan','h',f'Dari {n} orang dipilih tim tiga tanpa jabatan. Dua orang tertentu tidak boleh berada bersama. Berapa tim sah?',len(v),'Kurangi semua tim yang memuat kedua orang terlarang dari seluruh kombinasi tiga orang.',kind='forbidden_team',n=n,r=3)
  n=3+t;v=[p for p in product(range(n),repeat=3)if p[0]!=p[1] and p[1]!=p[2]]
  q(5,'kode-bertetangga','h',f'Tiga posisi kode memakai {n} simbol. Simbol boleh muncul kembali, tetapi dua posisi yang bertetangga tidak boleh sama. Berapa kode sah?',len(v),'Posisi pertama n pilihan, kedua n−1, ketiga n−1. Posisi ketiga boleh sama dengan posisi pertama.',kind='adjacent_code',symbols=n,length=3)
  x=3+t%3;y=3;forbid=(1,1);ans=comb(x+y,y)-comb(2,1)*comb(x+y-2,y-1)
  q(5,'rute-menghindar','h',f'Pada petak dari (0,0) ke ({x},{y}), langkah hanya kanan atau atas. Titik (1,1) tidak boleh dilalui. Ada berapa lintasan?',ans,'Kurangi lintasan yang melalui titik terlarang: cara menuju (1,1) dikali cara dari titik itu ke tujuan.',kind='grid_avoid',x=x,y=y,blocked=[1,1])
  # 6. Distinguish probabilities and observed frequencies.
  def prob(design,level,prompt,answer,reason,**cert):add(6,t,design,level,prompt,answer,reason,cert,'peluang')
  prob('bola','e',f'Kantong berisi {a} bola merah dan {b} biru sama ukuran. Satu bola dipilih seragam. Berapa peluang merah?',F(a,a+b),'Jumlah bola merah dibagi jumlah semua bola karena setiap bola sama mungkin.',kind='prob_color',r=a,b=b)
  sides=6+t
  prob('nomor-genap','e',f'Kartu bernomor 1–{sides} dipilih seragam. Berapa peluang nomor genap?',F(sides//2,sides),'Banyak nomor genap adalah pembagian bulat batas atas dengan dua.',kind='prob_even',N=sides)
  prob('frekuensi','e',f'Dalam {10*a} percobaan, suatu hasil muncul {3*a} kali. Berapa frekuensi relatif hasil itu?',F(3,10),'Frekuensi relatif memakai jumlah kemunculan dibagi jumlah percobaan, bukan jaminan percobaan berikutnya.',kind='relative_frequency',wins=3*a,trials=10*a)
  prob('komplemen','m',f'Peluang suatu kejadian pada model adalah {a}/{a+b}. Berapa peluang kejadian itu tidak terjadi?',F(b,a+b),'Peluang komplemen adalah 1 dikurangi peluang kejadian.',kind='complement_probability',p=str(F(a,a+b)))
  n=3+t
  prob('dua-koin','m',f'Koin adil dilempar {n} kali secara independen. Berapa peluang semuanya sisi angka?',F(1,2**n),'Satu urutan seluruh angka dari 2^n urutan sama mungkin.',kind='all_heads',n=n)
  prob('dua-ambil','m',f'Ada {a} tiket merah dan {b} putih. Diambil dua kali secara seragam, tiket pertama dikembalikan sebelum pengambilan kedua. Berapa peluang keduanya merah?',F(a*a,(a+b)**2),'Dengan pengembalian, peluang merah tiap kali sama dan pengambilan independen; kalikan keduanya.',kind='two_red_replace',r=a,b=b)
  prob('tanpa-kembali','h',f'Kotak memuat {a} bola merah dan {b} biru sama ukuran. Dua bola dipilih seragam tanpa pengembalian. Berapa peluang keduanya merah?',F(a*(a-1),(a+b)*(a+b-1)),'Pada pengambilan kedua jumlah merah dan total masing-masing berkurang satu jika pengambilan pertama merah.',kind='two_red_no_replace',r=a,b=b)
  target=2+t;wins=sum(i+j==target for i in range(1,7)for j in range(1,7))
  prob('jumlah-dadu','h',f'Dua dadu adil 1–6 dilempar independen. Berapa peluang jumlahnya {target}?',F(wins,36),f'Ada {wins} pasangan terurut berjumlah {target} dari 36 pasangan sama mungkin.',kind='dice_sum',target=target)
  prob('dua-warna','h',f'Dua bola diambil seragam tanpa pengembalian dari {a} merah dan {b} biru. Berapa peluang warnanya berbeda?',F(2*a*b,(a+b)*(a+b-1)),'Ada urutan merah–biru dan biru–merah. Jumlahkan peluang dua urutan saling lepas itu.',kind='two_different',r=a,b=b)
  n=4+t
  prob('tepat-satu','h',f'Koin adil dilempar {n} kali independen. Berapa peluang tepat satu angka?',F(n,2**n),f'Satu angka dapat menempati {n} posisi; tiap urutan mempunyai peluang 1/2^{n}.',kind='exact_one_head',n=n)
  # 7. Test universal statements on explicit finite domains, then prove algebraically.
  N=15+t
  q(7,'contoh-lawan-kuadrat','e',f'Klaim: setiap bilangan bulat 1≤n≤{N} mempunyai n² ganjil. Berapa contoh lawan terkecil?',2,'n=2 memberi 4 yang genap; n=1 memberi 1 sehingga belum menjadi contoh lawan.',kind='smallest_even_counterexample',N=N)
  q(7,'paritas-jumlah','e',f'Bilangan {2*a} dan {2*b} keduanya genap. Berapa sisa jumlahnya jika dibagi 2?',0,'Jumlah dua bilangan genap tetap genap karena 2a+2b=2(a+b).',kind='mod_sum',terms=[2*a,2*b],mod=2)
  q(7,'uji-implikasi','e',f'Aturan menyatakan jika n kelipatan 4 maka n genap. n={4*a}. Berapa n/2?',2*a,'n=4a sehingga dibagi dua memberi 2a, masih bulat; ini sesuai aturan satu arah.',kind='division',dividend=4*a,divisor=2)
  q(7,'salah-arah','m',f'Aturan benar: kelipatan {4+2*t} selalu genap. Berapa bilangan genap positif terkecil yang menggugurkan kebalikannya?',2,'Dua genap tetapi bukan kelipatan pembagi genap yang lebih besar dari dua; ini menggugurkan kebalikan aturan.',kind='reverse_counterexample',mod=4+2*t)
  q(7,'pencarian-domain','m',f'Klaim n²≥{a}n diuji pada bilangan bulat positif. Berapa nilai n terkecil yang menjadi contoh lawan?',1,f'n=1 memberi 1<{a}. Domain positif dimulai dari 1 sehingga ini contoh lawan terkecil.',kind='square_linear_counterexample',a=a)
  q(7,'identitas','m',f'Untuk semua bilangan x, (x+{a})²−x²−{2*a}x bernilai tetap. Berapa nilainya?',a*a,f'Kembangkan (x+{a})²=x²+{2*a}x+{a*a}; suku x saling menghapus.',kind='square_identity',a=a)
  N=20+t;vals=[x for x in range(1,N+1)if (x*x+x)%2==0]
  q(7,'pembuktian-berturutan','h',f'Dalam domain 1≤n≤{N}, berapa nilai n membuat n(n+1) genap?',len(vals),'Dua bilangan berurutan selalu mempunyai satu anggota genap. Maka seluruh domain memenuhi, bukan sekadar contoh yang dicoba.',kind='consecutive_even',N=N)
  N=12+t;vals=[n for n in range(1,N+1)if (n*n)%3==2]
  q(7,'kelas-sisa','h',f'Ada berapa bilangan 1≤n≤{N} yang kuadratnya bersisa 2 jika dibagi 3?',0,'Periksa tiga kelas sisa n: 0,1,2. Kuadratnya bersisa 0,1,1; sisa 2 mustahil.',kind='square_mod',N=N,mod=3,residue=2)
  p=3+t;N=30+t;vals=[n for n in range(1,N+1)if n%p==0 and (n+1)%p==0]
  q(7,'dua-berturutan','h',f'Ada berapa n dalam 1≤n≤{N} sehingga n dan n+1 keduanya habis dibagi {p}?',len(vals),f'Jika keduanya kelipatan {p}, selisihnya 1 harus kelipatan {p}. Karena {p}>1, ini mustahil.',kind='consecutive_divisible',N=N,p=p)
  q(7,'kuadrat-selisih','h',f'Bilangan bulat x memenuhi (x+1)²−x²={2*a+1}. Berapa x?',a,f'Identitas selisihnya 2x+1. Maka 2x+1={2*a+1} dan x={a}.',kind='square_difference_inverse',difference=2*a+1)
  # 8. Mixed constraints; not just restating a topic name.
  q(8,'pola-faktor','e',f'Baris ke-n berisi 3n benda. Berapa benda pada baris ke-{a}?',3*a,'Gunakan aturan yang diberikan: tiga dikali nomor baris.',kind='linear',a=3,d=3,index=a,override_start=3)
  q(8,'pecahan-keliling','e',f'Persegi mempunyai sisi {2*a} cm. Seperempat kelilingnya berapa cm?',2*a,'Keliling persegi empat kali sisi; seperempatnya sama dengan panjang sisi.',kind='square_quarter_perimeter',side=2*a)
  q(8,'peluang-pembagi','e',f'Kartu 1–{2*a} dipilih seragam. Ada berapa kartu genap yang mungkin terpilih?',a,'Dari dua kali a nomor berurutan terdapat tepat a nomor genap.',kind='even_count',N=2*a)
  q(8,'jadwal','m',f'Dua kegiatan berulang tiap {a} dan {a+1} hari, mulai bersama hari ke-0. Berapa hari hingga bertepatan lagi?',a*(a+1),'Dua bilangan berurutan relatif prima, sehingga KPK sama dengan hasil kalinya.',kind='lcm',a=a,b=a+1)
  q(8,'rerata-hilang','m',f'Rerata empat bilangan adalah {a+5}; tiga di antaranya {a}, {a+2}, {a+4}. Berapa bilangan keempat?',a+14,f'Total empat data {4*(a+5)}; total tiga data {3*a+6}. Selisih {a+14}.',kind='missing_mean',mean=a+5,count=4,known=[a,a+2,a+4])
  q(8,'rasio-luas','m',f'Dua persegi mempunyai rasio sisi 1:{a}. Berapa rasio luas besar terhadap luas kecil?',a*a,'Luas berbanding kuadrat sisi, sehingga rasio luas besar terhadap kecil adalah a²:1.',kind='square_area_ratio',ratio=a)
  limit=30+t;vs=[x for x in range(1,limit+1)if x%2==0 and x%3!=0]
  q(8,'saring-campuran','h',f'Nomor 1–{limit} tersedia. Dipilih nomor genap yang bukan kelipatan 3. Ada berapa pilihan?',len(vs),'Hitung semua genap lalu keluarkan kelipatan 6 agar dua syarat terpenuhi.',kind='filter_count',N=limit,a=2,b=3)
  N=5+t;ans=sum(k for k in range(1,N+1)if k%2)
  q(8,'jumlah-posisi','h',f'Pola memiliki nilai suku ke-k sama dengan k. Dari {N} suku pertama hanya posisi ganjil dipilih. Berapa jumlah nilai yang dipilih?',ans,'Daftar posisi ganjil dalam batas lalu jumlahkan; jumlah m bilangan ganjil pertama m².',kind='odd_position_sum',N=N)
  n=5+t;val=comb(n,2)-1
  q(8,'pasangan-terlarang','h',f'Dari {n} kartu berbeda dipilih dua tanpa urutan. Tepat satu pasangan tidak boleh dipilih. Ada berapa pilihan sah?',val,'Jumlah semua pasangan n(n−1)/2; kurangi satu pasangan terlarang.',kind='choose_minus',n=n,r=2,removed=1)
  N=7+t;v=[(x,N-x)for x in range(N+1)if x+N-x==N and 2*x+3*(N-x)<=3*N-2]
  q(8,'anggaran-dan-jumlah','h',f'Tepat {N} benda dibeli dari jenis P seharga 2 token dan Q seharga 3 token. Anggaran paling banyak {3*N-2} token. P atau Q boleh nol. Ada berapa pasangan banyak (P,Q) yang mungkin?',len(v),'Tuliskan Q=N−P. Biaya 3N−P≤3N−2 sehingga P≥2; P dapat 2 sampai N, ada N−1 pilihan.',kind='two_type_budget',N=N,prices=[2,3],budget=3*N-2)
 return BANK
if __name__=='__main__':save(HERE/'MATH-NEW.json',run());print('Math candidate designs generated')
