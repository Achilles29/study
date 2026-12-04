from common import *
F=Fraction
def build():
 m=Material('matematika',8)
 for j in range(5):
  data=[8+j,12+j,9+j,15+j,6+j];v=sum(data)
  m.number('mudah','jumlah data',f'Peminjaman buku selama lima hari berturut-turut: {", ".join(map(str,data))} buku. Berapa buku dipinjam selama lima hari itu?',v,'Jumlahkan seluruh catatan harian: '+ ' + '.join(map(str,data))+f' = {v}.',f'sum({data})',unit=' buku',offsets=(1,5,-1))
  data=[15+j,21+j,18+j,26+j,12+j];v=max(data)-min(data)
  m.number('mudah','jangkauan',f'Hasil pengukuran tinggi lima tanaman ialah {", ".join(map(str,data))} cm. Berapa selisih tinggi terbesar dan terkecil?',v,f'Tertinggi {max(data)} cm, terendah {min(data)} cm. Selisihnya {v} cm.',f'max({data})-min({data})',unit=' cm',offsets=(1,2,-1))
  data=[2+j,3+j,2+j,4+j,2+j,3+j];v=2+j
  m.number('mudah','modus',f'Data jumlah saudara enam peserta: {", ".join(map(str,data))}. Angka mana yang paling sering muncul?',v,f'Angka {v} muncul tiga kali; angka lain muncul lebih sedikit. Jadi modusnya {v}.',f'max(set({data}),key=lambda n:{data}.count(n))',offsets=(1,2,3))
  total=28+j*4;known=17+j*3;v=total-known
  m.number('mudah','bagian tabel',f'Suatu kelas berisi {total} murid. Sebanyak {known} memilih membaca di ruang dalam dan sisanya di teras. Setiap murid memilih tepat satu tempat. Berapa memilih teras?',v,f'Dua kelompok tidak bertumpang tindih dan mencakup seluruh kelas. Banyak yang memilih teras {total} − {known} = {v}.',f'{total}-{known}',unit=' murid',offsets=(1,2,-1))
  scale=2+j;icons=5+j;v=scale*icons
  m.number('mudah','piktogram',f'Pada diagram gambar, satu lambang buku mewakili {scale} buku. Hari Rabu ditunjukkan oleh {icons} lambang penuh. Berapa buku dipinjam pada Rabu?',v,f'Kalikan banyak lambang dengan nilai tiap lambang: {icons} × {scale} = {v}.',f'{icons}*{scale}',unit=' buku',offsets=(scale,-scale,1))
  red,blue=4+j,7+j;v=red+blue
  m.number('mudah','ruang kemungkinan',f'Kantong berisi {red} bola merah dan {blue} bola biru. Semua bola berukuran sama. Ada berapa bola yang mungkin terambil pada satu pengambilan?',v,f'Setiap bola di dalam kantong mungkin terambil, sehingga jumlahnya {red} + {blue} = {v}.',f'{red}+{blue}',unit=' bola',offsets=(1,2,-1))
 for j in range(5):
  data=[6+j,8+j,9+j,12+j,15+j];v=F(sum(data),5)
  m.number('sedang','rata-rata',f'Jumlah halaman yang dibaca lima anak adalah {", ".join(map(str,data))}. Berapa rata-ratanya?',v,f'Jumlah seluruh halaman {sum(data)}. Bagi lima pembaca: {sum(data)} ÷ 5 = {fmt(v)} halaman.',f'F(sum({data}),5)',unit=' halaman',offsets=(1,2,-1))
  data=[13+j,7+j,16+j,11+j,9+j];v=sorted(data)[2]
  m.number('sedang','median',f'Lima hasil pengukuran adalah {", ".join(map(str,data))} cm. Berapa nilai tengah setelah data diurutkan?',v,'Urutan data '+', '.join(map(str,sorted(data)))+f'. Posisi ketiga adalah {v}.',f'sorted({data})[2]',unit=' cm',offsets=(1,2,-1))
  avg=12+j;known=[8+j,11+j,13+j,15+j];v=avg*5-sum(known)
  m.number('sedang','data yang hilang',f'Rata-rata lima catatan ialah {avg}. Empat catatan yang diketahui adalah {", ".join(map(str,known))}. Berapa catatan kelima?',v,f'Total harus 5 × {avg} = {avg*5}. Empat data berjumlah {sum(known)}, sehingga data kelima {v}.',f'5*{avg}-sum({known})',offsets=(1,2,-1))
  score=6+j;v=F(2*score+3*(score+2),5)
  m.number('sedang','tabel frekuensi',f'Dalam tabel, nilai {score} diperoleh 2 anak dan nilai {score+2} diperoleh 3 anak. Berapa rata-rata nilai kelima anak?',v,f'Jumlah nilai 2 × {score} + 3 × {score+2} = {5*score+6}. Bagi jumlah anak 5, hasilnya {fmt(v)}.',f'F(2*{score}+3*({score}+2),5)',offsets=(1,2,-1))
  a,b=3+j,5+j;v=F(a,a+b)
  m.number('sedang','bagian kejadian acak',f'Dalam kantong ada {a} kartu merah dan {b} kartu biru dengan bentuk sama. Semua kartu sama mungkin terambil. Bagian seluruh kemungkinan yang menghasilkan merah adalah ....',v,f'Ada {a} hasil merah dari {a+b} kartu yang sama mungkin. Bagiannya {a}/{a+b} = {fmt(v)}.',f'F({a},{a+b})',offsets=(F(1,a+b),F(2,a+b),1))
  a,b=8+j*2,12+j*3;target=7+j;v=target*(a+b)-a*5
  m.number('sedang','gabungan kelompok',f'Ada {a} anak membaca masing-masing 5 halaman. Ada pula {b} anak lain. Jika rata-rata seluruh {a+b} anak adalah {target} halaman, berapa jumlah halaman yang dibaca kelompok kedua?',v,f'Total seluruh halaman {target} × {a+b}. Kurangi {a} × 5 halaman kelompok pertama. Sisa {v} halaman milik kelompok kedua.',f'{target}*({a}+{b})-{a}*5',unit=' halaman',offsets=(5,-5,a))
 for j in range(5):
  a,b,c=4+j,6+j,8+j;v=max(a+b,a+c,b+c)+1
  m.number('sulit','kepastian pengambilan',f'Kotak berisi {a} bola merah, {b} biru, dan {c} hijau. Bola diambil tanpa melihat dan tidak dikembalikan. Berapa bola paling sedikit harus diambil agar pasti memperoleh ketiga warna?',v,f'Dalam keadaan terburuk, dua warna dengan jumlah terbanyak terambil seluruhnya, yaitu {b+c} bola, tanpa mendapat merah. Satu pengambilan berikutnya memastikan warna ketiga, jadi {v}.',f'max({a}+{b},{a}+{c},{b}+{c})+1',unit=' bola',offsets=(1,-1,2))
  total=18+j*2;a=11+j;b=13+j;v=a+b-total
  m.number('sulit','data beririsan',f'Dari {total} anak, {a} menyukai komik dan {b} menyukai cerpen. Setiap anak menyukai sedikitnya salah satu. Berapa anak menyukai keduanya?',v,f'Jumlah dua kelompok {a+b} menghitung pembaca keduanya dua kali. Kurangi seluruh anak {total}, sehingga irisan {v}.',f'{a}+{b}-{total}',unit=' anak',offsets=(1,2,-1))
  n=5+j;total=8*n-2;v=(total-6*n+3)//4
  m.number('sulit','batas banyak data',f'{n} bilangan bulat antara 0 dan 10 berjumlah {total}. Paling sedikit berapa bilangan harus bernilai sedikitnya 7?',v,f'Bilangan yang kurang dari 7 paling besar 6. Jika k bilangan mencapai 7, jumlah paling besar 10k + 6 × ({n} − k). Agar mencapai {total}, sedikitnya diperlukan {v} bilangan; batas itu dapat dicapai.',f'min(k for k in range({n+1})if 7*k<={total}<=10*k+6*({n}-k))',unit=' bilangan',offsets=(1,2,-1))
  red,blue=4+j,5+j;v=red*blue
  m.number('sulit','pasangan berbeda warna',f'Ada {red} kartu merah dan {blue} kartu biru; setiap kartu mempunyai nomor berbeda. Dipilih dua kartu sekaligus. Ada berapa pasangan yang terdiri atas satu merah dan satu biru?',v,f'Pilih satu dari {red} kartu merah dan satu dari {blue} kartu biru. Hasilnya {red} × {blue} = {v}; urutan pengambilan tidak membuat pasangan baru.',f'len([(a,b)for a in range({red})for b in range({blue})])',unit=' pasangan',offsets=(1,-1,red))
  a,b=12+j,8+j;v=(a-b)//2+1
  m.number('sulit','mengubah modus',f'Dalam tabel pilihan, A dipilih {a} anak dan B dipilih {b} anak. Beberapa anak boleh memindahkan pilihan dari A ke B. Berapa anak paling sedikit harus berpindah agar B dipilih lebih banyak daripada A?',v,f'Setiap perpindahan mengurangi A satu dan menambah B satu, jadi selisih berubah dua. Perlu {v} perpindahan agar B melampaui A; dua perpindahan baru membuat seri.',f'next(x for x in range({a+1})if {b}+x>{a}-x)',unit=' anak',offsets=(1,-1,2))
  avg=6+j;v=5*avg-2*(avg-1)-2*(avg+1)
  m.number('sulit','median dan rata-rata',f'Lima bilangan terurut memiliki dua bilangan pertama sama dengan {avg-1} dan dua bilangan terakhir sama dengan {avg+1}. Jika rata-ratanya {avg}, berapa mediannya?',v,f'Median adalah bilangan ketiga. Jumlah semua 5 × {avg}; empat bilangan yang diketahui berjumlah {2*(avg-1)+2*(avg+1)}. Jadi median {v}.',f'5*{avg}-2*({avg}-1)-2*({avg}+1)',offsets=(1,2,-1))
  n=6+j;total=4*n+1;v=total//7
  m.number('sulit','jumlah di atas ambang',f'Ada {n} bilangan bulat antara 0 dan 10 dengan jumlah {total}. Paling banyak berapa bilangan di antaranya dapat bernilai sedikitnya 7?',v,f'Jika ada k bilangan sedikitnya 7, jumlahnya sedikitnya 7k. Maka k paling banyak {total}//7 = {v}. Batas ini dapat dicapai dengan memberi nilai 7 pada {v} bilangan dan membagi sisa pada yang lain.',f'max(k for k in range({n+1})if 7*k<={total} and {total}<=10*k+6*({n}-k))',unit=' bilangan',offsets=(1,-1,2))
  a,b=6+2*j,10+2*j;v=3*b//2-a
  m.number('sulit','menyamakan peluang dua kantong',f'Kantong A berisi {a} bola merah dan {b} biru. Kantong B berisi 3 merah dan 2 biru. Semua bola sama mungkin terambil. Berapa bola merah harus ditambahkan ke A agar peluang memperoleh merah sama pada kedua kantong?',v,f'Kantong B mempunyai perbandingan merah:biru = 3:2. Biru di A tetap {b}, sehingga merah harus {b} × 3 ÷ 2 = {3*b//2}. Tambahan merah {3*b//2} − {a} = {v}.',f'next(x for x in range(100)if F({a}+x,{a}+{b}+x)==F(3,5))',unit=' bola',offsets=(1,2,-1))

 return m
if __name__=='__main__':build().save()
