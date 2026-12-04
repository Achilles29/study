"""Grade 8 task designs with five declared numerical variants, not independent ideas."""
from core import *
from fractions import Fraction as F
from collections import Counter
from math import isqrt,comb,gcd
from itertools import combinations,product
BANK={n:[]for n in range(1,9)}
def add(n,t,design,level,prompt,answer,wrong,why,certificate):
 answer=str(answer);wrong=list(dict.fromkeys(str(w)for w in wrong if str(w)!=answer));assert len(wrong)>=3,(n,design,wrong)
 BANK[n].append({'difficulty':{'e':'mudah','m':'sedang','h':'sulit'}[level],'prompt':prompt,'answer':answer,'wrong':wrong[:3],'explanation':why,'certificate':certificate,'source':{'kind':'baru','subject':'matematika','grade':'smp_8','material':n,'design':design,'variant':t+1,'authoring_file':'scripts/smp8_batch1/math_bank.py','authoring_file_sha256':digest(Path(__file__))}})
def calc(material,variant,design,level,prompt,answer,why,**cert):
 answer=F(answer);wrong=[answer+v for v in [1,-1,2,-2,3,4]if answer<0 or answer+v>=0]
 if cert.get('kind')in ['two_blue_no_replace','dice_not_sum']:
  wrong=[v for v in [answer+F(1,answer.denominator),answer-F(1,answer.denominator),answer+F(2,answer.denominator),answer-F(2,answer.denominator),F(0),F(1),F(1,2),F(1,3),F(2,3)]if 0<=v<=1 and v!=answer]
 add(material,variant,design,level,prompt,str(answer),list(map(str,wrong)),why,cert)
def text(material,variant,design,level,prompt,answer,wrong,why,**cert):add(material,variant,design,level,prompt,answer,wrong,why,cert)
def run():
 for t in range(5):
  a=3+t;b=5+t;k=t+2
  def q(material,design,level,prompt,answer,why,**cert):calc(material,t,design,level,prompt,answer,why,**cert)
  def txt(material,design,level,prompt,answer,wrong,why,**cert):text(material,t,design,level,prompt,answer,wrong,why,**cert)
  # 1. Powers and radicals. Parentheses and domains are explicit.
  q(1,'kuadrat','e',f'Berapa nilai {a}²?',a*a,f'Kuadrat berarti {a} dikalikan dirinya sendiri, bukan dua kali {a}.',kind='power',base=a,exponent=2)
  q(1,'pangkat-negatif-bilangan','e',f'Hitung (−{a})².',a*a,'Tanda negatif termasuk di dalam kurung; perkalian dua negatif bernilai positif.',kind='power',base=-a,exponent=2)
  q(1,'perkalian-pangkat','e',f'Tentukan 2^{k} × 2³.',2**(k+3),'Basis sama pada perkalian membuat eksponen dijumlahkan.',kind='power_product',base=2,exponents=[k,3])
  q(1,'pembagian-pangkat','e',f'Hitung 3^{k+2} ÷ 3^{k}.',9,'Kurangi eksponen karena basis sama dan bukan nol: tersisa 3².',kind='power_quotient',base=3,numerator=k+2,denominator=k)
  q(1,'pangkat-nol','e',f'Berapakah ({a+4})⁰?',1,'Setiap bilangan bukan nol berpangkat nol bernilai satu; basis pada soal ini bukan nol.',kind='power',base=a+4,exponent=0)
  q(1,'akar-kuadrat','e',f'Akar kuadrat utama dari {a*a} bernilai berapa?',a,'Akar kuadrat utama tidak negatif; kuadrat dari nilai itu sama dengan bilangan di dalam akar.',kind='sqrt_exact',N=a*a)
  q(1,'pangkat-negatif','m',f'Berapakah {a}^(−2)?',F(1,a*a),'Eksponen negatif berarti kebalikan dari pangkat positif, bukan hasil negatif.',kind='power',base=a,exponent=-2)
  q(1,'pangkat-bertingkat','m',f'Tentukan (2^{k})³.',2**(3*k),'Eksponen dikalikan ketika suatu pangkat dipangkatkan lagi.',kind='nested_power',base=2,inner=k,outer=3)
  txt(1,'sederhana-akar','m',f'Sederhanakan √{3*a*a}.',f'{a}√3',[f'{a+1}√3',f'{a}√6',str(3*a)],f'Faktorkan {3*a*a}={a*a}×3; akar faktor kuadratnya {a}.',kind='radical',N=3*a*a)
  q(1,'beda-tanda','m',f'Berapa (−{a})² − (−{a}²)? Notasi −{a}² pada kurung kedua berarti −({a}²).',2*a*a,'Suku pertama positif a², suku kedua negatif a². Mengurangkan yang negatif menjumlahkan dua a².',kind='signed_square_difference',a=a)
  q(1,'bentuk-baku-eksponen','m',f'{a}×10⁴ dikalikan 2×10³ menghasilkan ({2*a})×10⁷. Jika koefisien diubah agar 1≤koefisien<10, berapa eksponen 10 pada hasil akhir?',7+(2*a>=10),'Koefisien yang mencapai sepuluh diperkecil sepuluh kali, sehingga eksponen bertambah satu.',kind='scientific_exponent',coefficient=2*a,exponent=7)
  txt(1,'jumlah-akar-sejenis','m',f'Sederhanakan √{2*a*a} + √{2*(a+1)**2}.',f'{2*a+1}√2',[f'{2*a}√2',f'{2*a+1}√4',f'{a+1}√2'],'Keluarkan faktor kuadrat dari setiap akar, lalu jumlahkan koefisien karena bentuk akar sisanya sama.',kind='radical_sum',numbers=[2*a*a,2*(a+1)**2])
  exp=23+t
  q(1,'digit-satuan','h',f'Berapa digit satuan 7^{exp}?',[1,7,9,3][exp%4],'Digit satuan pangkat tujuh berulang 7,9,3,1. Gunakan sisa eksponen ketika dibagi empat.',kind='last_digit',base=7,exponent=exp)
  N=70+11*t
  q(1,'batas-akar','h',f'Berapa bilangan bulat terbesar yang tidak melebihi √{N}?',isqrt(N),'Cari dua kuadrat berurutan yang mengapit bilangan di dalam akar; jangan membulatkan ke bilangan terdekat.',kind='floor_sqrt',N=N)
  q(1,'eksponen-jumlah','h',f'2^x + 2^x = 2^{k+4}, dengan x bilangan bulat. Berapa x?',k+3,'Faktorkan menjadi 2×2^x=2^(x+1), lalu samakan eksponen.',kind='power_sum_exponent',base=2,count=2,target_exp=k+4)
  N=100+20*t;vs=[n for n in range(1,N+1)if isqrt(n)**2==n and isqrt(n)%2==0]
  q(1,'kuadrat-bersyarat','h',f'Ada berapa bilangan bulat 1≤n≤{N} yang √n merupakan bilangan bulat genap?',len(vs),'Sasaran adalah kuadrat dari 2,4,6,… yang masih dalam batas, bukan semua bilangan genap.',kind='even_square_count',N=N)
  txt(1,'akar-kuadrat-selisih','h',f'Sederhanakan √(({a}−{a+5})²).','5',['−5',str(2*a+5),'25'],'Akar kuadrat dari kuadrat bilangan sama dengan nilai mutlaknya; selisih di dalam kurung adalah negatif lima.',kind='sqrt_squared_difference',a=a,b=a+5)
  q(1,'pangkat-kongruensi','h',f'Berapakah sisa 2^{20+t} ketika dibagi 7?',pow(2,20+t,7),'Pangkat dua bersisa 2,4,1 secara berulang modulo 7. Cocokkan eksponen dengan siklus itu.',kind='modular_power',base=2,exponent=20+t,mod=7)
  q(1,'pangkat-rasio','h',f'Jika 3^p=({3**k}) dan 3^q=({3**(k+2)}), berapa 3^(q−p)?',9,'Selisih eksponen didapat dari pembagian 3^q oleh 3^p. Rasio nilai keduanya adalah sembilan.',kind='power_ratio',base=3,p=k,q=k+2)
  q(1,'batas-banyak-kuadrat','h',f'Berapa bilangan bulat x yang memenuhi {a}² < x² < ({a+4})²?',6,'Nilai mutlak x harus a+1,a+2,a+3. Masing-masing memberi pasangan positif dan negatif, sehingga enam nilai.',kind='square_interval_count',lo=a,hi=a+4)
  # 2. Functions: domain, range, non-injectivity and composition.
  q(2,'nilai-fungsi','e',f'f(x)=2x+{a}. Berapa f(4)?',8+a,'Ganti x dengan empat pada rumus fungsi; konstanta tetap ditambahkan.',kind='affine_eval',m=2,b=a,x=4)
  q(2,'cari-input','e',f'f(x)=x+{a}. Jika f(x)={a+7}, berapa x?',7,'Kurangkan konstanta a dari keluaran yang diketahui untuk mendapatkan masukan.',kind='affine_inverse',m=1,b=a,y=a+7)
  q(2,'nilai-konstan','e',f'Fungsi f mengirim setiap anggota domain {{1,2,…,{a}}} ke nilai 5. Berapa banyak anggota daerah hasilnya?',1,'Daerah hasil memuat nilai keluaran berbeda, bukan banyak masukan. Hanya nilai lima yang muncul.',kind='constant_range',domain=a,value=5)
  q(2,'pasangan-fungsi','e',f'f(x)=3x. Pasangan berurutan ({a},y) pada grafik mempunyai y berapa?',3*a,'Komponen kedua adalah hasil fungsi pada masukan a, yakni tiga kali a.',kind='affine_eval',m=3,b=0,x=a)
  q(2,'domain-hingga','e',f'Domain f adalah bilangan bulat 1 sampai {a}, termasuk kedua ujung. Ada berapa anggota domain?',a,'Banyak bilangan bulat dalam rentang inklusif dari satu sampai a ialah a.',kind='interval_count',lo=1,hi=a)
  q(2,'beda-nilai','e',f'f(x)=4x+{a}. Berapa f(3)−f(2)?',4,'Konstanta saling menghapus; perubahan masukan satu memberi perubahan keluaran empat.',kind='affine_difference',m=4,b=a,x1=3,x2=2)
  q(2,'nilai-negatif','m',f'f(x)=x²−{a}. Berapa f(−3)?',9-a,'Kuadrat masukan negatif tiga adalah sembilan; kemudian kurangi a.',kind='quadratic_eval',a=1,b=0,c=-a,x=-3)
  q(2,'komposisi','m',f'f(x)=2x+1 dan g(x)=x+{a}. Berapa f(g(3))?',7+2*a,'Hitung g(3) dahulu lalu jadikan hasilnya masukan f; urutan tidak boleh dibalik.',kind='affine_composition',f=[2,1],g=[1,a],x=3)
  q(2,'banyak-fungsi','m',f'Domain mempunyai {a} anggota dan kodomain 2 anggota. Setiap anggota domain harus mempunyai tepat satu keluaran. Ada berapa fungsi yang mungkin?',2**a,'Setiap masukan bebas memilih salah satu dari dua keluaran; gunakan aturan kali.',kind='function_count',domain=a,codomain=2)
  q(2,'range-kuadrat','m',f'f(x)=x² dengan domain bilangan bulat −{a} sampai {a}. Berapa anggota daerah hasil?',a+1,'Masukan positif dan negatif yang berlawanan mempunyai kuadrat sama; hasil berbeda 0² sampai a².',kind='square_range',lo=-a,hi=a)
  q(2,'rumus-dua-nilai','m',f'f(x)=mx+b, f(1)={a+2}, f(3)={a+8}. Berapa m?',3,'Perubahan keluaran enam untuk perubahan masukan dua memberi m=3.',kind='slope_points',points=[[1,a+2],[3,a+8]])
  q(2,'fungsi-bertingkat','m',f'f(x)=x+{a} jika x<0, dan f(x)=2x jika x≥0. Berapa f(−2)+f(2)?',a+2,'Masukan negatif memakai cabang pertama, masukan positif memakai cabang kedua: (a−2)+4.',kind='piecewise_sum',a=a,inputs=[-2,2])
  q(2,'komposisi-tidak-komutatif','h',f'f(x)=2x+{a}, g(x)=x+{b}. Berapa f(g(1))−g(f(1))?',b,'Kembangkan kedua komposisi. Semua suku sama kecuali tambahan b, sehingga selisihnya b.',kind='composition_difference',f=[2,a],g=[1,b],x=1)
  q(2,'titik-tetap','h',f'f(x)=−2x+{3*a}. Berapa bilangan x yang memenuhi f(x)=x?',a,'Persamaan −2x+3a=x memberi 3x=3a; x=a.',kind='fixed_point',m=-2,b=3*a)
  q(2,'input-kuadrat','h',f'f(x)=x²−1. Berapa bilangan bulat dalam domain −{a}≤x≤{a} yang mempunyai f(x)=8?',2,'Persamaan x²−1=8 memberi x=±3. Keduanya termasuk domain karena a≥3.',kind='quadratic_preimages',coeff=[1,0,-1],target=8,lo=-a,hi=a)
  q(2,'nilai-selalu-positif','h',f'f(x)=x²−{2*a}x+{a*a+1}. Berapa nilai minimum f pada bilangan real?',1,'Lengkapi kuadrat menjadi (x−a)²+1. Kuadrat tidak negatif dan nol saat x=a.',kind='quadratic_min',coeff=[1,-2*a,a*a+1])
  q(2,'fungsi-ke-dua-hasil','h',f'Ada {a} anggota domain dan dua anggota kodomain. Berapa fungsi yang memakai kedua anggota kodomain sebagai keluaran?',2**a-2,'Kurangi dua fungsi konstan dari semua 2^a fungsi; sisanya memakai kedua keluaran.',kind='onto_two',domain=a)
  q(2,'batas-domain','h',f'f(x)=3x+1 hanya menerima x bulat 0 sampai {a}. Ada berapa masukan yang menghasilkan nilai genap?',sum((3*x+1)%2==0 for x in range(a+1)),'Keluaran genap terjadi bila x ganjil. Hitung anggota ganjil dalam domain yang diberikan.',kind='affine_parity_count',m=3,b=1,lo=0,hi=a,parity=0)
  q(2,'dua-fungsi-bertemu','h',f'f(x)=2x+{a}, g(x)=5x−{2*a}. Untuk masukan yang sama, keduanya berpotongan di x berapa?',a,'Samakan 2x+a=5x−2a; hasilnya 3x=3a.',kind='affine_intersection_x',f=[2,a],g=[5,-2*a])
  q(2,'fungsi-dari-grafik','h',f'Grafik fungsi linear melalui ({a},2) dan ({a+2},8). Berapa masukan yang menghasilkan keluaran 14?',a+4,'Keluaran naik enam ketika masukan naik dua. Dari keluaran delapan ke empat belas perlu dua langkah masukan lagi.',kind='linear_target',points=[[a,2],[a+2,8]],target=14)
  units_3_to_8(t,q,txt,a,b,k)
 return BANK

def units_3_to_8(t,q,txt,a,b,k):
  # 3. Lines: gradients, intercepts, parallelism, perpendicularity and feasible intersections.
  q(3,'gradien-rumus','e',f'Pada garis y={a}x−4, berapa gradiennya?',a,'Pada bentuk y=mx+c, koefisien x adalah gradien m.',kind='line_slope',m=a,b=-4)
  q(3,'titik-potong-y','e',f'Garis y=2x+{a} memotong sumbu y pada ordinat berapa?',a,'Pada sumbu y, x=0 sehingga ordinatnya sama dengan konstanta.',kind='line_y_intercept',m=2,b=a)
  q(3,'nilai-garis','e',f'Titik dengan absis 3 berada pada y={a}x+1. Berapa ordinatnya?',3*a+1,'Substitusikan nilai x ke persamaan garis.',kind='affine_eval',m=a,b=1,x=3)
  q(3,'gradien-dua-titik','e',f'Garis melalui (1,{a}) dan (3,{a+4}). Berapa gradiennya?',2,'Gradien = perubahan y dibagi perubahan x, yakni 4/2.',kind='slope_points',points=[[1,a],[3,a+4]])
  q(3,'garis-mendatar','e',f'Berapa gradien garis y={a+5}?',0,'Nilai y tidak berubah saat x berubah, sehingga gradien nol.',kind='horizontal_slope',y=a+5)
  txt(3,'garis-tegak','e',f'Bagaimana gradien garis x={a} dinyatakan?','tidak terdefinisi.',['0','1',str(a)],'Untuk dua titik pada garis ini perubahan x nol; pembagian untuk gradien tidak terdefinisi.',kind='vertical_slope',x=a)
  q(3,'melalui-titik','m',f'Garis bergradien 3 melalui (2,{a}). Jika ditulis y=3x+c, berapa c?',a-6,'Substitusikan titik: a=3×2+c sehingga c=a−6.',kind='intercept_from_point',m=3,point=[2,a])
  q(3,'sejajar','m',f'Garis P: y={a}x+1. Garis Q sejajar P dan melalui (0,7). Berapa gradien Q?',a,'Dua garis sejajar yang bukan tegak memiliki gradien sama; konstanta berbeda tidak mengubah gradien.',kind='parallel_slope',m=a)
  q(3,'tegak-lurus','m',f'Garis P bergradien {a}. Garis Q tegak lurus P. Berapa gradien Q?',F(-1,a),'Gradien dua garis tak tegak yang saling tegak lurus mempunyai hasil kali −1.',kind='perpendicular_slope',m=a)
  q(3,'potong-sumbu-x','m',f'Garis y=2x−{2*a} memotong sumbu x pada absis berapa?',a,'Pada sumbu x, y=0. Persamaan 2x−2a=0 memberi x=a.',kind='line_x_intercept',m=2,b=-2*a)
  q(3,'bentuk-umum','m',f'Persamaan {a}x+2y=10 mempunyai gradien berapa?',F(-a,2),'Ubah menjadi y=−a/2 x+5. Koefisien x adalah gradien.',kind='general_line_slope',A=a,B=2,C=10)
  q(3,'laju-perubahan','m',f'Biaya model y=4x+{a} token. Jika x bertambah dari 2 ke 7, berapa kenaikan biaya?',20,'Komponen tetap saling menghapus; kenaikan biaya 4×(7−2)=20.',kind='affine_difference',m=4,b=a,x1=7,x2=2)
  q(3,'titik-potong-dua','h',f'Garis y=2x+{a} dan y=−x+{4*a} berpotongan pada x berapa?',a,'Samakan ordinat kedua garis: 3x=3a.',kind='affine_intersection_x',f=[2,a],g=[-1,4*a])
  q(3,'luas-intersep','h',f'Garis x+2y={2*a} dan kedua sumbu membatasi segitiga pada kuadran pertama. Berapa luasnya?',a*a,'Titik potong sumbu adalah (2a,0) dan (0,a). Luas segitiga siku-siku 1/2×2a×a=a².',kind='intercept_area',A=1,B=2,C=2*a)
  q(3,'parameter-sejajar','h',f'Garis (k+1)x+2y=7 sejajar dengan y=−{a}x+4. Berapa k?',2*a-1,'Gradien garis pertama −(k+1)/2. Samakan dengan −a, sehingga k=2a−1.',kind='parallel_parameter',m=-a,B=2,offset=1)
  q(3,'jarak-horizontal','h',f'Garis y={a}x+1 dan y={a}x−5 dipotong garis mendatar y=7. Berapa jarak horizontal dua titik potongnya?',F(6,a),'Absis kedua titik berbeda sebesar selisih konstanta dibagi gradien: 6/a. Ini jarak horizontal, bukan jarak tegak lurus antargaris.',kind='horizontal_gap',m=a,b1=1,b2=-5,y=7)
  q(3,'jumlah-titik-bulat','h',f'Ada berapa titik dengan koordinat bulat pada garis y=2x+{a} yang memenuhi 0≤x≤{a+3}?',a+4,'Setiap x bulat dalam interval memberi satu y bulat. Batas inklusif memuat a+4 nilai x.',kind='integer_line_points',m=2,b=a,lo=0,hi=a+3)
  q(3,'saling-tegak-dari-titik','h',f'Garis melalui (0,0) dan ({a},1). Garis tegak lurusnya melalui (1,2). Berapa ordinat garis kedua ketika x=3?',2-2*a,'Gradien pertama 1/a, maka kedua −a. Dari x=1 ke 3, perubahan y adalah −2a.',kind='perpendicular_point_eval',first=[[0,0],[a,1]],point=[1,2],x=3)
  q(3,'garis-melalui-perpotongan','h',f'Garis P: y=x+{a} dan Q: y=−x+{3*a}. Garis R melalui titik potong P,Q serta (0,0). Berapa gradien R?',2,'Titik potong P dan Q adalah (a,2a); karena a tidak nol, gradien R=2a/a=2.',kind='intersection_origin_slope',f=[1,a],g=[-1,3*a])
  q(3,'potong-satu-domain','h',f'f(x)={a}x+1 dan g(x)=({a+2})x−5. Domain keduanya hanya bilangan bulat 0≤x≤{a}. Ada berapa masukan dengan f(x)=g(x)?',1,'Persamaan memberi x=3, dan tiga berada dalam seluruh domain yang diberikan karena a≥3.',kind='finite_affine_equal',f=[a,1],g=[a+2,-5],lo=0,hi=a)
  # 4. Linear systems: check both equations and state the domain.
  x=a;y=b
  q(4,'jumlah-dua','e',f'x+y={x+y} dan x−y={x-y}. Berapa x?',x,'Jumlahkan kedua persamaan untuk menghilangkan y, lalu bagi dua.',kind='system',rows=[[1,1,x+y],[1,-1,x-y]],target='x')
  q(4,'selisih-dua','e',f'x+y={x+y} dan x−y={x-y}. Berapa y?',y,'Kurangkan persamaan kedua dari pertama untuk memperoleh 2y.',kind='system',rows=[[1,1,x+y],[1,-1,x-y]],target='y')
  q(4,'substitusi','e',f'y=x+2 dan x+y={2*a+2}. Berapa x?',a,'Ganti y pada persamaan kedua dengan x+2, sehingga 2x=2a.',kind='system',rows=[[-1,1,2],[1,1,2*a+2]],target='x')
  q(4,'cek-satu-komponen','e',f'x=2 dan 3x+y={a+6}. Berapa y?',a,'Substitusi x=2 menghasilkan 6+y=a+6, jadi y=a.',kind='system',rows=[[1,0,2],[3,1,a+6]],target='y')
  q(4,'koefisien-sama','e',f'2x+y={2*x+y} dan x+y={x+y}. Berapa x?',x,'Kurangkan persamaan kedua dari pertama; koefisien y saling menghapus.',kind='system',rows=[[2,1,2*x+y],[1,1,x+y]],target='x')
  q(4,'harga-paket','e',f'Satu buku dan satu pensil berharga {a+2} token. Buku berharga {a} token. Berapa harga pensil?',2,'Kurangi harga buku dari total satu pasangan; harga pensil dua token.',kind='system',rows=[[1,1,a+2],[1,0,a]],target='y')
  q(4,'dua-koefisien','m',f'2x+3y={2*x+3*y} dan x+2y={x+2*y}. Berapa y?',y,'Gandakan persamaan kedua lalu kurangi persamaan pertama untuk menghilangkan x.',kind='system',rows=[[2,3,2*x+3*y],[1,2,x+2*y]],target='y')
  q(4,'tanda-negatif','m',f'3x−y={3*x-y} dan x+y={x+y}. Berapa x?',x,'Jumlahkan persamaan: 4x sama dengan jumlah ruas kanan.',kind='system',rows=[[3,-1,3*x-y],[1,1,x+y]],target='x')
  q(4,'harga-dua-paket','m',f'Dua buku dan satu pensil berharga {2*a+3} token; satu buku dan dua pensil {a+6}. Harga barang sejenis sama. Berapa harga satu buku?',a,'Dua persamaan linear mempunyai solusi harga buku a dan pensil tiga; substitusi kembali memeriksa keduanya.',kind='system',rows=[[2,1,2*a+3],[1,2,a+6]],target='x')
  q(4,'ternak-model','m',f'Kandang model memuat {a+4} hewan, semuanya ayam berkaki dua atau kambing berkaki empat. Jumlah kaki {2*a+16}. Berapa kambing?',4,'Jika semuanya ayam, kaki 2a+8. Selisih delapan berasal dari dua kaki tambahan per kambing, jadi ada empat.',kind='animals',heads=a+4,legs=2*a+16)
  txt(4,'tak-konsisten','m',f'x+y={a} dan 2x+2y={2*a+1}. Banyak solusi realnya …','tidak ada.',['tepat satu.','tak terhingga.','tepat dua.'],'Penggandaan persamaan pertama seharusnya memberi ruas kanan 2a, bukan 2a+1; syarat saling bertentangan.',kind='system_classify',rows=[[1,1,a],[2,2,2*a+1]])
  txt(4,'bergantung','m',f'x+y={a} dan 2x+2y={2*a}. Banyak solusi realnya …','tak terhingga.',['tidak ada.','tepat satu.','tepat dua.'],'Persamaan kedua hanya kelipatan pertama; setiap titik pada garis pertama memenuhi keduanya.',kind='system_classify',rows=[[1,1,a],[2,2,2*a]])
  q(4,'kisi-bilangan-bulat','h',f'x dan y bilangan bulat tidak negatif dengan x+y={a+6} dan 2x+3y≤{3*(a+6)-4}. Ada berapa pasangan (x,y)?',a+3,'Substitusi y=N−x membuat biaya 3N−x≤3N−4, sehingga x≥4. Nilai x dari empat sampai N memberi N−3 pasangan.',kind='integer_system_inequality',N=a+6,prices=[2,3],budget=3*(a+6)-4)
  q(4,'campuran-solusi','h',f'Jumlah dua bilangan adalah {a+9}. Tiga kali bilangan pertama dikurangi dua kali bilangan kedua adalah {3*a-18}. Berapa hasil kali kedua bilangan?',9*a,'Sistem memberi bilangan pertama a dan kedua sembilan. Periksa kedua hubungan sebelum mengalikan.',kind='system',rows=[[1,1,a+9],[3,-2,3*a-18]],target='product')
  q(4,'perubahan-ruas','h',f'Sistem x+y={a+7}, 2x−y={2*a-7} mempunyai solusi (x,y). Jika kedua ruas kanan dinaikkan 3, berapa perubahan x?',2,'Perubahan memenuhi Δx+Δy=3 dan 2Δx−Δy=3; menjumlahkan memberi 3Δx=6.',kind='system_delta',rows=[[1,1,a+7],[2,-1,2*a-7]],delta=[3,3],target='x')
  q(4,'parameter-tunggal','h',f'x+y={a+4} dan 2x+ky={2*a+8}. Untuk nilai k berapa sistem mempunyai tak terhingga solusi?',2,'Agar dua persamaan sebanding, persamaan kedua harus dua kali yang pertama; maka k=2.',kind='dependent_parameter',first=[1,1,a+4],second=[2,None,2*a+8])
  q(4,'umur','h',f'Umur P dan Q sekarang berjumlah {3*a+4}. Dua tahun lalu umur P dua kali umur Q. Berapa umur P sekarang?',2*a+2,'Misalkan umur sekarang P,Q. Hubungan P−2=2(Q−2) memberi P−2Q=−2. Gabungkan dengan jumlah umur.',kind='system',rows=[[1,1,3*a+4],[1,-2,-2]],target='x')
  q(4,'persamaan-pecahan','h',f'x/2+y/3={F(x,2)+F(y,3)} dan x−y={x-y}. Berapa x+y?',x+y,'Kalikan persamaan pertama dengan enam untuk menghilangkan penyebut, kemudian selesaikan bersama persamaan selisih.',kind='system',rows=[[3,2,3*x+2*y],[1,-1,x-y]],target='sum')
  q(4,'solusi-satu-kuadran','h',f'x+y={a} dan x−y=2. Berapa x²+y²?',F(a*a+4,2),'Gunakan identitas (x+y)²+(x−y)²=2(x²+y²), sehingga hasil (a²+4)/2.',kind='system',rows=[[1,1,a],[1,-1,2]],target='square_sum')
  q(4,'maksimum-kisi','h',f'x,y bulat tidak negatif memenuhi 2x+3y={6*a}. Berapa nilai x+y terbesar?',3*a,'Untuk jumlah biaya tetap, jenis x lebih murah per unit. Nilai maksimum tercapai saat y=0 dan x=3a.',kind='integer_linear_max',A=2,B=3,C=6*a)
  # 5. The right-angle hypothesis is stated, including for converse problems.
  q(5,'hipotenusa','e',f'Segitiga siku-siku mempunyai kaki {3*k} dan {4*k} cm. Berapa hipotenusanya?',5*k,'Gunakan akar jumlah kuadrat kedua kaki; ini kelipatan tripel 3–4–5.',kind='hypotenuse',legs=[3*k,4*k])
  q(5,'kaki-hilang','e',f'Hipotenusa segitiga siku-siku {5*k} cm dan satu kaki {3*k}. Berapa kaki lainnya?',4*k,'Kuadrat kaki yang dicari adalah selisih kuadrat hipotenusa dan kaki diketahui.',kind='leg',hypotenuse=5*k,leg=3*k)
  q(5,'diagonal-persegi-panjang','e',f'Persegi panjang bersisi {5*k} dan {12*k} cm. Berapa panjang diagonalnya?',13*k,'Diagonal membentuk segitiga siku-siku dengan sisi persegi panjang; gunakan tripel 5–12–13.',kind='hypotenuse',legs=[5*k,12*k])
  q(5,'kuadrat-hipotenusa','e',f'Kaki segitiga siku-siku 2 cm dan {a} cm. Berapa kuadrat panjang hipotenusa?',4+a*a,'Teorema memberi c² sama dengan jumlah kuadrat kaki, sehingga tidak perlu mengakarkan hasilnya.',kind='hypotenuse_squared',legs=[2,a])
  q(5,'jarak-koordinat','e',f'Titik A=(0,0) dan B=({3*k},{4*k}). Berapa jarak lurus A ke B?',5*k,'Selisih koordinat menjadi dua kaki segitiga siku-siku; akar jumlah kuadratnya 5k.',kind='point_distance',A=[0,0],B=[3*k,4*k])
  txt(5,'syarat-pakai','e',f'Segitiga memiliki dua sisi {a} cm dan {b} cm, tetapi sudut di antaranya belum diketahui. Apakah sisi ketiga boleh langsung dihitung sebagai √({a}²+{b}²)?','belum boleh; sudut di antara kedua sisi harus siku-siku.',['boleh untuk semua segitiga.','boleh jika gambar tampak miring.','boleh hanya karena dua sisi diketahui.'],'Jumlah kuadrat dua sisi sama dengan kuadrat sisi di depannya hanya ketika kedua sisi itu merupakan kaki sudut siku-siku.',kind='right_angle_condition',sides=[a,b])
  q(5,'tinggi-tangga','m',f'Tangga model panjang {13*k} satuan bersandar pada dinding tegak. Kaki tangga berjarak {5*k} dari dinding dan lantai mendatar. Berapa tinggi ujungnya?',12*k,'Dinding dan lantai membentuk sudut siku-siku. Tinggi diperoleh dari selisih kuadrat panjang tangga dan jarak kaki.',kind='leg',hypotenuse=13*k,leg=5*k)
  q(5,'luas-segitiga-siku','m',f'Segitiga siku-siku mempunyai hipotenusa {5*k} dan kaki {3*k}. Berapa luasnya?',6*k*k,'Kaki lain 4k; luas setengah hasil kali kedua kaki, yakni 6k².',kind='right_triangle_area',hypotenuse=5*k,leg=3*k)
  q(5,'keliling','m',f'Segitiga siku-siku mempunyai kaki {8*k} dan {15*k}. Berapa kelilingnya?',40*k,'Hipotenusa 17k, sehingga keliling (8+15+17)k=40k.',kind='right_triangle_perimeter',legs=[8*k,15*k])
  q(5,'persegi-diagonal','m',f'Diagonal persegi panjangnya {2*a} cm. Berapa luas perseginya?',2*a*a,'Untuk persegi, diagonal kuadrat sama dengan dua kali sisi kuadrat. Luas = d²/2.',kind='square_from_diagonal',diagonal=2*a)
  q(5,'jarak-selisih','m',f'A=({a},2), B=({a+6},10). Berapa jarak AB?',10,'Selisih koordinat enam dan delapan; panjang lurusnya sepuluh.',kind='point_distance',A=[a,2],B=[a+6,10])
  txt(5,'kebalikan-teorema','m',f'Sisi segitiga {3*k},{4*k},{5*k}. Jenis sudut di depan sisi terpanjang ialah …','siku-siku.',['lancip.','tumpul.','tidak dapat diperiksa dari panjang sisi.'],'Kuadrat sisi terpanjang sama dengan jumlah dua kuadrat lainnya, sehingga kebalikan teorema membuktikan sudut siku-siku.',kind='triangle_angle_type',sides=[3*k,4*k,5*k])
  q(5,'diagonal-ruang','h',f'Balok bersisi {2*k},{3*k},{6*k} satuan. Berapa panjang diagonal ruangnya?',7*k,'Gunakan Pythagoras dua kali: kuadrat diagonal ruang adalah jumlah kuadrat tiga rusuk tegak lurus, 49k².',kind='space_diagonal',sides=[2*k,3*k,6*k])
  q(5,'luas-sama-kaki','h',f'Segitiga sama kaki bersisi sama {5*k} dan alas {6*k}. Berapa luasnya?',12*k*k,'Garis tinggi membagi alas menjadi 3k dan 3k. Tinggi 4k; luas 1/2×6k×4k.',kind='isosceles_area',equal=5*k,base=6*k)
  q(5,'jarak-pada-permukaan','h',f'Pada permukaan balok bersisi {3*k},{4*k},{5*k}, dua sudut berseberangan dihubungkan lintasan yang melewati tepat dua bidang dengan pasangan lebar {3*k}+{4*k} dan panjang {5*k}. Berapa kuadrat panjang lintasan lurus setelah dua bidang itu dibentangkan?',74*k*k,'Bentangan yang disebut berbentuk persegi panjang 7k×5k. Kuadrat diagonalnya (7k)²+(5k)²=74k². Ini hanya bentangan yang ditetapkan.',kind='unfold_diagonal_squared',widths=[3*k,4*k],length=5*k)
  q(5,'segitiga-bulat','h',f'Kaki x,y segitiga siku-siku bilangan bulat positif, x≤y, dengan hipotenusa {5*k}. Ada berapa pasangan kaki?',sum(x*x+y*y==(5*k)**2 for x in range(1,5*k)for y in range(x,5*k)),'Enumerasi kaki positif dengan x≤y dan uji jumlah kuadrat. Pembatas urutan menghindari pasangan terhitung dua kali.',kind='integer_right_triangles',hypotenuse=5*k)
  q(5,'selisih-kaki','h',f'Segitiga siku-siku mempunyai kaki y dan y+{k}, hipotenusa {5*k}. Berapa kaki yang lebih pendek?',3*k,'Persamaan y²+(y+k)²=25k² memberi y=3k sebagai solusi panjang positif.',kind='legs_difference',difference=k,hypotenuse=5*k)
  q(5,'jarak-pusat-persegi','h',f'Persegi panjang berukuran {6*k}×{8*k}. Berapa jarak pusatnya ke salah satu sudut?',5*k,'Pusat membagi dua diagonal. Diagonal 10k, sehingga jarak pusat ke sudut 5k.',kind='center_to_corner',sides=[6*k,8*k])
  q(5,'belah-ketupat','h',f'Belah ketupat mempunyai diagonal {6*k} dan {8*k}. Berapa kelilingnya?',20*k,'Diagonal saling membagi dua tegak lurus. Sisi √((3k)²+(4k)²)=5k, keliling 20k.',kind='rhombus_perimeter',diagonals=[6*k,8*k])
  txt(5,'banding-sudut','h',f'Segitiga bersisi {2*k},{3*k},{4*k}. Sudut di depan sisi {4*k} adalah …','tumpul.',['siku-siku.','lancip.','pasti nol.'],'Jumlah kuadrat dua sisi kecil 13k² lebih kecil dari kuadrat sisi besar 16k², sehingga sudut di depan sisi terbesar tumpul.',kind='triangle_angle_type',sides=[2*k,3*k,4*k])
  # 6. Ordered transformation composition, centers and orientation.
  q(6,'translasi-x','e',f'Titik ({a},2) ditranslasi oleh vektor (3,−1). Berapa absis bayangannya?',a+3,'Translasi menambahkan komponen vektor pada koordinat yang bersesuaian.',kind='transform_component',point=[a,2],ops=[['translate',3,-1]],component=0)
  q(6,'refleksi-x','e',f'Titik ({a},−4) dicerminkan pada sumbu x. Berapa ordinat bayangannya?',4,'Pencerminan sumbu x mempertahankan x dan membalik tanda y.',kind='transform_component',point=[a,-4],ops=[['reflect_x']],component=1)
  q(6,'refleksi-y','e',f'Titik ({a},2) dicerminkan pada sumbu y. Berapa absis bayangannya?',-a,'Pencerminan sumbu y membalik tanda x dan mempertahankan y.',kind='transform_component',point=[a,2],ops=[['reflect_y']],component=0)
  q(6,'rotasi-180','e',f'Titik ({a},3) diputar 180° dengan pusat O=(0,0). Berapa ordinat bayangannya?',-3,'Rotasi setengah putaran terhadap asal mengubah (x,y) menjadi (−x,−y).',kind='transform_component',point=[a,3],ops=[['rotate',180]],component=1)
  q(6,'dilatasi-asal','e',f'Titik ({a},2) didilatasi faktor 3 dengan pusat asal. Berapa absis bayangannya?',3*a,'Dilatasi berpusat asal mengalikan setiap koordinat dengan faktor skala.',kind='transform_component',point=[a,2],ops=[['dilate',3,0,0]],component=0)
  q(6,'vektor-translasi','e',f'Titik P=({a},2) berpindah ke Q=({a+5},−1) oleh translasi. Berapa komponen mendatar vektornya?',5,'Komponen vektor mendatar adalah absis akhir dikurangi awal.',kind='translation_vector_component',P=[a,2],Q=[a+5,-1],component=0)
  q(6,'rotasi-90','m',f'Titik ({a},2) diputar 90° berlawanan arah jarum jam berpusat asal. Berapa absis bayangannya?',-2,'Aturan rotasi 90° berlawanan arah jarum jam adalah (x,y)→(−y,x).',kind='transform_component',point=[a,2],ops=[['rotate',90]],component=0)
  q(6,'refleksi-diagonal','m',f'Titik ({a},−2) dicerminkan pada garis y=x. Berapa ordinat bayangannya?',a,'Pencerminan pada y=x menukar komponen x dan y.',kind='transform_component',point=[a,-2],ops=[['reflect_diag']],component=1)
  q(6,'translasi-berurutan','m',f'Titik ({a},1) ditranslasi (2,3), lalu (−5,2). Berapa absis akhirnya?',a-3,'Jumlahkan komponen mendatar dua translasi: 2−5=−3, lalu tambahkan ke titik awal.',kind='transform_component',point=[a,1],ops=[['translate',2,3],['translate',-5,2]],component=0)
  q(6,'pusat-dilatasi','m',f'Titik P=({a},4) didilatasi faktor 2 dengan pusat C=(1,1). Berapa absis bayangannya?',2*a-1,'Gunakan C+2(P−C), bukan mengalikan koordinat P tanpa memperhatikan pusat.',kind='transform_component',point=[a,4],ops=[['dilate',2,1,1]],component=0)
  q(6,'skala-luas','m',f'Bangun luas {a} cm² didilatasi faktor 3. Berapa luas bayangannya?',9*a,'Luas berubah menurut kuadrat faktor skala, sehingga dikalikan sembilan.',kind='area_dilation',area=a,factor=3)
  q(6,'input-translasi','m',f'Bayangan titik P sesudah translasi ({a},−2) adalah (10,3). Berapa absis P?',10-a,'Kurangkan komponen translasi dari koordinat bayangan untuk mendapatkan koordinat semula.',kind='inverse_translation_component',image=[10,3],vector=[a,-2],component=0)
  q(6,'urutan-cermin-translasi','h',f'Titik ({a},2) dicerminkan pada sumbu y, lalu ditranslasi (3,1). Berapa absis akhirnya?',3-a,'Cermin lebih dahulu memberi −a, lalu translasi menambah tiga. Menukar urutan memberi hasil lain.',kind='transform_component',point=[a,2],ops=[['reflect_y'],['translate',3,1]],component=0)
  q(6,'komposisi-putaran','h',f'Titik ({a},2) diputar 90° berlawanan arah jarum jam terhadap asal, kemudian dicerminkan pada sumbu x. Berapa ordinat akhirnya?',-a,'Putaran memberi (−2,a); cermin sumbu x mengubahnya menjadi (−2,−a).',kind='transform_component',point=[a,2],ops=[['rotate',90],['reflect_x']],component=1)
  q(6,'dua-cermin-sejajar','h',f'Titik ({a},2) dicerminkan pada garis x=1 lalu x=4. Berapa absis akhirnya?',a+6,'Cermin pertama x→2−x; kedua x→8−x. Komposisi memberi x+6.',kind='transform_component',point=[a,2],ops=[['reflect_vertical',1],['reflect_vertical',4]],component=0)
  q(6,'jarak-translasi','h',f'Bangun ditranslasi oleh vektor ({3*k},{4*k}). Berapa jarak lurus setiap titik ke bayangannya?',5*k,'Jarak translasi sama dengan panjang vektor, akar jumlah kuadrat dua komponennya.',kind='translation_length',vector=[3*k,4*k])
  q(6,'dilatasi-balik','h',f'Luas bayangan suatu bangun sesudah dilatasi faktor 2 adalah {12*a} cm². Berapa luas awalnya?',3*a,'Faktor luasnya empat; bagi luas bayangan dengan empat.',kind='inverse_area_dilation',area=12*a,factor=2)
  q(6,'pusat-putar-bukan-asal','h',f'Titik P=({a},3) diputar 180° terhadap C=(1,2). Berapa absis bayangannya?',2-a,'Titik pusat menjadi titik tengah P dan bayangannya; x bayangan =2x pusat−x awal.',kind='rotate_180_center_component',point=[a,3],center=[1,2],component=0)
  q(6,'beda-dua-urutan','h',f'P=({a},2). Cara A: translasi (3,0) lalu cermin sumbu y. Cara B: cermin sumbu y lalu translasi (3,0). Berapa selisih absis hasil B dikurangi A?',6,'Cara A memberi −a−3; cara B −a+3. Selisih enam, menunjukkan dua operasi ini tidak saling tukar.',kind='transform_order_difference',point=[a,2],first=['translate',3,0],second=['reflect_y'],component=0)
  q(6,'titik-tetap-dilatasi','h',f'Dilatasi faktor {a} dengan pusat C=(2,3) mempunyai berapa titik tetap pada bidang, bila a≠1?',1,'Persamaan P=C+a(P−C) memberi (1−a)(P−C)=0. Karena a≠1, hanya P=C yang tetap.',kind='dilation_fixed_count',factor=a,center=[2,3])
  # 7–8 only need new hard items; 80 relevant published prerequisites fill each packet.
  q(7,'permukaan-balok','h',f'Balok bersisi {a},{a+1},2 cm. Berapa luas permukaannya?',2*(a*(a+1)+2*a+2*(a+1)),'Jumlahkan luas tiga pasangan bidang: 2(pl+pt+lt). Tidak sama dengan volume.',kind='box_surface',sides=[a,a+1,2])
  q(7,'kubus-dicat','h',f'Kubus utuh tersusun dari {a}×{a}×{a} kubus kecil. Semua permukaan luarnya dicat lalu dipisah. Berapa kubus kecil tepat dua sisinya bercat?',12*(a-2),'Kubus yang tepat dua sisi bercat terletak pada tepi tetapi bukan sudut. Ada 12 tepi, masing-masing a−2 kubus.',kind='painted_cube',n=a,painted_faces=2)
  q(7,'kotak-terbuka','h',f'Kotak tanpa tutup berbentuk balok dengan alas {a}×{a+2} cm dan tinggi 3. Berapa luas bahan untuk alas dan empat dinding, tanpa sambungan atau sisa potongan?',a*(a+2)+6*a+6*(a+2),'Jumlahkan satu alas dan dua pasang dinding; bidang atas tidak dihitung.',kind='open_box_area',sides=[a,a+2,3])
  q(7,'volume-gabungan-tak-tumpang','h',f'Dua balok masing-masing berukuran {a}×2×3 dan {a+1}×2×3 cm digabung tanpa tumpang tindih. Berapa volume gabungannya?',6*(2*a+1),'Volume aditif karena bagian tidak tumpang tindih; jumlahkan dua hasil perkalian rusuk.',kind='sum_box_volumes',boxes=[[a,2,3],[a+1,2,3]])
  q(8,'rerata-berbobot','h',f'Kelompok A terdiri {a} data dengan rata-rata 4, B {b} data dengan rata-rata 7. Berapa rerata gabungan?',F(4*a+7*b,a+b),'Kalikan tiap rata-rata dengan jumlah data, jumlahkan total, kemudian bagi banyak data seluruhnya.',kind='weighted_mean',values=[4,7],weights=[a,b])
  q(8,'dua-ambil-tanpa-kembali','h',f'Kantong memuat {a} bola merah dan {b} biru sama ukuran. Dua bola dipilih seragam tanpa pengembalian. Berapa peluang kedua bola biru?',F(b*(b-1),(a+b)*(a+b-1)),'Peluang biru pertama b/(a+b), lalu (b−1)/(a+b−1) karena bola tidak dikembalikan.',kind='two_blue_no_replace',red=a,blue=b)
  q(8,'median-dan-data-hilang','h',f'Data terurut adalah 2,{a},x,{a+4},{a+8}. Median ditetapkan {a+2}. Berapa x?',a+2,'Karena dua data berada di bawah dan dua di atas median yang diminta, nilai tengah x harus tepat sama dengan median.',kind='missing_middle',known=[2,a,a+4,a+8],median=a+2)
  q(8,'peluang-komplemen','h',f'Dua dadu adil 1–6 dilempar independen. Berapa peluang jumlahnya bukan {t+4}?',F(36-sum(i+j==t+4 for i in range(1,7)for j in range(1,7)),36),'Hitung pasangan terurut yang berjumlah target lalu kurangkan peluangnya dari satu; ruang sampel 36 pasangan sama mungkin.',kind='dice_not_sum',target=t+4)

if __name__=='__main__':
 bank=run()
 for n,items in bank.items():
  expected={'mudah':30,'sedang':30,'sulit':40}if n<7 else{'sulit':20}
  assert Counter(x['difficulty']for x in items)==expected,(n,Counter(x['difficulty']for x in items))
  assert len({x['prompt']for x in items})==len(items),n
 save(HERE/'MATH-NEW.json',bank);print('Mathematics drafted:',{n:len(a)for n,a in bank.items()})
