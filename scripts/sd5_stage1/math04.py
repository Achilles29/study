from common import *
F=Fraction
def build():
 m=Material('matematika',4)
 for j in range(5):
  a,b,c=1+j,8+j,2+j;v=F(a+c,b)
  m.number('mudah','penjumlahan sepenyebut',f'Dua potong pita panjangnya {a}/{b} m dan {c}/{b} m. Jika disambung tanpa tumpang tindih, berapa panjang seluruhnya?',v,f'Penyebut sama, jadi jumlahkan pembilang: ({a} + {c})/{b} = {fmt(v)} m.',f'F({a},{b})+F({c},{b})',unit=' m',offsets=(F(1,b),-F(1,b),1))
  a,b,c=5+j,12+j,2+j;v=F(a-c,b)
  m.number('mudah','pengurangan sepenyebut',f'Dari {a}/{b} liter cat, dipakai {c}/{b} liter. Berapa cat yang tersisa?',v,f'Kurangkan pembilang karena satuannya sepenyebut: ({a} − {c})/{b} = {fmt(v)} liter.',f'F({a},{b})-F({c},{b})',unit=' liter',offsets=(F(1,b),-F(1,b),1))
  a,b=1+j,6+j;v=F(a,b)+F(1,2)
  m.number('mudah','menyamakan penyebut',f'Hasil {a}/{b} + 1/2 adalah ....',v,'Samakan penyebut kedua pecahan, jumlahkan pembilangnya, lalu sederhanakan. Hasilnya '+fmt(v)+'.',f'F({a},{b})+F(1,2)',offsets=(F(1,2),-F(1,2),1))
  b=6+j;v=F(3,2)-F(1,b)
  m.number('mudah','pengurangan beda penyebut',f'Seutas tali panjangnya 1 1/2 m. Ujungnya dipotong sepanjang 1/{b} m. Berapa panjang tali yang masih ada?',v,f'Ubah 1 1/2 menjadi 3/2, kemudian samakan penyebut dengan 1/{b}. Selisihnya {fmt(v)} m.',f'F(3,2)-F(1,{b})',unit=' m',offsets=(F(1,b),-F(1,b),1))
  a=2+j;v=F(a,1)+F(3,4)+F(1,2)
  m.number('mudah','pecahan campuran',f'Berapa hasil {a} 3/4 + 1/2?',v,f'3/4 + 1/2 = 5/4 = 1 1/4. Tambahkan bagian bulat {a}, sehingga hasilnya {a+1} 1/4 atau {fmt(v)}.',f'{a}+F(3,4)+F(1,2)',offsets=(F(1,4),-F(1,4),1))
  total=24+j*12;v=F(total*2,3)
  m.number('mudah','bagian dari keseluruhan',f'Dua pertiga dari {total} kartu bergambar hewan. Berapa kartu bergambar hewan?',v,f'Satu pertiga berisi {total//3} kartu, sehingga dua pertiga berisi {total//3*2} kartu.',f'F({total},3)*2',unit=' kartu',offsets=(1,2,-1))
 for j in range(5):
  total=48+j*12;part=F(1,3)+F(1,4);v=total*(1-part)
  m.number('sedang','bagian tersisa',f'Dari {total} kelereng, 1/3 berwarna merah dan 1/4 berwarna biru. Sisanya hijau. Berapa kelereng hijau?',v,f'Bagian merah dan biru 1/3 + 1/4 = 7/12. Sisanya 5/12 × {total} = {fmt(v)} kelereng.',f'{total}*(1-F(1,3)-F(1,4))',unit=' kelereng',offsets=(1,2,-1))
  b=6+j;v=2+F(1,3)-F(1,b)-F(1,4)
  m.number('sedang','dua pengurangan',f'Ibu menyiapkan 2 1/3 liter kuah. Sebanyak 1/{b} liter dituang ke mangkuk pertama dan 1/4 liter ke mangkuk kedua. Berapa kuah yang belum dituang?',v,'Kurangkan kedua bagian yang diambil dari persediaan awal. Samakan penyebut 3, '+str(b)+', dan 4; hasilnya '+fmt(v)+' liter.',f'2+F(1,3)-F(1,{b})-F(1,4)',unit=' liter',offsets=(F(1,12),-F(1,12),1))
  a=3+j;v=F(a,4)+F(5,6)-F(1,3)
  m.number('sedang','operasi gabungan',f'Tentukan {a}/4 + 5/6 − 1/3 dalam bentuk paling sederhana.',v,f'Lebih dahulu 5/6 − 1/3 = 1/2, kemudian tambahkan {a}/4. Hasil akhirnya {fmt(v)}.',f'F({a},4)+F(5,6)-F(1,3)',offsets=(F(1,4),F(1,6),-F(1,4)))
  p=F(2,3)+F(j,12);q=F(3,4)+F(j,12);v=q-p
  m.number('sedang','membandingkan ukuran',f'Panjang pita Nisa {fmt(p)} m dan pita Bima {fmt(q)} m. Berapa meter pita Bima lebih panjang?',v,f'Kurangkan {fmt(q)} dengan {fmt(p)}. Bagian tambahan yang sama saling menghapus, sehingga selisihnya 3/4 − 2/3 = 1/12 m.',f'F({q.numerator},{q.denominator})-F({p.numerator},{p.denominator})',unit=' m',offsets=(F(1,12),F(1,6),F(1,4)))
  rest=25+j*5;v=F(rest*3,1)
  m.number('sedang','menentukan keseluruhan',f'Setelah 2/3 persediaan benang dipakai, masih ada {rest} m. Berapa meter persediaan semula?',v,f'Sisa {rest} m adalah 1/3 keseluruhan. Maka persediaan awal 3 × {rest} = {fmt(v)} m.',f'{rest}*3',unit=' m',offsets=(rest,-rest,1))
  n=2+j;v=F(n,1)+F(5,8)-F(3,4)
  m.number('sedang','pengelompokan ulang',f'Lengkapi: kotak kosong + 3/4 = {n} 5/8. Berapa nilai kotak kosong?',v,f'Nilai yang hilang adalah {n} 5/8 − 3/4. Ubah 3/4 menjadi 6/8, lalu lakukan pengelompokan ulang; hasilnya {fmt(v)}.',f'{n}+F(5,8)-F(3,4)',offsets=(F(1,8),-F(1,8),1))
 for j in range(5):
  rest=20+j*4;v=rest*3
  m.number('sulit','pecahan dari sisa',f'Panitia membagikan 1/3 dari seluruh persediaan stiker kepada kelompok pagi. Dari stiker yang masih ada, separuh dibagikan kepada kelompok siang. Akhirnya tersisa {rest} stiker. Berapa stiker mula-mula?',v,f'Setelah pembagian pertama tersisa 2/3. Separuh sisa itu adalah 1/3 persediaan awal. Jadi {rest} × 3 = {v}. Jangan menjumlahkan 1/3 dan 1/2 karena acuannya berbeda.',f'next(n for n in range(1,1000)if F(n,1)*(1-F(1,3))*(1-F(1,2))=={rest})',unit=' stiker',offsets=(rest,-rest,1))
  gap=8+j*4;v=gap*6
  m.number('sulit','dua bagian berbeda',f'Jumlah bola merah 1/2 dari seluruh bola, sedangkan bola biru 1/3 dari seluruh bola. Bola lainnya kuning. Jika bola merah lebih banyak {gap} daripada bola biru, berapa jumlah seluruh bola?',v,f'Selisih bagian merah dan biru 1/2 − 1/3 = 1/6. Satu per enam bernilai {gap}, sehingga keseluruhan {gap} × 6 = {v}.',f'next(n for n in range(1,2000)if F(n,2)-F(n,3)=={gap})',unit=' bola',offsets=(gap,-gap,2*gap))
  rest=15+j*5;v=rest*4
  m.number('sulit','pecahan setelah tambahan',f'Wadah semula berisi sejumlah kancing. Sebanyak 1/2 diambil, lalu 1/2 dari sisa diambil lagi. Setelah ditambah 10 kancing, isinya {rest+10}. Berapa kancing semula?',v,f'Kurangi tambahan 10, sehingga sisa sebenarnya {rest}. Dua pengambilan menyisakan 1/2 × 1/2 = 1/4 bagian. Isi mula-mula {rest} × 4 = {v}.',f'next(n for n in range(1,2000)if F(n,4)+10=={rest+10})',unit=' kancing',offsets=(rest,-rest,10))
  n=3+j;v=sum(F(1,a)+F(1,b)==F(1,n)for a in range(n+1,2*n+1)for b in range(a,n*(n+1)+1))
  m.number('sulit','pecahan satuan',f'Pecahan 1/{n} ditulis sebagai 1/a + 1/b. Bilangan a dan b bulat positif dengan a ≤ b. Ada berapa pasangan (a, b) yang mungkin?',v,f'Dari 1/a + 1/b = 1/{n} diperoleh (a − {n})(b − {n}) = {n*n}. Pasangkan faktor {n*n} tanpa membedakan urutan; ada {v} pasangan.',f'sum(F(1,a)+F(1,b)==F(1,{n})for a in range({n+1},{2*n+1})for b in range(a,{n*(n+1)+1}))',unit=' pasangan',offsets=(1,2,-1))
  d=12+j*6;v=sum(F(1,3)<F(k,d)<F(2,3)for k in range(1,d))
  m.number('sulit','pecahan di antara',f'Berapa nilai k bulat positif yang membuat pecahan k/{d} lebih besar daripada 1/3 tetapi lebih kecil daripada 2/3?',v,f'Kalikan ketiga bagian pertidaksamaan dengan {d}. Nilai k harus lebih besar dari {d//3} dan lebih kecil dari {2*d//3}; kedua ujung tidak dihitung.',f'sum(F(1,3)<F(k,{d})<F(2,3)for k in range(1,{d}))',unit=' nilai',offsets=(1,2,-1))
  total=60+j*12;v=F(total,2)+F(total,3)
  m.number('sulit','mengubah acuan bagian',f'Dua kelompok membagi {total} kartu. Kelompok A menerima 1/2 seluruh kartu, lalu menerima lagi 2/3 dari kartu yang belum terbagi. Berapa kartu yang akhirnya diterima A?',v,f'Pemberian kedua 2/3 × 1/2 = 1/3 dari seluruh kartu. Bagian akhir A 1/2 + 1/3 = 5/6, sehingga A menerima {fmt(v)} kartu.',f'F({total},2)+F(2,3)*F({total},2)',unit=' kartu',offsets=(1,-1,total//6))
  a=1+j;v=F(a,1)+F(1,2)+F(1,3)+F(1,6)
  m.number('sulit','pecahan saling melengkapi',f'Sebuah pita dipotong menjadi tiga bagian: {a} 1/2 m, 1/3 m, dan 1/6 m. Dari pita semula tidak ada yang tersisa. Seperempat panjang pita semula dipakai untuk satu hiasan. Berapa panjang satu hiasan itu?',v/4,f'1/2 + 1/3 + 1/6 = 1, jadi panjang seluruh pita {a+1} m. Seperempatnya {fmt(v/4)} m.',f'({a}+F(1,2)+F(1,3)+F(1,6))/4',unit=' m',offsets=(F(1,4),F(1,8),1))
  n=18+j*6;v=n*3
  m.number('sulit','perpindahan bagian',f'Dua kotak mula-mula berisi sama banyak pensil. Sebanyak 1/3 isi kotak A dipindahkan ke B. Setelah itu, B berisi {n} pensil lebih banyak daripada A. Berapa jumlah pensil dalam kedua kotak?',v,f'Jika tiap kotak semula x, selisih sesudah perpindahan adalah 2x/3 = {n}. Jadi x = {n*3//2}, dan jumlah dua kotak {n*3}.',f'next(2*x for x in range(1,1000)if F(4*x,3)-F(2*x,3)=={n})',unit=' pensil',offsets=(n,-n,1))
 return m
if __name__=='__main__':build().save()
