"""Angle/line/shape items with integer-degree constraint checks and counting models."""
from itertools import combinations
from math import comb
from package import export
ITEMS=[];MODELS=[]
def add(level,prompt,answer,wrong,why,design):
 answer=str(answer);wrong=list(map(str,wrong));assert len({answer,*wrong})==4,(prompt,answer,wrong)
 ITEMS.append({'difficulty':level,'prompt':prompt,'answer':answer,'wrong':wrong,'explanation':why,'source':{'kind':'baru','design':design,'verification':'Sudut diperiksa dengan jumlah putaran; hitungan bangun memakai enumerasi pasangan garis atau titik.'}})
 MODELS.append({'design':design,'prompt':prompt,'answer':answer})
def num(level,prompt,n,why,design,unit=''):
 opts=[]
 for delta in [1,10,-1,-10,20,2,30]:
  x=n+delta
  if x>=0 and x!=n and x not in opts:opts.append(x)
  if len(opts)==3:break
 add(level,prompt,str(n)+unit,[str(x)+unit for x in opts],why,design)

E3=[('Pojok bingkai berupa sudut siku-siku. Besarnya ...','90°',['45°','120°','180°'],'Sudut siku-siku besarnya 90°.'),('Sudut 120° lebih besar berapa derajat daripada satu sudut siku-siku?','30°',['20°','40°','90°'],'Satu sudut siku-siku bernilai 90°. Selisih 120°−90° adalah 30°.'),('Dua sudut siku-siku disatukan berdampingan tanpa tumpang tindih. Jumlahnya ...','180°',['90°','120°','360°'],'Dua kali 90° sama dengan 180°.')]
E4=[('Dua garis berbeda pada bidang datar tidak bertemu meskipun diperpanjang. Kedudukannya ...','sejajar',['tegak lurus','berimpit','berpotongan miring'],'Garis berbeda yang tidak berpotongan pada bidang yang sama disebut sejajar.'),('Dua garis bertemu membentuk sudut 40° dan 140°. Hubungannya ...','berpotongan tetapi tidak tegak lurus',['sejajar','berimpit','tegak lurus'],'Keduanya bertemu, tetapi sudut pertemuannya bukan 90°.'),('Dua garis pada lembar transparan ditumpuk sehingga semua titiknya tepat berada pada garis yang sama. Hubungannya ...','berimpit',['sejajar dan berbeda','berpotongan siku-siku','berpotongan miring'],'Garis berimpit menempati seluruh titik yang sama.')]
E5=[('Dua garis bertemu membentuk sudut 90°. Hubungannya ...','tegak lurus',['sejajar','berimpit','tidak sebidang'],'Pertemuan bersudut siku-siku menunjukkan garis tegak lurus.'),('Dua garis berpotongan dengan sudut terkecil 80°. Apakah keduanya tegak lurus?','tidak, karena sudutnya bukan 90°',['ya, semua garis berpotongan tegak lurus','ya, karena 80 lebih dari nol','tidak, karena semua garis lurus sejajar'],'Tegak lurus mensyaratkan sudut pertemuan 90°, bukan sekadar berpotongan.'),('Dua garis tegak lurus yang memanjang melewati titik potong membentuk berapa sudut siku-siku di titik itu?','4',['1','2','3'],'Empat daerah sudut di sekitar titik potong masing-masing bersudut 90°.')]
E6=[('Persegi memiliki berapa titik sudut?','4',['2','3','5'],'Empat pertemuan sisi persegi membentuk empat titik sudut.'),('Segitiga memiliki berapa titik sudut?','3',['2','4','6'],'Segitiga memiliki tiga sisi dan tiga titik sudut.'),('Segienam sederhana memiliki berapa titik sudut?','6',['4','5','8'],'Segienam memiliki enam sisi dan enam titik sudut.')]
E7=[('Dua sinar berlawanan arah pada satu garis membentuk sudut ...','180°',['90°','120°','360°'],'Sudut lurus besarnya 180°.'),('Setengah sudut lurus besarnya ...','90°',['45°','60°','180°'],'Setengah dari 180° ialah 90°.'),('Bagian lurus suatu lintasan menunjukkan setengah putaran. Jika satu putaran 360°, setengah putaran ialah ...','180°',['90°','270°','720°'],'Setengah dari 360° adalah 180°.')]
E8=[('Kartu diputar satu putaran penuh hingga arah semula. Besar putarannya ...','360°',['90°','180°','270°'],'Satu putaran penuh bernilai 360°.'),('Sebuah penunjuk bergerak dua putaran penuh. Total putarannya ...','720°',['360°','540°','900°'],'Dua putaran berarti 2×360°=720°.'),('Tiga putaran penuh berturut-turut berjumlah ...','1.080°',['720°','900°','1.260°'],'Tiga kali 360° sama dengan 1.080°.')]
E9=[('Seperempat putaran penuh sama dengan ...','90°',['45°','180°','270°'],'360° dibagi empat menghasilkan 90°.'),('Setengah putaran penuh sama dengan ...','180°',['90°','270°','360°'],'360° dibagi dua menghasilkan 180°.'),('Tiga perempat putaran penuh sama dengan ...','270°',['90°','180°','360°'],'Tiga bagian dari empat bagian 90° berjumlah 270°.')] 
E10=[('Bangun dengan tiga sisi lurus dan tiga titik sudut disebut ...','segitiga',['segiempat','segilima','lingkaran'],'Nama segitiga menunjukkan tiga sisinya.'),('Bangun sederhana dengan lima sisi lurus dan lima titik sudut disebut ...','segilima',['segitiga','segiempat','segienam'],'Lima sisi dan lima titik sudut merupakan ciri segilima.'),('Bangun sederhana dengan empat sisi lurus dan empat titik sudut termasuk kelompok ...','segiempat',['segitiga','segilima','lingkaran'],'Kelompok segiempat memiliki empat sisi lurus.')]
M5=[('Tiga garis a, b, c berbeda pada bidang datar. a sejajar b dan c tegak lurus a. Hubungan c dengan b ialah ...','tegak lurus',['sejajar','berimpit','tidak mungkin berpotongan'],'Garis yang tegak lurus salah satu dari dua garis sejajar juga tegak lurus garis lainnya.'),('Tiga garis a, b, c berbeda pada bidang datar. a sejajar b dan b sejajar c. Hubungan a dengan c ialah ...','sejajar',['tegak lurus','berimpit','pasti berpotongan miring'],'Garis-garis sebidang yang sejajar dengan garis sama memiliki arah sejajar.'),('Tiga garis a, b, c berbeda pada bidang datar. a dan c sama-sama tegak lurus b. Hubungan a dengan c ialah ...','sejajar',['tegak lurus','berimpit','pasti berpotongan miring'],'Dua garis berbeda sebidang yang tegak lurus garis sama saling sejajar.')]
M6=[('Segiempat mempunyai empat sisi sama panjang dan empat sudut siku-siku. Namanya ...','persegi',['persegi panjang dengan panjang dan lebar berbeda','segitiga','lingkaran'],'Empat sisi sama serta empat siku-siku merupakan ciri persegi.'),('Segiempat memiliki dua pasang sisi berhadapan sama panjang dan empat sudut siku-siku. Dua sisi yang berdekatan berbeda panjang. Bangun itu ...','persegi panjang yang bukan persegi',['persegi','segitiga sama sisi','lingkaran'],'Empat siku-siku dan sisi berdekatan berbeda panjang menunjukkan persegi panjang bukan persegi.'),('Segiempat memiliki tepat satu pasang sisi sejajar, sedangkan dua sisi lain tidak sejajar. Bangun itu ...','trapesium',['persegi','persegi panjang','jajargenjang'],'Tepat satu pasang sisi sejajar merupakan ciri trapesium pada pengelompokan ini.')]

for i,(acute,obtuse,object_)in enumerate([(35,110,'bingkai'),(50,125,'kertas'),(75,150,'ubin')]):
 add('mudah',f'Sudut {acute}° termasuk jenis ...','lancip',['siku-siku','tumpul','lurus'],f'{acute}° kurang dari 90°, sehingga lancip.','E1')
 add('mudah',f'Sudut {obtuse}° lebih dari 90° dan kurang dari 180°. Jenisnya ialah ...','tumpul',['lancip','siku-siku','lurus'],'Sudut tumpul berada di antara 90° dan 180°.','E2')
 add('mudah',*E3[i],'E3')
 add('mudah',*E4[i],'E4')
 add('mudah',*E5[i],'E5')
 add('mudah',*E6[i],'E6')
 add('mudah',*E7[i],'E7')
 add('mudah',*E8[i],'E8')
 add('mudah',*E9[i],'E9')
 add('mudah',*E10[i],'E10')
for i,n in enumerate([25,40,65]):
 num('sedang',f'Sudut siku-siku dibagi dua. Satu bagian {n}°. Besar bagian lain ialah ...',90-n,f'Kedua bagian berjumlah 90°, jadi sisanya 90°−{n}°={90-n}°.','M1','°')
 num('sedang',f'Dua sudut berdampingan membentuk garis lurus. Jika satu {n+30}°, sudut yang lain ...',180-n-30,f'Jumlahnya 180°. Sudut lain 180°−{n+30}°={180-n-30}°.','M2','°')
 num('sedang',f'Di sekeliling satu titik ada tiga sudut: {n}°, 100°, dan satu belum diketahui. Sudut terakhir ialah ...',260-n,f'Satu putaran penuh 360°. Sisanya 360°−{n}°−100°={260-n}°.','M3','°')
 num('sedang',f'Sebuah penunjuk diputar searah jarum jam 90°, lalu {n}° lagi. Besar seluruh putarannya ialah ...',90+n,f'Putaran searah dijumlahkan: 90°+{n}°={90+n}°.','M4','°')
 add('sedang',*M5[i],'M5')
 add('sedang',*M6[i],'M6')
 num('sedang',f'Jumlah sudut dalam segitiga adalah 180°. Pada segitiga, dua sudutnya {n}° dan {n+20}°. Sudut ketiganya ...',160-2*n,f'Kurangi 180° dengan dua sudut yang diketahui: 180°−{n}°−{n+20}°={160-2*n}°.','M7','°')
 sides=3+i;num('sedang',f'Satu sudut bangun bersisi {sides} dipotong lurus. Potongan memotong dua sisi yang bertemu pada sudut itu, tidak melalui sudut lain, dan hanya bagian utama yang dihitung. Berapa sisi bagian utama sekarang?',sides+1,f'Satu sudut lama hilang dan dua titik sudut baru muncul. Jumlah sisi bertambah satu: {sides}+1={sides+1}.','M8')
 num('sedang',f'Pada busur derajat yang sama, sisi pertama tepat di tanda {n}° dan sisi kedua di tanda {n+80}°. Sudut kecil di antaranya ialah ...',80,f'Besar sudut merupakan selisih bacaan pada skala yang sama: {n+80}°−{n}°=80°.','M9','°')
 add('sedang',f'Sudut P besarnya {n}°. Sudut Q lebih besar 90° daripada P. Jenis Q ialah ...','tumpul',['lancip','siku-siku','lurus'],f'Q={n+90}°, berada di atas 90° dan di bawah 180°.','M10')
for z in [0,1]:
 parts=[1,2,3]if z==0 else[1,3,5];unit=180//sum(parts);assert unit*sum(parts)==180
 num('sulit',f'Tiga sudut berurutan mengisi satu sudut lurus. Besarnya berturut-turut {parts[0]}, {parts[1]}, dan {parts[2]} kali satu sudut kecil yang sama. Besar sudut terkecil ialah ...',unit,f'Jumlah satuan sudut {sum(parts)} bagian setara 180°. Satu bagian 180°÷{sum(parts)}={unit}°.','H1','°')
 count=4+z;extra=40 if z==0 else 35;base=(360-extra)//count;assert base*count+extra==360
 num('sulit',f'Di sekitar satu titik terdapat {count} sudut. Satu sudut {extra}° lebih besar daripada setiap sudut lain, sedangkan sudut lain sama besar. Besar sudut terbesar ialah ...',base+extra,f'Kurangi kelebihan {extra}° dari 360°, lalu bagi {count}: sudut dasar {base}°. Sudut terbesar {base}+{extra}={base+extra}°.','H2','°')
 mid=10 if z==0 else 5;last=20 if z==0 else 5;small=(90-mid-last)//4;assert small*4+mid+last==90;v=2*small+last
 num('sulit',f'Satu sudut siku-siku dibagi tiga. Bagian kedua {mid}° lebih besar dari pertama. Bagian ketiga dua kali bagian pertama ditambah {last}°. Besar bagian ketiga ialah ...',v,f'Kurangi tambahan {mid}+{last}={mid+last}° dari 90°. Sisa {90-mid-last}° setara empat bagian pertama, sehingga bagian pertama {small}°. Bagian ketiga {v}°.','H3','°')
 total=13 if z==0 else 8;pairs=[(a,b)for a,b in combinations(range(1,13),2)if a+b==total and 90<min(b-a,12-(b-a))*30<180];v=len(pairs)
 num('sulit',f'Dua angka berbeda pada muka jam dipilih. Jumlah angka yang dipilih {total}, dan dua sinar dari pusat ke kedua angka membentuk sudut kecil tumpul. Pasangan terbalik dihitung sama. Ada berapa pasangan?',v,'Satu selang angka jam bernilai 30°. Periksa pasangan berjumlah '+str(total)+' dan sudut kecilnya harus lebih dari 90° tetapi kurang dari 180°. Pasangan sah '+', '.join(str(t)for t in pairs)+f', berjumlah {v}.','H4')
 cuts=2+z
 num('sulit',f'Sebuah persegi dipotong pada {cuts} sudut yang berbeda. Setiap potongan lurus hanya membuang sudut itu, memotong dua sisi berdekatan, dan tidak memotong hasil potongan lain. Berapa sisi bagian utama?',4+cuts,f'Setiap sudut terpotong menambah satu sisi pada bagian utama. Jadi 4+{cuts}={4+cuts}.','H5')
 turns=[90,180,90]if z==0 else[180,90,180];net=sum(turns)%360
 num('sulit',f'Penunjuk diputar searah jarum jam berturut-turut {turns[0]}°, {turns[1]}°, {turns[2]}°. Berapa derajat tambahan terkecil searah jarum jam agar kembali ke arah awal?',(-net)%360,f'Total putaran {sum(turns)}°. Setelah mengabaikan putaran penuh 360°, sisa arah {net}°. Tambahan terkecil {(-net)%360}° mengembalikan arah awal.','H6','°')
 cols,rows=(4,2)if z==0 else(3,3);v=comb(cols+1,2)*comb(rows+1,2)
 num('sulit',f'Kisi terdiri atas {cols} kolom dan {rows} baris petak persegi. Semua garis kisi lengkap. Ada berapa persegi panjang yang sisi-sisinya mengikuti garis kisi? Persegi ikut dihitung.',v,f'Ada {cols+1} garis tegak, pilih dua dengan {comb(cols+1,2)} cara. Ada {rows+1} garis mendatar, pilih dua dengan {comb(rows+1,2)} cara. Tiap pasangan membentuk satu persegi panjang, total {v}.','H7')
 step=30 if z==0 else 20;angles=list(range(0,181,step));pairs=[(a,b)for a,b in combinations(angles,2)if b-a<90];v=len(pairs)
 num('sulit',f'Dari satu titik dibuat sinar berarah '+', '.join(str(a)+'°'for a in angles)+'. Ada berapa pasangan sinar yang membentuk sudut lancip?',v,f'Sudut lancip kurang dari 90°. Untuk selisih '+', '.join(str(x)+'°'for x in range(step,90,step))+' jumlah pasangannya '+', '.join(str(sum(b-a==x for a,b in pairs))for x in range(step,90,step))+f'. Total {v}.','H8')
 basepoints=4+z;v=comb(basepoints,2)
 num('sulit',f'Ada {basepoints} titik berbeda pada satu garis lurus dan satu titik puncak di luar garis. Puncak dihubungkan ke setiap titik pada garis. Ada berapa segitiga dengan puncak itu dan dua titik pada garis sebagai sudut lainnya?',v,f'Pilih dua dari {basepoints} titik dasar. Hitung pasangan tanpa mengulang urutan: '+str(v)+' pasangan. Tiap pasangan bersama puncak membentuk satu segitiga.','H9')
 extra=30 if z==0 else 15;small=(180-extra)//3;assert small*3+extra==180
 num('sulit',f'Jumlah sudut segitiga 180°. Dua sudutnya sama besar, sedangkan sudut ketiga {extra}° lebih besar dari salah satunya. Sudut terbesar ialah ...',small+extra,f'Kurangi kelebihan {extra}° dari 180° menjadi {180-extra}°. Tiga bagian sama masing-masing {small}°. Sudut terbesar {small+extra}°.','H10','°')
 extra=30 if z==0 else 60;small=(180-extra)//3;assert small*3+extra==180;large=2*small+extra;v=large-small
 num('sulit',f'Dua garis lurus berpotongan. Satu sudut dua kali sudut yang berdampingan ditambah {extra}°. Besar selisih kedua sudut itu ialah ...',v,f'Dua sudut berdampingan berjumlah 180°. Kurangi {extra}°, lalu bagi tiga: sudut kecil {small}°. Sudut besar {large}°. Selisih {v}°.','H11','°')
 cols,rows=(4,3)if z==0 else(5,3);terms=[(cols-k+1)*(rows-k+1)for k in range(1,min(cols,rows)+1)];v=sum(terms)
 num('sulit',f'Kisi lengkap memiliki {cols} kolom dan {rows} baris petak satuan. Ada berapa persegi dari semua ukuran yang sisi-sisinya mengikuti garis kisi?',v,'Jumlah persegi menurut panjang sisi 1,2,... petak adalah '+', '.join(map(str,terms))+f'. Total {v}.','H12')
 rays=8 if z==0 else 12;step=360//rays;pairs=[(a,b)for a,b in combinations(range(rays),2)if 90<min((b-a)*step,360-(b-a)*step)<180];v=len(pairs)
 num('sulit',f'Dari satu titik dibuat {rays} sinar dengan jarak sudut sama besar mengelilingi satu putaran. Ada berapa pasangan sinar yang sudut kecilnya tumpul? Pasangan terbalik dihitung sama.',v,f'Satu selang {step}°. Dari tiap sinar ada {2*v//rays} pasangan arah yang memberi sudut kecil antara 90° dan 180°. Hitungan {rays}×{2*v//rays} dibagi dua karena setiap pasangan terulang; hasil {v}.','H13')
 lines=4+z;v=comb(lines,2)
 num('sulit',f'Ada {lines} garis berbeda pada bidang datar. Setiap pasangan garis berpotongan dan tidak ada tiga garis melalui titik yang sama. Ada berapa titik potong?',v,f'Setiap pasangan menyumbang satu titik yang berbeda. Banyak pasangan ialah '+str(lines-1)+' + '+ ' + '.join(map(str,range(lines-2,0,-1)))+f' = {v}.','H14')
 horizontal=3+z;vertical=4;v=horizontal*vertical*4
 num('sulit',f'{horizontal} garis mendatar berbeda dipotong {vertical} garis tegak berbeda yang tegak lurus. Semua garis memanjang penuh. Jika empat sudut siku-siku di tiap titik potong dihitung terpisah, berapa jumlahnya?',v,f'Ada {horizontal}×{vertical}={horizontal*vertical} titik potong. Masing-masing memiliki empat sudut siku-siku; total {v}.','H15')
 large=150 if z==0 else 120;gap=30 if z==0 else 20;small=(large-gap)//2;assert 2*small+gap==large
 num('sulit',f'Sudut {large}° dibagi dua. Bagian pertama {gap}° lebih kecil daripada kedua. Besar bagian kedua ialah ...',small+gap,f'Kurangi selisih {gap}° lalu bagi dua: bagian kecil {small}°. Bagian besar {small}+{gap}={small+gap}°.','H16','°')
 counts=[1,2,3]if z==0 else[2,3,4];unit=180//sum(counts);v=(counts[0]+counts[1])*unit
 num('sulit',f'Empat sinar A, B, C, D berurutan dari satu titik. A dan D berlawanan arah. Sudut AB, BC, CD berturut-turut {counts[0]}, {counts[1]}, {counts[2]} kali satu bagian sama. Besar sudut AC ialah ...',v,f'A sampai D berjumlah 180°. Satu bagian 180°÷{sum(counts)}={unit}°. A sampai C mencakup {sum(counts[:2])} bagian, yaitu {v}°.','H17','°')
 if z==0:
  num('sulit','Enam sinar dari satu titik membagi satu putaran menjadi enam sudut sama besar. Setiap dua sinar yang bersebelahan membentuk 60°. Berapa pasangan sinar yang membentuk sudut kecil 120°?',6,'Dari setiap sinar ada dua pasangan berjarak dua selang. Ada 6×2 hitungan, tetapi setiap pasangan terhitung dua kali, jadi 6.','H18')
 else:
  num('sulit','Delapan sinar dari satu titik membagi satu putaran menjadi delapan sudut sama besar. Ada berapa pasangan sinar yang saling tegak lurus?',8,'Satu selang 45°. Sudut 90° memerlukan dua selang. Setiap sinar punya dua pasangan demikian; 8×2 dibagi dua karena pasangan terulang, hasil 8.','H18')
 moves=3 if z==0 else 6;valid=[k for k in range(moves+1)if (90*k-45*(moves-k))%360==0];v=sum(comb(moves,k)for k in valid)
 num('sulit',f'Robot mula-mula menghadap utara. Setiap gerakan hanya boleh berputar 90° searah jarum jam atau 45° berlawanan. Setelah tepat {moves} gerakan, robot harus kembali menghadap utara. Ada berapa urutan gerak yang mungkin?',v,'Arah kembali semula memerlukan '+', '.join(map(str,valid))+' putaran searah. '+('Satu putaran searah dapat ditempatkan pada langkah pertama, kedua, atau ketiga: 3 urutan.'if moves==3 else'Dua putaran searah dapat menempati dua dari enam langkah. Banyak pilihannya 5+4+3+2+1=15. Sisa empat langkah berputar berlawanan 45°.'),'H19')
 difference=35+z*5;third=180-3*difference;v=max(2*difference,third)
 num('sulit',f'Jumlah sudut segitiga 180°. Sudut kedua dua kali sudut pertama dan lebih besar {difference}° dari pertama. Besar sudut terbesar segitiga itu ialah ...',v,f'Selisih sudut kedua dan pertama sama dengan sudut pertama, yaitu {difference}°. Kedua {2*difference}°, ketiga 180°−{3*difference}°={third}°. Terbesar {v}°.','H20','°')
assert len(ITEMS)==100
# A basic item coincides with an already reviewed bank question; reuse its identity and current wording.
from package import source
shared=source('docs/kurikulum/kelas-03-sd/bank-soal/matematika/07-bangun-datar-keliling-dan-luas-awal')[0]
index=next(i for i,x in enumerate(ITEMS)if x['source']['design']=='E10');ITEMS[index]=shared
from diagrams import grid,clock
seen={'H7':0,'H12':0}
for item in ITEMS:
 design=item['source'].get('design')
 if design in seen:
  z=seen[design];seen[design]+=1
  cols,rows=((4,2)if z==0 else(3,3))if design=='H7'else((4,3)if z==0 else(5,3))
  path=grid(cols,rows);item['new_images']={path.name:path};item['prompt']='[GAMBAR: '+path.name+']\n'+item['prompt']
 if design=='H4':
  path=clock();item['new_images']={path.name:path};item['prompt']='[GAMBAR: '+path.name+']\n'+item['prompt']

if __name__=='__main__':
 import json
 p=export('matematika',6,ITEMS,['Dasar: jenis sudut, garis sejajar/tegak lurus, ciri bangun datar.','Pengayaan sesuai rancangan kelas 4: sudut dalam derajat, putaran, dan penghitungan bangun; aturan tambahan yang dibutuhkan disebut dalam soal.','Empat puluh desain; konteks dan bentuk pertanyaan bervariasi. Rumus hitungan pasangan diverifikasi sebagai pasangan tak berurutan.'])
 (p/'VERIFIKASI-MODEL.json').write_text(json.dumps([{'design':x['source']['design'],'prompt':x['prompt'],'answer':x['answer'],'reasoning':x['explanation']}for x in ITEMS if 'existing'not in x],ensure_ascii=False,indent=2)+'\n')
