from common import *
def build():
 m=Material('matematika',7)
 for j in range(5):
  p,l,t=4+j,3+j,2+j;v=p*l*t
  m.number('mudah','kubus satuan',f'Balok tersusun dari kubus satuan: {p} kubus sepanjangnya, {l} kubus selebarnya, dan {t} lapisan ke atas. Berapa kubus satuan seluruhnya?',v,f'Setiap lapisan berisi {p} × {l} = {p*l} kubus. Ada {t} lapisan, jadi total {v}.',f'{p}*{l}*{t}',unit=' kubus',offsets=(p*l,-p*l,1))
  s=3+j
  m.number('mudah','kubus berlapis',f'Sebuah kubus besar memiliki {s} kubus satuan pada setiap rusuk. Berapa kubus satuan yang menyusunnya?',s**3,f'Ada {s} lapisan dan tiap lapisan {s} × {s} kubus. Total {s} × {s} × {s} = {s**3}.',f'{s}**3',unit=' kubus',offsets=(s*s,-s*s,s))
  p,l,t=5+j,3,4+j;total=p*l*t
  m.number('mudah','tinggi tumpukan',f'Kotak penuh berisi {total} kubus satuan. Alasnya memuat {p} baris, masing-masing 3 kubus. Ada berapa lapisan kubus di dalam kotak?',t,f'Isi satu lapisan {p} × 3 = {p*3} kubus. Banyak lapisan {total} ÷ {p*3} = {t}.',f'{total}//({p}*3)',unit=' lapisan',offsets=(1,2,-1))
  p,l,t=6+j,4,3;v=2*(p+l+t)
  m.number('mudah','kerangka balok',f'Kerangka balok berukuran panjang {p} cm, lebar 4 cm, dan tinggi 3 cm. Berapa jumlah panjang seluruh 12 rusuknya?',4*(p+l+t),f'Ada empat rusuk untuk setiap ukuran. Jumlah panjangnya 4 × ({p} + 4 + 3) = {4*(p+l+t)} cm.',f'4*({p}+4+3)',unit=' cm',offsets=(4,-4,8))
  s=4+j;v=6*s*s
  m.number('mudah','luas enam sisi',f'Kubus kertas dengan rusuk {s} cm memiliki enam sisi. Jika seluruh sisinya dibentangkan tanpa tumpang tindih, berapa jumlah luasnya?',v,f'Tiap sisi berupa persegi seluas {s*s} cm². Enam sisi luasnya 6 × {s*s} = {v} cm².',f'6*{s}**2',unit=' cm²',offsets=(s*s,-s*s,s))
  p,l,t=4+j,2+j,3;v=p*l
  m.number('mudah','tampak atas',f'Susunan balok penuh memiliki alas {p} kubus × {l} kubus dan tinggi 3 kubus. Dilihat tepat dari atas, berapa persegi satuan yang tampak?',v,f'Tampak atas menunjukkan alas sepanjang {p} dan selebar {l}. Tinggi tidak menambah banyak persegi pada tampak atas; jumlahnya {v}.',f'{p}*{l}',unit=' persegi',offsets=(3,-1,p))
 for j in range(5):
  p,l,t=6+j,4,3;hole=2*(1+j);v=p*l*t-hole
  m.number('sedang','mengurai bangun',f'Balok penuh tersusun {p} × 4 × 3 kubus satuan. Sebanyak {hole} kubus di salah satu sudut atas diambil. Berapa kubus yang masih ada?',v,f'Isi awal {p} × 4 × 3 = {p*l*t}. Kurangi kubus yang diambil: {p*l*t} − {hole} = {v}.',f'{p}*4*3-{hole}',unit=' kubus',offsets=(hole,-hole,1))
  heights=[1+j,3+j,2+j,4+j];v=sum(heights)
  m.number('sedang','menghitung kolom',f'Empat kolom kubus berdiri berjajar pada alas yang sama, tanpa kolom tersembunyi. Tingginya berturut-turut {", ".join(map(str,heights))} kubus. Berapa kubus dalam seluruh susunan?',v,f'Jumlahkan isi keempat kolom: '+ ' + '.join(map(str,heights))+f' = {v}. Tidak hanya menghitung kubus yang terlihat dari samping.',f'sum({heights})',unit=' kubus',offsets=(1,2,-1))
  p,l,t=7+j,3,4;v=2*(p*l+p*t+l*t)
  m.number('sedang','membentangkan balok',f'Balok berukuran {p} cm × 3 cm × 4 cm dibuka menjadi jaring-jaring. Berapa jumlah luas keenam bidangnya?',v,f'Ada dua bidang {p} × 3, dua bidang {p} × 4, dan dua bidang 3 × 4. Jumlahnya {v} cm².',f'2*({p}*3+{p}*4+3*4)',unit=' cm²',offsets=(12,-12,p*3))
  p,l,t=8+j*2,6,4;side=2;v=(p//side)*(l//side)*(t//side)
  m.number('sedang','mengisi kotak',f'Kotak bagian dalam berukuran {p} cm × 6 cm × 4 cm diisi penuh kubus bersisi 2 cm tanpa celah. Berapa kubus yang masuk?',v,f'Sepanjang tiga arah muat {p//2}, 3, dan 2 kubus. Total {p//2} × 3 × 2 = {v}.',f'({p}//2)*(6//2)*(4//2)',unit=' kubus',offsets=(2,-2,6))
  s=4+j;v=s*s*(s-1)
  m.number('sedang','satu lapisan hilang',f'Kubus besar tersusun dari {s} × {s} × {s} kubus satuan. Seluruh lapisan paling atas diangkat. Berapa kubus tersisa?',v,f'Satu lapisan berisi {s*s}. Setelah diangkat tersisa {s-1} lapisan, jadi total {s*s} × {s-1} = {v}.',f'{s}**3-{s}**2',unit=' kubus',offsets=(s*s,-s*s,1))
  a,b,c=2+j,3+j,4+j;v=a*b*c
  m.number('sedang','dimensi dari tampak',f'Balok penuh tampak dari depan selebar {a} dan setinggi {c} kubus. Dari samping terlihat kedalaman {b} kubus dan tinggi yang sama. Berapa kubus satuan pembentuk balok?',v,f'Lebar {a}, kedalaman {b}, tinggi {c}; ketiganya dikalikan, bukan menjumlah dua tampak yang saling bertumpang tindih. Total {v}.',f'{a}*{b}*{c}',unit=' kubus',offsets=(a*c,-a*b,1))
 for j in range(5):
  n=3+j;v=12*(n-2)
  m.number('sulit','kubus dicat dua sisi',f'Seluruh permukaan kubus besar dicat, lalu dipisah menjadi {n} × {n} × {n} kubus satuan. Berapa kubus kecil yang tepat dua sisinya terkena cat?',v,f'Kubus dengan dua sisi dicat terletak di sepanjang 12 rusuk, selain sudut. Tiap rusuk menyumbang {n-2} kubus, total {v}.',f'sum(sum(c in (0,{n-1})for c in xyz)==2 for xyz in product(range({n}),repeat=3))',unit=' kubus',offsets=(8,-8,12))
  n=3+j;v=6*(n-2)**2
  m.number('sulit','kubus dicat satu sisi',f'Kubus dengan {n} kubus kecil pada setiap rusuk dicat di seluruh bagian luar. Setelah dipisah, berapa kubus kecil yang tepat satu sisinya dicat?',v,f'Kubus itu berada di bagian tengah setiap bidang, bukan pada rusuk. Setiap bidang menyumbang ({n} − 2)² kubus; enam bidang menghasilkan {v}.',f'sum(sum(c in (0,{n-1})for c in xyz)==1 for xyz in product(range({n}),repeat=3))',unit=' kubus',offsets=(6,-1,12))
  n=4+j;v=n**3-(n-2)**3
  m.number('sulit','kubus lapisan luar',f'Kubus besar berukuran {n} × {n} × {n} kubus satuan. Semua kubus kecil yang memiliki sedikitnya satu sisi pada permukaan luar diambil. Berapa kubus yang diambil?',v,f'Kubus yang tidak diambil membentuk bagian dalam berukuran ({n} − 2)³. Yang diambil {n}³ − ({n} − 2)³ = {v}.',f'sum(any(c in (0,{n-1})for c in xyz)for xyz in product(range({n}),repeat=3))',unit=' kubus',offsets=(1,-1,8))
  n=3+j;v=n*(n+1)*(2*n+1)//6
  m.number('sulit','piramida bertingkat',f'Susunan bertingkat memiliki lapisan atas 1 × 1 kubus, lapisan di bawahnya 2 × 2, lalu 3 × 3, hingga alas {n} × {n}. Tidak ada rongga. Berapa kubus seluruhnya?',v,f'Isi tiap lapisan adalah 1², 2², hingga {n}². Jumlahkan semuanya sehingga diperoleh {v}.',f'sum(k*k for k in range(1,{n+1}))',unit=' kubus',offsets=(n*n,-n,1))
  p,l,t=6+j,5,4;v=p*l*t-2*2*t
  m.number('sulit','terowongan tegak',f'Balok {p} × 5 × 4 kubus satuan dilubangi lurus dari atas ke bawah dengan penampang 2 × 2 kubus. Lubang berada di dalam alas, bukan di tepi. Berapa kubus tersisa?',v,f'Balok awal {p*5*4} kubus. Lubang menembus empat lapisan, masing-masing menghilangkan empat kubus, jadi terambil 16. Sisa {v}.',f'{p}*5*4-2*2*4',unit=' kubus',offsets=(4,-4,16))
  n=3+j;v=6*n*n+4
  m.number('sulit','perubahan permukaan',f'Kubus besar bersisi {n} satuan tersusun penuh dari kubus satuan. Satu kubus kecil di tengah salah satu bidang luar diambil; kubus itu bukan di rusuk. Berapa luas seluruh permukaan bangun yang tersisa, termasuk cekungannya?',v,f'Satu bidang luar seluas 1 hilang, tetapi lima bidang baru terbuka pada cekungan. Luas bertambah 4, sehingga 6 × {n}² + 4 = {v}.',f'6*{n}**2-1+5',unit=' satuan luas',offsets=(1,-1,-4))
  p,l,t=8+j,7,6;v=(p-2)*(l-2)*(t-2)
  m.number('sulit','bagian tidak dicat',f'Balok {p} × 7 × 6 kubus satuan dicat pada seluruh permukaan luar, kemudian dibongkar. Berapa kubus kecil yang sama sekali tidak terkena cat?',v,f'Kubus tanpa cat hanya di bagian dalam: ({p} − 2) × (7 − 2) × (6 − 2) = {v}. Lapisan batas dari keenam arah tidak disertakan.',f'sum(0<x<{p-1} and 0<y<6 and 0<z<5 for x in range({p})for y in range(7)for z in range(6))',unit=' kubus',offsets=(1,-1,20))
  n=3+j;v=6*n*n-2*n*n
  m.number('sulit','dua balok digabung',f'Dua kubus sama besar, masing-masing bersisi {n} cm, direkatkan pada satu bidang penuh. Berapa luas permukaan luar bangun gabungannya?',10*n*n,f'Semula ada 12 bidang persegi. Dua bidang yang direkatkan menjadi bagian dalam. Jadi luas luar 10 × {n}² = {10*n*n} cm².',f'12*{n}**2-2*{n}**2',unit=' cm²',offsets=(n*n,-n*n,2*n*n))
 from nets import enrich
 return enrich(m)
if __name__=='__main__':build().save()
