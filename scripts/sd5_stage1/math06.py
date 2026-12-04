from common import *
F=Fraction
def build():
 m=Material('matematika',6)
 for j in range(5):
  p,l=12+2*j,7+j
  m.number('mudah','luas persegi panjang',f'Kebun berbentuk persegi panjang berukuran {p} m × {l} m. Berapa luas kebun itu?',p*l,f'Luas = panjang × lebar = {p} × {l} = {p*l} m².',f'{p}*{l}',unit=' m²',offsets=(p,-p,l))
  s=9+2*j
  m.number('mudah','keliling persegi',f'Sebuah bingkai persegi memiliki sisi {s} cm. Berapa panjang seluruh tepinya?',4*s,f'Persegi memiliki empat sisi sama panjang, jadi kelilingnya 4 × {s} = {4*s} cm.',f'4*{s}',unit=' cm',offsets=(s,-s,2*s))
  a,t=14+2*j,8+j
  m.number('mudah','luas segitiga',f'Segitiga memiliki alas {a} cm dan tinggi tegak lurus alas {t} cm. Berapa luasnya?',a*t//2,f'Luas segitiga setengah hasil kali alas dan tinggi: 1/2 × {a} × {t} = {a*t//2} cm².',f'F({a}*{t},2)',unit=' cm²',offsets=(a,-a,t))
  a,b=35+j*5,65+j*3;v=180-a-b
  m.number('mudah','jumlah sudut segitiga',f'Dua sudut sebuah segitiga besarnya {a}° dan {b}°. Berapa besar sudut ketiganya?',v,f'Jumlah sudut segitiga 180°. Sudut yang belum diketahui 180° − {a}° − {b}° = {v}°.',f'180-{a}-{b}',unit='°',offsets=(10,-10,5))
  l,p=6+j,15+j*2;area=l*p
  m.number('mudah','sisi dari luas',f'Kertas persegi panjang luasnya {area} cm² dan lebarnya {l} cm. Berapa panjangnya?',p,f'Panjang = luas ÷ lebar = {area} ÷ {l} = {p} cm.',f'{area}//{l}',unit=' cm',offsets=(1,2,-1))
  a=25+j*7;v=90-a
  m.number('mudah','sudut siku-siku',f'Satu sudut siku-siku dibagi menjadi dua sudut. Sudut pertama {a}°. Berapa besar sudut lainnya?',v,f'Sudut siku-siku besarnya 90°. Sisanya 90° − {a}° = {v}°.',f'90-{a}',unit='°',offsets=(10,-10,5))
 for j in range(5):
  p,l,w=18+2*j,12+j,2;v=p*l-(p-2*w)*(l-2*w)
  m.number('sedang','bingkai di dalam',f'Sebuah halaman berukuran {p} m × {l} m memiliki jalur selebar 2 m di sepanjang tepi bagian dalam. Bagian tengah ditanami rumput. Berapa luas jalurnya?',v,f'Luas seluruh halaman {p*l} m². Ukuran bagian tengah {p-4} m × {l-4} m, luas {(p-4)*(l-4)} m². Selisihnya {v} m².',f'{p}*{l}-({p}-4)*({l}-4)',unit=' m²',offsets=(4,-4,8))
  p,l,a,b=14+j*2,10+j,4+j,3;v=p*l-a*b
  m.number('sedang','bangun berbentuk L',f'Sudut kertas persegi panjang {p} cm × {l} cm dipotong berbentuk persegi panjang {a} cm × {b} cm. Berapa luas kertas yang tersisa?',v,f'Kurangkan luas potongan dari luas awal: {p} × {l} − {a} × {b} = {v} cm².',f'{p}*{l}-{a}*{b}',unit=' cm²',offsets=(a*b,-a*b,1))
  p,l=16+2*j,10+j;v=2*(p+l)-3
  m.number('sedang','keliling dengan celah',f'Taman berukuran {p} m × {l} m akan dipagari, kecuali pintu masuk sepanjang 3 m. Berapa meter pagar yang dibutuhkan?',v,f'Keliling taman 2 × ({p} + {l}) = {2*(p+l)} m. Kurangi lebar pintu 3 m, sehingga diperlukan {v} m.',f'2*({p}+{l})-3',unit=' m',offsets=(3,-3,6))
  a=42+j*6;v=(180-a)//2
  m.number('sedang','segitiga sama kaki',f'Sudut puncak segitiga sama kaki {a}°. Berapa besar setiap sudut alasnya?',v,f'Dua sudut alas sama besar. Jumlahnya 180° − {a}° = {180-a}°, jadi masing-masing {v}°.',f'F(180-{a},2)',unit='°',offsets=(5,-5,10))
  n=6+j;s=4;v=n*n
  m.number('sedang','ubin',f'Papan persegi dengan sisi {n*s} cm ditutup ubin persegi bersisi {s} cm tanpa celah atau potongan. Berapa ubin diperlukan?',v,f'Sepanjang satu sisi muat {n*s} ÷ {s} = {n} ubin. Ada {n} baris dan {n} kolom, sehingga total {v}.',f'({n*s}//{s})**2',unit=' ubin',offsets=(n,-n,1))
  area=12+j*3;v=area*10000
  m.number('sedang','konversi luas',f'Luas papan {area} m². Berapa luas itu dalam sentimeter persegi?',v,f'1 m² = 100 cm × 100 cm = 10.000 cm². Jadi {area} × 10.000 = {fmt(v)} cm².',f'{area}*10000',unit=' cm²',offsets=(-area*9900,10000,-10000))
 for j in range(5):
  half=20+2*j;bound=60+15*j;v=sum(a*(half-a)>bound for a in range(1,half//2+1))
  m.number('sulit','luas dengan keliling tetap',f'Persegi panjang mempunyai keliling {half*2} cm dan sisi-sisi berupa bilangan bulat sentimeter. Berapa pasangan ukuran berbeda yang membuat luasnya lebih dari {bound} cm²? Ukuran yang hanya tertukar dianggap sama.',v,f'Panjang + lebar = {half}. Cukup periksa lebar 1 sampai {half//2} agar ukuran tidak terhitung dua kali, lalu pilih hasil kali yang lebih dari {bound}. Ada {v} pasangan.',f'sum(a*({half}-a)>{bound} for a in range(1,{half//2+1}))',unit=' pasangan',offsets=(1,2,-1))
  rows,cols=3+j,4+j;v=rows*(rows+1)*cols*(cols+1)//4
  m.number('sulit','menghitung persegi panjang',f'Sebuah kisi terdiri atas {rows} baris dan {cols} kolom persegi satuan. Berapa persegi panjang yang sisinya mengikuti garis kisi? Persegi juga dihitung sebagai persegi panjang.',v,'Pilih dua garis mendatar dari '+str(rows+1)+' garis dan dua garis tegak dari '+str(cols+1)+f' garis. Semua pilihan menentukan tepat satu persegi panjang, sehingga jumlahnya {v}.',f'sum(1 for a,b in combinations(range({rows+1}),2)for c,d in combinations(range({cols+1}),2))',unit=' persegi panjang',offsets=(1,-1,rows*cols))
  n=4+j;v=sum((n-k+1)**2 for k in range(1,n+1))
  m.number('sulit','persegi berbagai ukuran',f'Kisi persegi mempunyai {n} baris dan {n} kolom. Berapa persegi dari semua ukuran yang sisinya mengikuti garis kisi?',v,f'Persegi sisi 1 ada {n*n}; sisi 2 ada {(n-1)**2}; teruskan sampai sisi {n} yang hanya satu. Jumlah seluruhnya {v}.',f'sum((n-k+1)**2 for n in [{n}]for k in range(1,n+1))',unit=' persegi',offsets=(1,-1,n*n))
  n=5+j;s=3;v=2*n*s+2*s
  m.number('sulit','keliling gabungan',f'{n} persegi bersisi {s} cm digabung menjadi satu bangun yang tersambung melalui sisi penuh. Berapa keliling terbesar yang mungkin?',v,f'Empat sisi tiap persegi berjumlah {4*n*s} cm. Agar tersambung, diperlukan sedikitnya {n-1} sambungan. Setiap sambungan menghilangkan dua sisi dari keliling. Batas terbesar {v} cm tercapai jika persegi dijajarkan.',f'4*{n}*{s}-2*({n}-1)*{s}',unit=' cm',offsets=(s,-s,2*s))
  p,l=18+j*6,12+j;v=F(p*l,3)
  m.number('sulit','luas segitiga pada persegi panjang',f'Titik A, B, C, D adalah empat sudut persegi panjang secara berurutan. AB = {p} cm dan BC = {l} cm. P adalah titik tengah AB; Q di BC dengan BQ = 1/3 BC. Berapa luas segitiga DPQ?',v,f'Kurangi luas persegi panjang dengan tiga segitiga di luarnya: APD seluas 1/4, PBQ seluas 1/12, dan DCQ seluas 1/3 dari luas persegi panjang. Sisa 1/3 × {p} × {l} = {fmt(v)} cm².',f'F({p}*{l},1)-F({p}*{l},4)-F({p}*{l},12)-F({p}*{l},3)',unit=' cm²',offsets=(p,-p,l))
  s=10+j*2;a=4+j;v=s*s-4*a*a//2
  m.number('sulit','empat sudut dipotong',f'Dari setiap sudut kertas persegi bersisi {s} cm dipotong segitiga siku-siku sama kaki dengan kedua kaki {a} cm. Potongan tidak saling bertumpuk. Berapa luas kertas yang tersisa?',v,f'Luas awal {s*s} cm². Setiap potongan luasnya {a*a}/2 cm². Empat potongan berjumlah {2*a*a} cm², sehingga sisa {v} cm².',f'{s}**2-4*F({a}**2,2)',unit=' cm²',offsets=(a*a,-a*a,1))
  a=15+j*3;v=F(360-4*a,3)
  m.number('sulit','hubungan tiga sudut',f'Pada segitiga ABC, besar sudut B dua kali sudut A. Sudut C dibagi dua sama besar, masing-masing {a}°. Berapa besar sudut B?',v,f'Sudut C = 2 × {a}° = {2*a}°. Maka A + B = {180-2*a}°. Karena B = 2A, bagian B adalah 2/3 dari jumlah itu, yaitu {fmt(v)}°.',f'F(2*(180-2*{a}),3)',unit='°',offsets=(10,-10,20))
  p,l,w=16+j*2,10+j,1;v=(p+2*w)*(l+2*w)-p*l
  m.number('sulit','jalur di luar kebun',f'Di luar kebun persegi panjang {p} m × {l} m dibuat jalur selebar 1 m di seluruh sisinya, termasuk sudut. Berapa luas jalur itu?',v,f'Ukuran luar menjadi {p+2} m × {l+2} m. Luas jalur = luas luar − luas kebun = {v} m². Empat sudut juga termasuk.',f'({p}+2)*({l}+2)-{p}*{l}',unit=' m²',offsets=(-4,4,8))
 return m
if __name__=='__main__':build().save()
