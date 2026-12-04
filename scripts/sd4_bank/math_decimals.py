"""Forty varied decimal problem designs; exact integer hundredths avoid rounding errors."""
from fractions import Fraction
from itertools import permutations,combinations
from package import export
ITEMS=[];EVIDENCE=[]
def D(n):return str(n//100)+','+str(n%100).zfill(2)
def F(n,d):return f'{n}/{d}'
def add(level,prompt,answer,wrong,why,model):
 answer=str(answer);wrong=list(map(str,wrong));assert len({answer,*wrong})==4,(prompt,answer,wrong)
 ITEMS.append({'difficulty':level,'prompt':prompt,'answer':answer,'wrong':wrong,'explanation':why,'source':{'kind':'baru','design':model,'verification':'Aritmetika bilangan bulat perseratus; soal kendala diperiksa dengan enumerasi.'}})
 EVIDENCE.append({'design':model,'prompt':prompt,'correct':answer})
def num(level,prompt,n,why,model,decimal=False):
 wrong=[]
 for step in [1,-1,10,-10,2,-2,20,100]:
  v=n+step
  if v>=0 and v!=n and v not in wrong:wrong.append(v)
  if len(wrong)==3:break
 fn=D if decimal else str;add(level,prompt,fn(n),[fn(x)for x in wrong],why,model)
for a,b,c in [(3,13,23),(6,27,46),(8,48,72)]:
 add('mudah',f'Pita {a}/10 meter dinyatakan dalam desimal menjadi ...',D(a*10),[D(a),D(a*10+1),D(a*10-1)],f'Satu persepuluhan sama dengan sepuluh perseratus: {a}/10 = {a*10}/100 = {D(a*10)}.','E1')
 num('mudah',f'Bilangan {b}/100 ditulis dalam bentuk desimal ialah ...',b,f'Penyebut 100 memakai dua tempat di belakang koma, sehingga {b}/100 = {D(b)}.','E2',True)
 tens,ones=divmod(c,10)
 add('mudah',f'Pada {D(c)}, angka {ones} menempati nilai ...','perseratusan',['persepuluhan','satuan','puluhan'],'Angka kedua di belakang koma menempati perseratusan.','E3')
 num('mudah',f'Sebanyak {b} dari 100 petak sama luas diwarnai. Berapa perseratus bagian yang diwarnai?',b,f'{b} dari 100 petak berarti {b}/100 bagian.','E4')
 vals=[c,c+2,c+10,c+12];add('mudah',f'Bilangan terkecil di antara {"; ".join(D(x)for x in vals)} ialah ...',D(c),list(map(D,vals[1:])),f'Semua memiliki satuan sama. Banyak perseratusnya paling kecil {c}.','E5')
 num('mudah',f'Bentuk pecahan berpenyebut 100 untuk {D(a*10)} ialah berapa per seratus?',a*10,f'{D(a*10)} sama dengan {a}/10 atau {a*10}/100.','E6')
 num('mudah',f'Satu meter sama dengan 100 cm. Jarak {D(c)} m sama dengan ... cm.',c,f'{D(c)} m adalah {c}/100 meter, yaitu {c} cm.','E7')
 num('mudah',f'Dari pita satu meter dibagi 100 bagian sama panjang, {b} bagian diambil. Panjang yang diambil ... meter.',b,f'Setiap bagian 1/100 m, jadi {b} bagian bernilai {D(b)} m.','E8',True)
 add('mudah',f'Kartu bertuliskan {a*10}/100 dan {a}/10. Hubungan kedua nilainya ialah ...','sama besar',['kartu pertama selalu lebih besar','kartu kedua selalu lebih besar','tidak dapat dibandingkan'],f'{a*10}/100 dapat disederhanakan dengan membagi pembilang dan penyebut dengan 10 menjadi {a}/10.','E9')
 num('mudah',f'Gabungan {tens}/10 dan {ones}/100 dinyatakan sebagai desimal ialah ...',c,f'{tens}/10 = {tens*10}/100. Tambahkan {ones}/100 sehingga menjadi {c}/100 = {D(c)}.','E10',True)
for a,b in [(26,7),(43,8),(61,9)]:
 vals=[a,a+9,a+3,a+12];add('sedang',f'Urutkan {"; ".join(D(x)for x in vals)} dari kecil. Bilangan kedua ialah ...',D(a+3),[D(a),D(a+9),D(a+12)],f'Banyak perseratusnya berurutan {a}, {a+3}, {a+9}, {a+12}.','M1')
 num('sedang',f'Pada kesetaraan □/100 = {D(a)}, bilangan dalam kotak ialah ...',a,f'{D(a)} berarti {a} perseratus, sehingga pembilangnya {a}.','M2')
 num('sedang',f'Pita 1 m dipotong sepanjang {D(a)} m. Berapa meter sisanya?',100-a,f'Satu meter sama dengan 100/100 m. Sisa {100-a}/100 m = {D(100-a)} m.','M3',True)
 num('sedang',f'{a} petak merah dan {b} petak biru tidak saling menumpuk pada kisi 100 petak. Bagian berwarna dalam desimal ialah ...',a+b,f'Jumlah petak berwarna {a}+{b}={a+b}; bagi 100 menjadi {D(a+b)}.','M4',True)
 num('sedang',f'Dua tanda pada pita berada di {D(a)} m dan {D(a+b)} m. Jarak antartanda ialah ... meter.',b,f'Selisihnya {a+b}−{a}={b} perseratus meter, yaitu {D(b)} m.','M5',True)
 vals=[a+1,a,a+b,a-1];add('sedang',f'Manakah bilangan yang lebih besar dari {D(a)} tetapi lebih kecil dari {D(a+b)}?',D(a+1),[D(a),D(a+b),D(a-1)],f'{a+1} lebih besar dari {a} dan lebih kecil dari {a+b}; kedua batas tidak termasuk.','M6')
 num('sedang',f'Rina menulis {b}/10 = □/100. Agar senilai, pembilang dalam kotak ialah ...',b*10,f'Penyebut dikalikan 10, sehingga pembilang juga dikalikan 10: {b}×10={b*10}.','M7')
 num('sedang',f'Pada pita, 1 meter penuh ditambah {a}/100 meter dinyatakan sebagai ... meter.',100+a,f'Satu penuh ditambah {a} perseratus ditulis {D(100+a)} m.','M8',True)
 add('sedang',f'Panjang {D(b*10)} m dibandingkan {D(b*10-1)} m. Pernyataan yang benar ialah ...',f'{D(b*10)} m lebih panjang',[f'{D(b*10-1)} m lebih panjang','keduanya sama panjang','panjang tidak dapat dibandingkan'],f'Bandingkan perseratusnya: {b*10} lebih besar daripada {b*10-1}. Nol terakhir tidak mengurangi nilai.','M9')
 num('sedang',f'Kisi 100 petak memiliki {a} petak kosong. Bagian yang sudah diisi dalam desimal ialah ...',100-a,f'Petak terisi 100−{a}={100-a}, sehingga bagiannya {D(100-a)}.','M10',True)
for z in [0,1]:
 lo=21+z*12;hi=lo+9;sol=[n for n in range(101)if lo<n<hi];assert len(sol)==8
 num('sulit',f'Hanya bilangan dengan tepat dua angka di belakang koma yang dihitung, tiap nilai satu kali. Ada berapa nilai lebih dari {D(lo)} dan kurang dari {D(hi)}?',len(sol),f'Perseratusnya {lo+1} sampai {hi-1}. Banyaknya {hi-1}−{lo+1}+1=8.','H1')
 total=76+z*8;difference=12+z*2;vals=[(a,b)for a in range(101)for b in range(a+1,101)if a+b==total and b-a==difference];assert len(vals)==1;a,b=vals[0]
 num('sulit',f'Dua pita panjangnya berjumlah {D(total)} m. Pita kedua lebih panjang {D(difference)} m. Berapa meter pita pertama?',a,f'Dua kali pita pertama bernilai {total}−{difference}={2*a} perseratus. Panjang pertama {a}/100 m.','H2',True)
 digits='1234'if z==0 else'2457';ps=[(int(p[0])*10+int(p[1]),int(p[2])*10+int(p[3]))for p in permutations(digits)];v=max(a+b for a,b in ps)
 num('sulit',f'Kartu {", ".join(digits)} dipakai sekali untuk mengisi 0,□□ + 0,□□. Jumlah terbesar ialah ...',v,f'Tempat persepuluhan diisi dua digit terbesar; perseratusan memakai dua sisanya. Jumlah maksimum {D(v)}.','H3',True)
 vals=[abs(a-b)for a,b in ps];v=min(vals);best=next((a,b)for a,b in ps if abs(a-b)==v);summary=[]
 for ta,tb in combinations(sorted(map(int,digits)),2):
  remaining=[d for d in map(int,digits)if d not in[ta,tb]];summary.append(f'{ta} dan {tb}: {D(10*(tb-ta)-abs(remaining[0]-remaining[1]))}')
 num('sulit',f'Kartu {", ".join(digits)} dipakai sekali untuk dua bilangan 0,□□. Selisih terkecil kedua bilangan ialah ...',v,'Untuk tiap pasangan digit persepuluhan, atur dua digit sisa agar selisih mengecil. Selisih minimum menurut pilihan persepuluhan: '+'; '.join(summary)+f'. Minimum dicapai misalnya oleh {D(best[0])} dan {D(best[1])}, selisih {D(v)}.','H4',True)
 a=7+z;vals=[n for n in range(10,100)if sum(map(int,str(n)))==a and n%10%2==0];v=len(vals)
 num('sulit',f'Bilangan 0,ab memiliki digit persepuluhan a bukan nol, digit perseratusan b genap, dan a+b={a}. Ada berapa nilai berbeda?',v,'Pasangan digit sah menghasilkan '+'; '.join(D(n)for n in vals)+f'. Ada {v} nilai.','H5')
 vals=[n for n in range(100)if 10*(3+z)<n<10*(5+z) and n%10< n//10];v=len(vals)
 num('sulit',f'Suatu nilai 0,ab berada di antara 0,{3+z}0 dan 0,{5+z}0, tidak termasuk batas. Digit b lebih kecil daripada a. Berapa nilai yang mungkin?',v,'Nilai yang memenuhi semua batas ialah '+'; '.join(D(n)for n in vals)+f'. Jumlahnya {v}.','H6')
 total=36+3*z;plans=[(a,b,c)for a in range(5,21)for b in range(a+1,21)for c in range(b+1,21)if a+b+c==total];v=len(plans);counts={a:sum(t[0]==a for t in plans)for a in sorted({t[0]for t in plans})}
 num('sulit',f'Tiga pita berbeda panjangnya. Masing-masing antara 0,05 m dan 0,20 m, termasuk batas, dengan tepat dua angka di belakang koma. Jumlahnya {D(total)} m. Jika urutan tiga pita tidak dibedakan, ada berapa pilihan panjang?',v,'Urutkan pita dari pendek ke panjang dalam cm. Untuk panjang terkecil '+ '; '.join(f'{a} cm ada {count} pasangan lanjutan'for a,count in counts.items())+f'. Jumlahnya {v}. Urutan tetap mencegah satu pilihan dihitung berulang.','H7')
 target=70+15*z;plans=[(a,b)for a in range(1,11)for b in range(1,7)if 10*a+15*b==target];v=len(plans)
 num('sulit',f'Kisi 100 petak diwarnai memakai blok merah 10 petak dan blok biru 15 petak. Blok tidak bertumpuk dan kedua warna dipakai sedikitnya satu blok. Agar bagian berwarna {D(target)}, ada berapa pasangan banyak blok merah dan biru?',v,'Pasangan (merah,biru) yang memenuhi ialah '+', '.join(str(t)for t in plans)+f'. Semua menutup {target} petak.','H8')
 a=44+z*4;b=38+z*3;overlap=12+z;v=a+b-overlap
 num('sulit',f'Dari 100 petak, {a} terkena warna merah dan {b} biru. Ada {overlap} petak terkena keduanya. Bagian yang terkena sedikitnya satu warna ialah ...',v,f'Petak ganda dihitung sekali: {a}+{b}−{overlap}={v}. Bagian berwarna {D(v)}.','H9',True)
 target=115 if z==0 else 110;plans=[(a,b)for a in range(1,5)for b in range(1,6)if 25*a+20*b==target];assert len(plans)==1;a,b=plans[0]
 num('sulit',f'Dua pita masing-masing 1 m. Pita A dibagi 4 bagian sama, pita B dibagi 5 bagian sama. Sejumlah bagian utuh dari keduanya dipakai hingga panjang total {D(target)} m. Sedikitnya satu bagian dari tiap pita dipakai. Berapa bagian dari A yang dipakai?',a,f'Satu bagian A 25 cm dan B 20 cm. Hanya {a} bagian A serta {b} bagian B memberi {25*a}+{20*b}={target} cm dalam batas bahan yang tersedia.','H10')
 lo=34+z*10;hi=lo+10;v=len([n for n in range(101)if lo<=n<=hi and n%2==0])
 num('sulit',f'Nilai berkisi perseratus dari {D(lo)} sampai {D(hi)}, termasuk kedua ujung, dipilih jika digit terakhirnya genap. Ada berapa pilihan?',v,'Periksa perseratus berurutan pada rentang termasuk dua batas. Nilai dengan digit terakhir genap berjumlah '+str(v)+'.','H11')
 first_gap=10 if z==0 else 5;second_gap=20 if z==0 else 15;vals=[a for a in range(1,101)if a+(a+first_gap)+(a+first_gap+second_gap)==100];assert len(vals)==1;v=vals[0]
 num('sulit',f'Pita 1 m dipotong tiga. Bagian kedua lebih panjang {D(first_gap)} m dari pertama, dan ketiga lebih panjang {D(second_gap)} m dari kedua. Panjang bagian pertama ialah ... meter.',v,f'Jika tiga bagian disamakan dengan bagian pertama, kelebihan seluruhnya {2*first_gap+second_gap} cm. Sisa {100-2*first_gap-second_gap} cm adalah tiga bagian pertama, jadi masing-masing {v} cm.','H12',True)
 total=13+z*2;vals=[(a,b)for a in range(1,total)for b in range(a+1,total)if a+b==total];v=len(vals)
 num('sulit',f'Dua nilai positif berbentuk 0,□□ berbeda dan berjumlah {D(total)}. Pasangan terbalik dihitung sama. Ada berapa pasangan?',v,'Dalam perseratus, pilih bilangan pertama yang lebih kecil dari kedua dan jumlahnya '+str(total)+'. Pasangan sah berjumlah '+str(v)+'.','H13')
 digits='025'if z==0 else'037';vals=sorted({int(p[0])*10+int(p[1])for p in permutations(digits,2)});target=40 if z==0 else 60;v=min((x for x in vals if x>target and x%10!=0),default=None);assert v is not None
 num('sulit',f'Dua dari kartu {", ".join(digits)} dipakai sekali untuk mengisi 0,□□. Nilai harus melebihi {D(target)}, digit perseratusannya tidak nol, dan sekecil mungkin. Nilainya ...',v,'Nilai di atas batas dengan digit perseratusan tidak nol adalah '+'; '.join(D(x)for x in vals if x>target and x%10!=0)+f'. Yang terkecil {D(v)}.','H14',True)
 delta=27 if z==0 else 45;solutions=[n for n in range(10,100)if n//10+n%10==9 and (n%10*10+n//10)-n==delta];assert len(solutions)==1;v=solutions[0]
 num('sulit',f'Dua digit di belakang koma pada 0,ab berjumlah 9 dan a bukan nol. Saat kedua digit ditukar, nilai bertambah {D(delta)}. Nilai semula ialah ...',v,f'Tukar digit berarti menukar persepuluhan dan perseratusan. Pasangan digit berjumlah 9 diperiksa: 1–8, 2–7, 3–6, 4–5. Hanya {v//10} dan {v%10} yang memberi kenaikan {delta} perseratus, sehingga nilai awal {D(v)}.','H15',True)
 ab=70+10*z;bc=90+10*z;ac=80+10*z;vals=[b for b in range(1,101)if (ab-b)+(bc-b)==ac];assert len(vals)==1;v=vals[0]
 num('sulit',f'Panjang pita A dan B berjumlah {D(ab)} m; B dan C berjumlah {D(bc)} m; A dan C berjumlah {D(ac)} m. Panjang B ialah ... meter.',v,f'Jumlah dua catatan pertama adalah A+C+dua B. Kurangi A+C: {ab}+{bc}−{ac}={2*v} cm, yaitu dua B. Jadi B {v} cm.','H16',True)
 target=145 if z==0 else 120;plans=[(a,b)for a in range(1,10)for b in range(1,10)if a*25+b*20==target];v=min(a+b for a,b in plans);best=[t for t in plans if sum(t)==v]
 num('sulit',f'Gelas A berisi 0,25 liter dan gelas B 0,20 liter setiap kali penuh. Keduanya harus dipakai sedikitnya sekali. Untuk menuang tepat {D(target)} liter, paling sedikit berapa kali menuang gelas penuh?',v,'Pasangan banyak tuang (A,B) yang sah ialah '+', '.join(str(t)for t in plans)+f'. Jumlah tuang terkecil {v}, dicapai pada {best[0]}.','H17')
 a=25+z*10;b=20+z*5;threshold=70+z*10;vals=[n for n in range(10)if a+n*b>=threshold];v=min(vals)
 num('sulit',f'Rani sudah mempunyai pita {D(a)} m. Ia menambah potongan masing-masing {D(b)} m. Paling sedikit berapa potongan tambahan agar total sedikitnya {D(threshold)} m?',v,f'Dalam perseratus, cari n terkecil dengan {a}+n×{b} sedikitnya {threshold}. Nilai terkecil yang memenuhi ialah {v}.','H18')
 step_a=4 if z==0 else 5;step_b=6 if z==0 else 8;shared=[n for n in range(1,101)if n%step_a==0 and n%step_b==0];v=len(shared)
 num('sulit',f'Pada garis 0 sampai 1, titik merah dibuat tiap {D(step_a)} dan biru tiap {D(step_b)}, mulai dari 0. Selain 0, ada berapa titik yang mendapat kedua warna sampai 1?',v,'Dalam perseratus, cari kelipatan bersama '+str(step_a)+' dan '+str(step_b)+': '+'; '.join(D(n)for n in shared)+f'. Ada {v} titik.','H19')
 a=17+z*2;gap=6+z;total=3*a+gap;b=a+gap
 num('sulit',f'Dua pita pendek sama panjang. Satu pita lain {D(gap)} m lebih panjang daripada satu pita pendek. Ketiga pita berjumlah {D(total)} m. Panjang pita yang lebih panjang ialah ... meter.',b,f'Kurangi kelebihan {gap} cm dari jumlah {total} cm. Sisanya {3*a} cm setara tiga pita pendek, masing-masing {a} cm. Pita panjang {a}+{gap}={b} cm.','H20',True)
assert len(ITEMS)==100
from diagrams import grid
for item in ITEMS:
 if item['source']['design']=='E4':
  n=int(item['answer']);path=grid(10,10,n);name=path.name;item['new_images']={name:path};item['prompt']='[GAMBAR: '+name+']\nKisi memiliki 100 petak sama luas. Berapa perseratus bagian yang berwarna biru?'

if __name__=='__main__':
 from pathlib import Path
 import json
 p=export('matematika',4,ITEMS,['Desimal dibatasi persepuluhan dan perseratusan, dihubungkan dengan pecahan, kisi, garis bilangan, serta ukuran.','40 desain berbeda, tiap desain mempunyai dua atau tiga data; tidak memakai satu kalimat pembuka berulang.','40 sulit menuntut enumerasi, optimasi digit, batas rentang, gabungan data, serta penalaran ukuran menggunakan perseratus bulat.'])
 (p/'VERIFIKASI-MODEL.json').write_text(json.dumps([{'design':x['source']['design'],'prompt':x['prompt'],'correct':x['answer'],'reasoning':x['explanation']}for x in ITEMS],ensure_ascii=False,indent=2)+'\n')
