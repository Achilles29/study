from common import *
F=Fraction
def build():
 m=Material('matematika',5)
 for j in range(5):
  a,b=F(125+j*15,100),F(35+j*5,100);v=a+b
  m.number('mudah','jumlah desimal',f'Tali pertama panjangnya {dec(a)} m, tali kedua {dec(b)} m. Berapa meter panjang kedua tali jika disambung?',v,f'Sejajarkan nilai tempat: {dec(a)} + {dec(b)} = {dec(v)} m.',f'F({a.numerator},{a.denominator})+F({b.numerator},{b.denominator})',unit=' m',offsets=(F(1,10),F(1,100),-F(1,10)),decimal=True)
  a,b=F(35+j*2,10),F(75+j*5,100);v=a-b
  m.number('mudah','selisih desimal',f'Dari {dec(a)} kg beras, digunakan {dec(b)} kg. Berapa kilogram beras yang tersisa?',v,f'Kurangkan menurut nilai tempat: {dec(a)} − {dec(b)} = {dec(v)} kg.',f'F({a.numerator},{a.denominator})-F({b.numerator},{b.denominator})',unit=' kg',offsets=(F(1,10),F(1,100),-F(1,10)),decimal=True)
  a=F(1+j,20)
  m.number('mudah','pecahan menjadi desimal',f'Bentuk desimal dari pecahan {fmt(a)} adalah ....',a,f'Ubah ke penyebut 100, kemudian baca sebagai perseratus. Hasilnya {dec(a)}.',f'F({a.numerator},{a.denominator})',offsets=(F(1,100),F(1,10),1),decimal=True)
  p=15+j*5
  m.number('mudah','persen menjadi pecahan',f'Sebanyak {p}% bagian sebuah petak diarsir. Pecahan paling sederhana yang menyatakan bagian itu adalah ....',F(p,100),f'Persen berarti per seratus: {p}% = {p}/100 = {fmt(F(p,100))}.',f'F({p},100)',offsets=(F(1,100),F(1,10),1))
  a=1+j;v=a*20
  m.number('mudah','pecahan menjadi persen',f'Berapakah {a}/5 jika dinyatakan dalam persen?',v,f'Kalikan pembilang dan penyebut dengan 20: {a}/5 = {a*20}/100 = {v}%.',f'F({a},5)*100',unit='%',offsets=(5,-5,10))
  total=80+j*20;p=25;v=total//4
  m.number('mudah','persen dari jumlah',f'Dari {total} bibit, 25% ditanam di halaman depan. Berapa bibit yang ditanam di sana?',v,f'25% = 1/4, sehingga jumlah bibit {total} ÷ 4 = {v}.',f'F(25,100)*{total}',unit=' bibit',offsets=(1,5,-1))
 for j in range(5):
  price=40000+j*10000;p=15+5*j;v=price*(100-p)//100
  m.number('sedang','diskon',f'Harga sebuah tas Rp{fmt(price)} mendapat diskon {p}%. Berapa harga yang dibayar?',v,f'Pembeli membayar {100-p}% harga awal: {100-p}/100 × {price} = Rp{fmt(v)}.',f'F({100-p},100)*{price}',unit=' rupiah',offsets=(1000,-1000,price*p//100))
  total=40+j*10;part=total//5*3
  m.number('sedang','persentase bagian',f'Dalam kegiatan membaca, {part} dari {total} peserta memilih cerita petualangan. Berapa persentase peserta yang memilihnya?',60,f'Bagian itu {part}/{total} = 3/5. Dalam persen, 3/5 × 100% = 60%.',f'F({part},{total})*100',unit='%',offsets=(10,-10,20))
  a=F(12+j,10);n=4+j;v=a*n
  m.number('sedang','kelipatan desimal',f'Satu gulung pita panjangnya {dec(a)} m. Berapa meter pita dalam {n} gulung yang sama?',v,f'Kalikan panjang tiap gulung dengan jumlahnya: {dec(a)} × {n} = {dec(v)} m.',f'F({a.numerator},{a.denominator})*{n}',unit=' m',offsets=(F(1,10),F(1,100),1),decimal=True)
  a=F(24+j*4,10);n=4;v=a/n
  m.number('sedang','membagi desimal',f'{dec(a)} liter jus dibagi rata ke empat botol. Berapa liter isi tiap botol?',v,f'Isi per botol {dec(a)} ÷ 4 = {dec(v)} liter.',f'F({a.numerator},{a.denominator})/4',unit=' liter',offsets=(F(1,10),F(1,100),1),decimal=True)
  price=20000+j*4000;v=F(price,4)
  m.number('sedang','besar potongan harga',f'Sebuah barang dijual Rp{fmt(price)}. Toko memberi potongan 25% dari harga tersebut. Berapa rupiah besar potongannya?',v,f'Potongan 25% sama dengan seperempat harga: {price} ÷ 4 = {fmt(v)} rupiah. Yang ditanya potongan, bukan harga akhir.',f'F({price},4)',unit=' rupiah',offsets=(1000,-1000,price//2))
  p=20+j*5;total=200;v=total*(100-p)//100
  m.number('sedang','sisa persen',f'Sebanyak {p}% dari 200 tiket telah terjual. Berapa tiket yang belum terjual?',v,f'Bagian belum terjual {100-p}%. Jadi {100-p}/100 × 200 = {v} tiket.',f'F({100-p},100)*200',unit=' tiket',offsets=(10,-10,20))
 for j in range(5):
  initial=20000+j*5000;v=initial*F(80,100)*F(75,100)
  m.number('sulit','dua diskon berurutan',f'Harga Rp{fmt(initial)} dipotong 20%, lalu diberi potongan lagi 25% dari harga setelah potongan pertama. Berapa harga akhirnya?',v,f'Harga tersisa 80% × 75% = 60% dari awal, bukan 55%. Jadi harga akhir Rp{fmt(v)}.',f'{initial}*F(80,100)*F(75,100)',unit=' rupiah',offsets=(initial//20,-initial//20,initial//10))
  initial=50000+j*10000;v=initial*F(120,100)*F(80,100)
  m.number('sulit','persen dengan acuan berubah',f'Harga Rp{fmt(initial)} naik 20%, lalu harga baru turun 20%. Berapa selisih harga akhir terhadap harga semula? Pilih besar penurunannya.',initial-v,f'Harga akhir 120% × 80% = 96% harga awal. Artinya turun 4% × Rp{fmt(initial)} = Rp{fmt(initial-v)}.',f'{initial}-{initial}*F(120,100)*F(80,100)',unit=' rupiah',offsets=(initial//100,-initial//100,initial//25))
  rest=45+j*15;v=rest*F(5,3)
  m.number('sulit','menentukan total dari persen sisa',f'Setelah 40% tiket terjual, masih tersisa {rest} tiket. Berapa jumlah tiket sebelum penjualan?',v,f'Sisa adalah 60% = 3/5 dari awal. Jumlah semula {rest} ÷ 3 × 5 = {fmt(v)}.',f'F({rest},1)/F(60,100)',unit=' tiket',offsets=(5,-5,10))
  initial=40+j*10;add=initial//2;v=F(initial,2)/(initial+add)*100
  m.number('sulit','persentase setelah penambahan',f'Setengah dari {initial} buku di rak adalah buku cerita. Kemudian ditambahkan {add} buku pengetahuan tanpa menambah buku cerita. Berapa persen buku di rak yang kini merupakan buku cerita?',v,f'Buku cerita tetap {initial//2}, total baru {initial+add}. Persentasenya {initial//2}/{initial+add} × 100% = {mixed(v)}%.',f'F({initial//2},{initial+add})*100',unit='%',offsets=(F(10,3),-F(10,3),10))
  total=50+j*10;p=40;after=total+total//5;v=F(total*p//100,after)*100
  m.number('sulit','bagian tetap dan total berubah',f'Dalam kotak ada {total} bola; 40% berwarna biru. Sebanyak {total//5} bola merah ditambahkan. Berapa persen bola biru setelah penambahan?',v,f'Bola biru tetap {total*p//100}; total bertambah menjadi {after}. Bagian baru {total*p//100}/{after} × 100% = {mixed(v)}%.',f'F({total*p//100},{after})*100',unit='%',offsets=(F(5,3),-F(5,3),10))
  a,b=F(125+j*25,100),F(15+j*2,10);target=F(12+j*2,1);v=target/(a+b)
  # Fix an integer bundle count so every item has a concrete exact solution.
  n=4+j;target=(a+b)*n
  m.number('sulit','paket dua ukuran',f'Satu paket pita berisi satu potong {dec(a)} m dan satu potong {dec(b)} m. Dari pita sepanjang {dec(target)} m dibuat paket-paket tersebut tanpa sisa. Ada berapa paket?',n,f'Panjang per paket {dec(a)} + {dec(b)} = {dec(a+b)} m. Maka {dec(target)} ÷ {dec(a+b)} = {n} paket.',f'F({target.numerator},{target.denominator})/(F({a.numerator},{a.denominator})+F({b.numerator},{b.denominator}))',unit=' paket',offsets=(1,2,-1))
  total=80+j*40;a=total*F(3,8);b=total*F(35,100);v=a-b
  m.number('sulit','membandingkan bentuk berbeda',f'Dua regu mengerjakan tugas yang sama, masing-masing {total} butir. Regu A selesai 3/8 bagiannya, regu B selesai 35%. Berapa butir lebih banyak yang diselesaikan A?',v,f'3/8 = 37,5%, selisih dari 35% adalah 2,5% = 1/40. Jadi selisihnya {total} ÷ 40 = {fmt(v)} butir.',f'{total}*(F(3,8)-F(35,100))',unit=' butir',offsets=(1,2,-1))
  total=100+j*20;v=F(total,5)
  m.number('sulit','bagian berurutan',f'Sebanyak 25% dari {total} kartu disisihkan. Dari kartu yang tersisa, 20% diberikan kepada regu A. Berapa kartu yang diterima regu A?',total*F(3,20),f'Sisa setelah penyisihan 75% dari awal. Regu A menerima 20% × 75% = 15% dari {total}, yaitu {fmt(total*F(3,20))} kartu.',f'{total}*(1-F(25,100))*F(20,100)',unit=' kartu',offsets=(5,-5,10))
 return m
if __name__=='__main__':build().save()
