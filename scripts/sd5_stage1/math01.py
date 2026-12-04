from common import *
def build():
 m=Material('matematika',1)
 for j in range(3):
  a=[34625,34875,34985][j]
  m.number('mudah','nilai tempat',f'Pada bilangan {fmt(a)}, berapakah nilai angka 4?',4000,'Angka 4 berada pada tempat ribuan, sehingga nilainya 4 × 1.000 = 4.000.','4*1000',offsets=(400,-3600,40000))
  a=52000+j*1000+307
  m.number('mudah','bentuk panjang',f'Sebuah bilangan terdiri atas {52+j} ribuan, 3 ratusan, dan 7 satuan. Bilangan apakah itu?',a,f'Gabungkan {(52+j)} × 1.000, 3 × 100, dan 7 × 1. Tidak ada puluhan.',f'({52+j})*1000+3*100+7',offsets=(63,-270,3000))
  a=37460+j*1010;v=((a+500)//1000)*1000
  m.number('mudah','pembulatan',f'Jumlah pengunjung pameran tercatat {fmt(a)} orang. Jika dibulatkan ke ribuan terdekat, catatan itu menjadi berapa orang?',v,f'Bandingkan {fmt(a)} dengan dua kelipatan 1.000 yang mengapitnya. Kelipatan terdekat ialah {fmt(v)}.',f'min(range(0,100001,1000),key=lambda x:abs(x-{a}))',offsets=(1000,-1000,500),unit=' orang')
  a,b=24675+j*207,18248+j*113
  m.number('mudah','penjumlahan',f'Gudang menerima {fmt(a)} lembar kertas pada Senin dan {fmt(b)} lembar pada Selasa. Berapa lembar yang diterima selama dua hari itu?',a+b,f'Jumlahkan kedua kiriman: {fmt(a)} + {fmt(b)} = {fmt(a+b)}.',f'{a}+{b}',unit=' lembar',offsets=(100,-100,1000))
  a,b=70000+j*1000,28640+j*120
  m.number('mudah','pengurangan',f'Dari {fmt(a)} bibit yang disiapkan, {fmt(b)} bibit telah dibagikan. Berapa bibit yang belum dibagikan?',a-b,f'Sisa bibit adalah {fmt(a)} − {fmt(b)} = {fmt(a-b)}.',f'{a}-{b}',unit=' bibit',offsets=(100,-100,1000))
  a,b=125+25*j,24+4*j
  m.number('mudah','perkalian',f'Setiap kotak memuat {a} kartu. Berapa kartu dalam {b} kotak yang terisi penuh?',a*b,f'Banyak kartu sama dengan {a} × {b} = {fmt(a*b)}.',f'{a}*{b}',unit=' kartu',offsets=(a,-a,100))
  b,q=12+3*j,304+17*j;a=b*q
  m.number('mudah','pembagian',f'Sebanyak {fmt(a)} ubin dibagi rata ke {b} peti. Berapa ubin dalam setiap peti?',q,f'{b} × {q} = {fmt(a)}, sehingga setiap peti berisi {q} ubin.',f'{a}//{b}',unit=' ubin',offsets=(10,-10,1))
  a,b=1001+101*j,6+j
  m.number('mudah','sisa pembagian',f'{a} kelereng dimasukkan ke kantong, masing-masing berisi {b} kelereng. Setelah semua kantong penuh dibuat, berapa kelereng yang tersisa?',a%b,f'{a} = {b} × {a//b} + {a%b}; sisanya {a%b}, lebih kecil daripada {b}.',f'{a}%{b}',unit=' kelereng',offsets=(1,2,3))
  a=10000+j*1000
  m.number('mudah','urutan operasi',f'Hasil dari {fmt(a)} − 120 × 25 adalah ....',a-3000,'Kerjakan perkalian lebih dahulu: 120 × 25 = 3.000. Kurangkan hasil itu dari bilangan awal.',f'{a}-120*25',offsets=(120,-120,3000))
  digits=[2+j,0,5,8];v=max(int(''.join(map(str,p)))for p in permutations(digits)if p[0])
  m.number('mudah','menyusun bilangan',f'Kartu angka {", ".join(map(str,digits))} masing-masing dipakai sekali. Berapakah bilangan empat angka terbesar yang dapat disusun?',v,'Tempat bernilai terbesar diisi angka terbesar. Urutkan angka dari yang terbesar ke yang terkecil.',f"max(int(''.join(map(str,p)))for p in permutations({digits})if p[0])",offsets=(-90,-900,-9))
 for j in range(3):
  stock=17450+375*j;incoming=3250+125*j;out=8900+210*j;v=stock+incoming-out
  m.number('sedang','operasi berurutan',f'Perpustakaan memiliki {fmt(stock)} buku, menerima {fmt(incoming)} buku baru, lalu menyalurkan {fmt(out)} buku ke taman baca. Berapa buku yang masih ada?',v,f'Tambahkan buku masuk dahulu, lalu kurangi yang disalurkan: {fmt(stock)} + {fmt(incoming)} − {fmt(out)} = {fmt(v)}.',f'{stock}+{incoming}-{out}',unit=' buku',offsets=(incoming,-incoming,out))
  price=7500+500*j;n=7+j;paid=100000;v=paid-price*n
  m.number('sedang','uang',f'Raka membeli {n} buku tulis seharga Rp{fmt(price)} per buku. Ia membayar Rp{fmt(paid)}. Berapa kembaliannya?',v,f'Harga seluruh buku {n} × Rp{fmt(price)} = Rp{fmt(price*n)}. Kembalian Rp{fmt(paid)} − Rp{fmt(price*n)} = Rp{fmt(v)}.',f'{paid}-{price}*{n}',unit=' rupiah',offsets=(price,-price,1000))
  n=7+j;s=73+5*j;a=n*s
  m.number('sedang','mencari bilangan',f'Suatu bilangan dikalikan {n}, kemudian hasilnya dikurangi 125 sehingga menjadi {a-125}. Berapakah bilangan semula?',s,f'Balik urutan operasi: ({a-125} + 125) ÷ {n} = {s}.',f'({a-125}+125)//{n}',offsets=(n,-n,1))
  a=32+3*j;b=57+4*j;v=(a+b)*25
  m.number('sedang','distributif',f'Tanpa menghitung dua perkalian secara terpisah, tentukan {a} × 25 + {b} × 25.',v,f'Keluarkan faktor 25: ({a} + {b}) × 25 = {a+b} × 25 = {fmt(v)}.',f'({a}+{b})*25',offsets=(25,-25,250))
  low=4200+j*100;hi=low+29
  m.number('sedang','bilangan di antara',f'Berapa bilangan bulat yang lebih besar daripada {fmt(low)} dan lebih kecil daripada {fmt(hi)}?',hi-low-1,f'Bilangan pertama {low+1}, terakhir {hi-1}. Banyaknya {hi-1} − {low+1} + 1 = {hi-low-1}.',f'len(range({low+1},{hi}))',unit=' bilangan',offsets=(1,2,-1))
  n=56+j*7;v=3*n+3
  m.number('sedang','bilangan berurutan',f'Tiga bilangan bulat berurutan dimulai dari {n}. Berapakah jumlah ketiganya?',v,f'Ketiga bilangan adalah {n}, {n+1}, {n+2}. Jumlahnya {v}.',f'sum(range({n},{n+3}))',offsets=(3,-3,1))
  n=287+21*j;cap=24+j;v=(n+cap-1)//cap
  m.number('sedang','pembulatan sesuai konteks',f'{n} peserta akan menaiki kendaraan yang masing-masing memuat paling banyak {cap} orang. Berapa kendaraan paling sedikit yang harus disediakan?',v,f'{n//cap} kendaraan hanya memuat {(n//cap)*cap} orang. Masih ada peserta, jadi perlu {v} kendaraan.',f'min(k for k in range(100)if k*{cap}>={n})',unit=' kendaraan',offsets=(-1,1,2))
  q=148+j*17;d=15+j;r=d-2;a=q*d+r
  m.number('sedang','hasil bagi dan sisa',f'Suatu pembagian dengan pembagi {d} menghasilkan {q} dan sisa {r}. Berapakah bilangan yang dibagi?',a,f'Bilangan semula = pembagi × hasil bagi + sisa = {d} × {q} + {r} = {fmt(a)}.',f'{d}*{q}+{r}',offsets=(-r,r,d))
  a=43800+j*100;b=47200+j*100
  m.number('sedang','perkiraan jumlah',f'Bulatkan {fmt(a)} dan {fmt(b)} masing-masing ke ribuan terdekat, lalu jumlahkan hasil pembulatannya. Berapakah hasilnya?',91000,f'Bilangan pertama dibulatkan menjadi 44.000 dan yang kedua 47.000. Jumlah hasil pembulatannya 91.000.',f'sum(min(range(0,100001,1000),key=lambda x:abs(x-y))for y in [{a},{b}])',offsets=(1000,-1000,500))
  digits=[1+j,3+j,7,9];small=min(int(''.join(map(str,p)))for p in permutations(digits));large=max(int(''.join(map(str,p)))for p in permutations(digits))
  m.number('sedang','selisih susunan',f'Angka {", ".join(map(str,digits))} dipakai masing-masing sekali untuk membentuk bilangan empat angka. Berapa selisih bilangan terbesar dan terkecil?',large-small,f'Bilangan terbesar {large}, terkecil {small}; selisihnya {large-small}.',f"max(int(''.join(map(str,p)))for p in permutations({digits}))-min(int(''.join(map(str,p)))for p in permutations({digits}))",offsets=(9,-9,90))
 for j in range(4):
  digits=[0,1+j,5+j,9];values=[int(''.join(map(str,p)))for p in permutations(digits)if p[0]and p[-1]%2==0];v=len(values)
  m.number('sulit','pencacahan bilangan',f'Dari kartu {", ".join(map(str,digits))}, berapa bilangan genap empat angka yang dapat dibuat jika setiap kartu harus dipakai tepat sekali?',v,'Pisahkan pilihan angka satuan yang genap. Untuk tiap pilihan, susun tiga kartu lain dengan syarat angka pertama bukan nol; jumlahkan semua susunan yang sah.',f"len([p for p in permutations({digits})if p[0] and p[-1]%2==0])",unit=' bilangan',offsets=(2,-2,6))
  end=105+j*11;v=sum(str(k).count('1')for k in range(1,end+1))
  m.number('sulit','menghitung digit',f'Halaman sebuah buku diberi nomor 1 sampai {end}. Berapa kali angka 1 tercetak pada seluruh nomor halaman? Pada 11, angka 1 dihitung dua kali.',v,f'Hitung kemunculan angka 1 pada setiap tempat, termasuk nomor yang memuatnya lebih dari sekali. Untuk halaman 1–{end}, totalnya {v}.',f"sum(str(k).count('1')for k in range(1,{end+1}))",unit=' kali',offsets=(1,-1,10))
  n=14+j;v=min(3*a+7*b for a in range(30)for b in range(30)if a+b==n and 3*a+7*b>=60)
  m.number('sulit','optimasi bilangan',f'Ada tepat {n} kotak, setiap kotak berisi 3 atau 7 bola. Jika jumlah bola sedikitnya 60, berapa jumlah bola paling sedikit yang mungkin?',v,f'Bila semua kotak berisi 3, ada {3*n} bola. Mengganti satu kotak menjadi isi 7 menambah 4 bola. Pilih penambahan terkecil yang mencapai 60: {v}.',f'min(3*a+7*b for a in range(30)for b in range(30)if a+b=={n} and 3*a+7*b>=60)',unit=' bola',offsets=(-1,1,4))
  x=42+11*j;total=x+int(str(x)[::-1]);diff=x-int(str(x)[::-1])
  m.number('sulit','angka dibalik',f'Sebuah bilangan dua angka lebih besar {diff} daripada bilangan yang diperoleh dengan membalik kedua angkanya. Jumlah kedua bilangan itu {total}. Berapakah bilangan semula?',x,f'Dua kali bilangan semula = jumlah + selisih = {total} + {diff}. Jadi bilangannya {(total+diff)//2}; pembalikan angkanya memenuhi kedua syarat.',f"next(x for x in range(10,100)if x+int(str(x)[::-1])=={total} and x-int(str(x)[::-1])=={diff})",offsets=(9,-9,11))
  target=32+3*j;v=sum(1 for a in range(1,10)for b in range(10)for c in range(10)if a+b+c==target-20 and a<c)
  m.number('sulit','syarat digit gabungan',f'Berapa bilangan tiga angka yang jumlah angkanya {target-20} dan angka ratusannya lebih kecil daripada angka satuannya?',v,'Pilih angka ratusan 1–9, kemudian angka satuan yang lebih besar. Angka puluhan ditentukan oleh jumlah angka; hitung hanya jika nilainya 0–9.',f'sum(1 for a in range(1,10)for b in range(10)for c in range(10)if a+b+c=={target-20} and a<c)',unit=' bilangan',offsets=(1,-1,9))
  amount=43+j*6;coins=[1,5,12];v=min(a+b+c for a in range(amount+1)for b in range(amount//5+1)for c in range(amount//12+1)if a+5*b+12*c==amount)
  m.number('sulit','optimasi penjumlahan',f'Dalam permainan, keping bernilai 1, 5, dan 12 tersedia tanpa batas. Untuk membentuk nilai tepat {amount}, berapa keping paling sedikit yang diperlukan?',v,'Periksa banyak keping 12 yang mungkin, lalu bentuk sisanya dengan 5 dan 1. Cara yang memakai keping bernilai terbesar sebanyak mungkin belum tentu paling hemat. Minimum seluruh kemungkinan adalah '+str(v)+'.',f'min(a+b+c for a in range({amount+1})for b in range({amount//5+1})for c in range({amount//12+1})if a+5*b+12*c=={amount})',unit=' keping',offsets=(1,2,-1))
  a=5+j;target=a*17+6;v=len([n for n in range(1,100)if a*n+6<target and n%2==1])
  m.number('sulit','batas dan paritas',f'Sebuah mesin menambah 6 setelah mengalikan masukan dengan {a}. Masukan harus bilangan bulat positif ganjil, dan keluaran harus kurang dari {target}. Berapa masukan yang memenuhi?',v,f'Syaratnya {a} × masukan + 6 < {target}, sehingga masukan kurang dari 17. Ada delapan bilangan ganjil positif dari 1 sampai 15.',f'len([n for n in range(1,100)if {a}*n+6<{target} and n%2==1])',unit=' masukan',offsets=(1,2,-1))
  s=31+j*2;v=sum(a*b for a in range(1,s)for b in range(a+1,s)if a+b==s and b-a==7)
  m.number('sulit','jumlah dan selisih',f'Dua bilangan bulat positif berjumlah {s} dan berselisih 7. Berapakah hasil kalinya?',v,f'Bilangan kecil ({s} − 7) ÷ 2 = {(s-7)//2}, dan yang besar {(s+7)//2}. Hasil kali keduanya {v}.',f'sum(a*b for a in range(1,{s})for b in range(a+1,{s})if a+b=={s} and b-a==7)',offsets=(7,-7,14))
  n=25+j*3;v=sum(1 for k in range(1,n+1)if k%3!=0 and k%4!=0)
  m.number('sulit','menghitung tanpa ganda',f'Nomor 1 sampai {n} akan ditempel pada loker. Nomor yang habis dibagi 3 atau 4 tidak dipakai. Berapa nomor yang tetap digunakan?',v,'Hitung nomor yang tidak habis dibagi 3 maupun 4. Jika memakai cara pengurangan, nomor kelipatan 12 termasuk kedua kelompok sehingga tidak boleh dikurangkan dua kali.',f'sum(1 for k in range(1,{n+1})if k%3!=0 and k%4!=0)',unit=' nomor',offsets=(1,-1,2))
  n=21+j*2;v=sum(range(1,n+1))-sum(range(2,n+1,2))*2
  m.number('sulit','pola operasi',f'Tentukan nilai 1 − 2 + 3 − 4 + 5 − 6 + … + {n}. Tanda operasi terus bergantian.',v,f'Pasangkan (1 − 2), (3 − 4), dan seterusnya. Ada {(n-1)//2} pasangan bernilai −1 dan suku terakhir {n}; hasilnya {n} − {(n-1)//2} = {v}.',f'sum(k if k%2 else -k for k in range(1,{n+1}))',offsets=(1,-1,2))
 return m
if __name__=='__main__':build().save()
