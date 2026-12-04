"""Sixty explicit task designs, five parameter variants each; no published-file writes."""
from pathlib import Path
from collections import defaultdict,Counter
from itertools import permutations,combinations,product
from fractions import Fraction
import json,hashlib,math
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1];ALL=defaultdict(list)
I='informatika';K='koding-dan-kecerdasan-artifisial'
def num(x):
 if isinstance(x,Fraction):return str(x.numerator)if x.denominator==1 else str(x)
 return str(x)
def add(s,n,design,v,prompt,key,wrongs,why,oracle):
 key=num(key);wrong=[]
 for w in wrongs:
  w=num(w)
  if w!=key and w not in wrong:wrong.append(w)
 assert len(wrong)>=3,(s,n,design,v,key,wrong)
 assert len(why)>=25
 ALL[(s,n)].append({'difficulty':'sulit','prompt':prompt,'answer':key,'wrong':wrong[:3],'explanation':why,'source':{'kind':'baru','subject':s,'grade':'smp_7','material':n,'skill':design,'variant':v,'parameters':oracle}})
def distance(edges,start,end,via=None):
 nodes=sorted(set(x for a,b,c in edges for x in[a,b]));best=[]
 for length in range(0,len(nodes)-1):
  for middle in permutations([x for x in nodes if x not in[start,end]],length):
   route=[start,*middle,end]
   if via and via not in route:continue
   weights=[]
   for a,b in zip(route,route[1:]):
    matches=[w for x,y,w in edges if {a,b}=={x,y}]
    if not matches:break
    weights.append(matches[0])
   else:best.append(sum(weights))
 return min(best)
for v in range(1,6):
 a,b,c,d=2+v,4+v,3,2
 key=a+max(b,c)+d
 add(I,1,'ketergantungan-dan-waktu',v,f'Penyiapan pameran: A memeriksa data {a} menit. Sesudah A, B menata gambar {b} menit dan C menulis keterangan {c} menit boleh berjalan bersamaan dengan petugas berbeda. D menggabungkan hasil selama {d} menit setelah B dan C selesai. Jika tidak ada jeda, paling cepat seluruh pekerjaan selesai berapa menit dari awal A?',key,[a+b+c+d,max(a,b,c,d),a+c+d,a+b,key+d],f'A harus selesai dahulu. Cabang B dan C memerlukan waktu lebih lama di antara keduanya, lalu D: {a}+maks({b},{c})+{d}={key} menit.',{'kind':'dag','durations':[a,b,c,d],'depends':[[0,1],[0,2],[1,3],[2,3]]})
 cap=5+v;n=3*cap+2;key=math.ceil(n/cap)
 add(I,1,'pembagian-batch-tak-dapat-dipecah',v,f'Petugas harus memeriksa {n} kartu. Satu putaran memeriksa paling banyak {cap} kartu dan kartu tidak boleh dilewatkan. Setiap putaran memerlukan konfirmasi selesai sebelum putaran berikutnya. Berapa putaran minimum, termasuk putaran terakhir yang mungkin belum penuh?',key,[n//cap,n,cap,key+1],f'Tiga putaran menampung {3*cap} kartu dan masih tersisa dua. Karena semua kartu harus diperiksa, perlu putaran keempat.',{'kind':'batches','n':n,'capacity':cap})
 letters=['P','Q','R','S'];edges=[ [('P','R'),('Q','S')], [('P','R'),('Q','R')], [('P','Q'),('Q','R')], [('P','R'),('P','S'),('Q','S')], [('P','Q'),('P','R'),('P','S')] ][v-1];valid=[p for p in permutations(letters)if all(p.index(x)<p.index(y)for x,y in edges)]
 # Vary the visible names, preserving the dependency structure.
 names=[f'{x}{v}'for x in letters]
 mapped=[[f'{x}{v}',f'{y}{v}']for x,y in edges];rules='; '.join(f'{x} sebelum {y}'for x,y in mapped)
 add(I,1,'urutan-sah-dari-kendala',v,f'Empat pekerjaan {", ".join(names)} masing-masing dilakukan sekali dan satu per satu. Ketentuan: {rules}. Tidak ada syarat lain. Berapa urutan berbeda memenuhi seluruh ketentuan itu?',len(valid),[24,12,4,2,8,6,1],f'Periksa seluruh 24 susunan dan singkirkan yang melanggar urutan pasangan wajib. Tersisa {len(valid)} susunan yang memenuhi semua ketentuan.',{'kind':'topological','nodes':names,'edges':mapped})
 edges=[('A','B',v+1),('B','D',4),('A','C',2),('C','D',v+5),('B','C',2)];key=distance(edges,'A','D',via='B')
 add(I,1,'rute-wajib-dan-biaya',v,f'Robot pengantar wajib melewati B dari A menuju D. Jalur dua arah yang tersedia: A–B {v+1} langkah, B–D 4, A–C 2, C–D {v+5}, B–C 2. Tidak ada jalur lain. Berapa langkah paling sedikit untuk rute sah?',key,[v+1,4,v+7,key+4,2+v+5],f'Bandingkan jalur yang benar-benar melewati B. Jalur terpendek yang memenuhi syarat mempunyai {key} langkah; jarak satu ruas bukan seluruh perjalanan.',{'kind':'route','edges':edges,'start':'A','end':'D','via':'B'})
 n=11+v;devices=3;guides=2;limit=min(devices,guides);key=math.ceil(n/limit)
 add(I,1,'dua-sumber-daya-bersamaan',v,f'Ada {n} peserta uji. Tiap peserta memakai satu perangkat dan satu pendamping selama satu putaran. Tersedia 3 perangkat dan 2 pendamping; keduanya dapat dipakai lagi pada putaran berikutnya. Berapa putaran minimum untuk memberi semua peserta kesempatan?',key,[math.ceil(n/devices),n//2,n,2,key+1],f'Setiap putaran dibatasi dua pendamping meski perangkat ada tiga. Minimum adalah pembulatan ke atas {n}/2, yaitu {key}.',{'kind':'resource','n':n,'capacities':[3,2]})
 tasks=set('ABCD');groups=[set(x)for x in [['AB','BC','CD','A'],['A','B','C','D'],['ABC','C','D','AB'],['AB','BC','C','D'],['ABCD','AB','C','D']][v-1]];key=min(k for k in range(1,5)if any(set.union(*cs)==tasks for cs in combinations(groups,k)))
 described='; '.join(f'relawan {i} dapat '+','.join(sorted(g))for i,g in enumerate(groups,1))
 witness=next(c for c in combinations(range(4),key)if set.union(*(groups[i]for i in c))==tasks)
 add(I,1,'cakupan-tugas-minimal',v,f'Pada pameran, tugas A,B,C,D harus terlayani. Kemampuan: {described}. Setiap relawan terpilih boleh menangani seluruh tugas yang dikuasainya. Berapa relawan paling sedikit yang cukup?',key,[1,2,3,4,5],f'Relawan bernomor {[i+1 for i in witness]} mencakup semua tugas. Pemeriksaan kombinasi lebih kecil belum mencakup seluruh A,B,C,D, sehingga minimum {key}.',{'kind':'cover','universe':sorted(tasks),'sets':[sorted(x)for x in groups]})
 records=[(f'R{v}',1),(f'S{v}',1),(f'R{v}',0),(f'T{v}',1),(f'U{v}',0),(f'S{v}',1)];key=len({x for x,ok in records if ok})
 add(I,1,'filter-dan-identitas-unik',v,f'Daftar pendaftaran berisi pasangan ID/status: {records}. Status 1 berarti lolos syarat, 0 tidak. Laporan menghitung ID yang pernah mempunyai status 1, setiap ID paling banyak sekali. Berapa peserta yang dihitung?',key,[sum(ok for _,ok in records),len(records),2,4,5],f'ID yang pernah lolos adalah R{v}, S{v}, T{v}. Pengulangan ID tidak menambah peserta dan status 0 tidak dihitung sendiri.',{'kind':'distinct_any','records':records})
 queue=list(range(v,v+5));out=queue[2:]+queue[:2];key=out[0]
 add(I,1,'perubahan-antrean',v,f'Antrean awal bernomor {queue}, bagian kiri paling depan. Dua kali berturut-turut, orang paling depan dipindahkan ke belakang. Sesudah itu satu orang paling depan dilayani dan keluar. Nomor siapa yang dilayani?',key,[queue[0],queue[1],queue[-1],out[1]],f'Dua pemindahan menghasilkan {out}. Nomor paling depan yang kemudian dilayani ialah {key}.',{'kind':'queue','initial':queue,'rotate':2})
 # Data representation: the rules for each code are given in the stem.
 count=2**(v+2)+1;bits=math.ceil(math.log2(count))
 add(I,2,'kode-tetap-dan-kapasitas',v,f'Label loker memakai kode biner dengan panjang tetap. Satu bit hanya mempunyai dua pilihan, sehingga b bit memberi 2 pangkat b kode berbeda. Sekolah memerlukan {count} label unik. Berapa bit minimum per label?',bits,[bits-1,bits+1,count,2**(bits-1)],f'{bits-1} bit memberi {2**(bits-1)} kode, belum cukup. {bits} bit memberi {2**bits}, sehingga panjang minimum {bits}.',{'kind':'bits','count':count})
 runs=[('A',v+2),('B',3),('A',v+1)];seq=''.join(x*n for x,n in runs);key=2*len(seq)-5*len(runs)
 add(I,2,'run-dibedakan-dari-frekuensi',v,f'Deret {seq} semula memakai dua bit per simbol. Kode ringkas memakai lima bit untuk setiap rentetan simbol sama yang bersebelahan; jumlah tiap rentetan di sini muat dalam kode. Rentetan A yang dipisah B tidak boleh digabung. Berapa bit yang dihemat pada deret ini?',key,[2*len(seq),5*len(runs),len(seq),2*len(seq)-10,key+1],f'Ada tiga rentetan, sehingga kode ringkas memakai 15 bit. Semula {len(seq)}×2={2*len(seq)} bit; penghematan {key} bit.',{'kind':'run_saving','sequence':seq,'literal_bits':2,'bits_per_run':5})
 x=v+4;y=v+2;value=x+y;binary=bin(value)[2:].zfill(5)
 add(I,2,'decode-proses-encode',v,f'Pada kode lima bit, nilai posisi dari kiri adalah 16,8,4,2,1. Dua masukan {bin(x)[2:].zfill(5)} dan {bin(y)[2:].zfill(5)} dibaca sebagai bilangan, lalu dijumlahkan. Kode lima bit hasilnya ialah …',binary,[bin(x*y)[2:].zfill(5),bin(abs(x-y))[2:].zfill(5),bin(value+1)[2:].zfill(5),bin(x)[2:].zfill(5)],f'Masukan bernilai {x} dan {y}; jumlah {value}. Jumlah itu direpresentasikan sebagai {binary}.',{'kind':'binarysum','left':bin(x)[2:].zfill(5),'right':bin(y)[2:].zfill(5)})
 lower=10+v;upper=lower+5;values=[lower-1,lower,lower+2,upper,upper+1];key=sum(lower<=x<upper for x in values)
 add(I,2,'batas-kategori-setengah-terbuka',v,f'Kategori M pada grafik berarti nilai mulai {lower} termasuk sampai kurang dari {upper}. Data: {values}. Berapa nilai yang masuk M jika batas dibaca tepat?',key,[3,4,5,1],f'Nilai {lower} dan {lower+2} masuk. Nilai {upper} tidak masuk karena batas atas tidak termasuk.',{'kind':'interval','values':values,'lower':lower,'upper':upper})
 grid=[[int((r*6+c+v)%5 < (v%3+1))for c in range(6)]for r in range(3)];key=sum(sum(r)for r in grid)
 add(I,2,'piksel-dan-ukuran-representasi',v,f'Gambar biner kecil direpresentasikan sebagai tiga baris {grid}. Angka 1 berarti sel gelap, 0 terang. Setiap baris tetap memuat enam sel. Berapa persen dari 18 sel yang gelap?',Fraction(key*100,18),[key,18-key,Fraction((18-key)*100,18),50],f'Ada {key} sel gelap dari 18. Persentasenya {key}/18 ×100 = {Fraction(key*100,18)} persen.',{'kind':'grid_percent','grid':grid})
 groups=[('K',v+2),('L',4),('M',3)];pos=v+5;expanded=''.join(a*n for a,n in groups);key=expanded[pos-1]
 add(I,2,'posisi-dari-kode-rentetan',v,f'Simpanan ringkas menyebut K diulang {v+2} kali, L empat kali, M tiga kali. Deret dipulihkan berurutan dan posisi pertama bernomor 1. Simbol pada posisi {pos} ialah …',key,['K','L','M','belum ada simbol'],f'K mengisi posisi 1–{v+2}, L posisi {v+3}–{v+6}, dan M sesudahnya. Posisi {pos} berada pada L.',{'kind':'expand','groups':groups,'position':pos})
 vals=[v+2,v+4,v+6];missing=v+8;total=sum(vals)+missing
 add(I,2,'pemeriksaan-jumlah-dan-data-hilang',v,f'Empat data disimpan dengan jumlah pemeriksa {total}. Tiga yang terbaca adalah {vals}; satu nilai belum terbaca. Jika jumlah pemeriksa benar dan tidak ada perubahan lain, berapa nilai yang hilang?',missing,[total,sum(vals),missing+1,missing-1],f'Kurangi jumlah pemeriksa dengan tiga nilai yang tersedia: {total}−{sum(vals)}={missing}. Hasil bergantung asumsi data lainnya benar.',{'kind':'missing_sum','known':vals,'total':total})
 symbols=['A','B','C','A','C','B','A'][:v+2];codes={'A':'0','B':'10','C':'11'};stream=''.join(codes[x]for x in symbols);key=len(symbols)
 add(I,2,'kode-panjang-berbeda-prefix',v,f'Kode A=0, B=10, C=11 digabung tanpa spasi. Baca dari kiri: 0 menjadi A; jika bit pertama 1, baca satu bit lagi untuk B atau C. Berapa simbol di dalam {stream}?',key,[len(stream),key+1,key-1,3,2],f'Pemecahan yang sesuai ialah {" / ".join(codes[x]for x in symbols)}. Itu menghasilkan {key} simbol.',{'kind':'prefix_decode','stream':stream,'codes':codes})
 # Branches and visual state: every event order is specified; no reliance on racing scripts.
 start=4+v;threshold=7;first=start+3;key=first*2 if first>threshold else first-1
 add(I,3,'if-berurutan-memakai-nilai-baru',v,f'Nilai x mula-mula {start}. Instruksi berurutan: tambah x dengan 3; jika x lebih dari {threshold}, kalikan x dengan 2, selain itu kurangi 1. Berapa x akhir?',key,[start*2,start+3,key+1,start-1],f'Sesudah tambah, x={first}. Uji dilakukan pada nilai baru; cabang yang berlaku menghasilkan {key}.',{'kind':'program','initial':start,'ops':[['add',3],['if_gt',threshold,[['mul',2]],[['add',-1]]]]})
 limit=8+v;step=3;key=math.ceil(limit/step)
 add(I,3,'while-menguji-sebelum-putaran',v,f'Mulai x=0 dan hitung=0. Selama x kurang dari {limit}, tambahkan x sebanyak {step} lalu tambah hitung 1. Kondisi diperiksa sebelum setiap putaran. Berapa hitung ketika berhenti?',key,[limit//step,limit,key+1,key-1,step],f'Nilai x sesudah putaran ialah {list(range(step,step*(key+1),step))}. Setelah putaran ke-{key}, syarat x<{limit} tidak lagi terpenuhi.',{'kind':'while_add','limit':limit,'step':step})
 boundary=10+v
 add(I,3,'counterexample-batas-inklusif',v,f'Aturan penerimaan ialah nilai sekurang-kurangnya {boundary}. Program keliru menerima hanya jika nilai lebih dari {boundary}. Dari bilangan bulat, nilai terkecil yang menunjukkan perbedaan kedua aturan ialah …',boundary,[boundary-1,boundary+1,0,boundary+2],f'Tepat {boundary} diterima aturan sekurang-kurangnya tetapi ditolak syarat lebih dari. Nilai lebih kecil ditolak keduanya.',{'kind':'boundary','threshold':boundary})
 data=list(range(v,v+9));key=sum(x%2==0 and x>=v+3 for x in data)
 add(I,3,'gabungan-syarat-and',v,f'Daftar nilai {data}. Penghitung bertambah hanya untuk nilai genap DAN sekurang-kurangnya {v+3}. Berapa kali penghitung bertambah?',key,[sum(x%2==0 for x in data),sum(x>=v+3 for x in data),len(data),key+1,key-1],f'Nilai yang memenuhi kedua syarat adalah {[x for x in data if x%2==0 and x>=v+3]}. Hitung hasil irisan, bukan jumlah dua kelompok.',{'kind':'filter','values':data,'minimum':v+3,'even':True})
 n=v+2;key=sum(range(1,n+1))
 add(I,3,'akumulator-dengan-indeks',v,f'Program mulai total=0. Untuk i dari 1 sampai {n}, termasuk kedua batas, tambahkan i ke total. Berapa total akhir, jika tiap i dipakai sekali?',key,[n,n*n,key-n,key+1],f'Jumlahkan {list(range(1,n+1))}; hasil {key}. Banyak putaran tidak sama dengan jumlah nilai yang ditambahkan.',{'kind':'sum_range','n':n})
 n=v+3;k=2+v;key=k
 add(I,3,'selisih-loop-off-by-one',v,f'Tugas meminta total mulai 0 ditambah {k} sebanyak {n} kali. Program salah hanya mengulang {n-1} kali. Berapa selisih hasil yang benar terhadap hasil program?',key,[n,n-1,k*n,k*(n-1)],f'Hasil benar {k*n}, hasil salah {k*(n-1)}. Satu putaran yang terlewat mengurangi total sebesar {k}.',{'kind':'missed_iteration','count':n,'increment':k})
 start=v+3;after=start+4 if start<8 else start;key=after-2 if after>=8 else after
 add(I,3,'dua-if-bukan-selain-itu',v,f'Mulai x={start}. Jika x<8, tambah 4. Sesudah itu, dalam pemeriksaan terpisah, jika x>=8 kurangi 2. Setiap pemeriksaan memakai nilai saat itu. Berapa x akhir?',key,[start+4,start-2,start,key+2,key-1],f'Uji pertama memakai {start}, kemudian uji kedua memakai hasilnya {after}. Dua if terpisah dapat sama-sama dijalankan; hasil {key}.',{'kind':'program','initial':start,'ops':[['if_lt',8,[['add',4]],[]],['if_ge',8,[['add',-2]],[]]]})
 initial=v+3;threshold=6;key=max(0,threshold-initial)
 add(I,3,'loop-dengan-kondisi-awal-sudah-cukup',v,f'Mulai x={initial}, hitung=0. Program berkata: selama x<{threshold}, tambah x 1 dan hitung 1. Kondisi diuji sebelum isi. Berapa hitung akhir?',key,[0,1,2,initial,threshold],f'Ulang hanya selama x kurang dari {threshold}. Dari x={initial} diperlukan {key} penambahan; jika syarat awal sudah salah, tidak ada putaran.',{'kind':'while_initial','initial':initial,'limit':threshold})
 score=v+2;n=4;key=score+n*3
 add(I,4,'event-dan-inisialisasi',v,f'Ketika tombol mulai ditekan, blok mengatur skor={score}, lalu mengulang empat kali blok ubah skor +3. Hanya rangkaian ini yang berjalan. Berapa skor sesudah satu tekanan mulai?',key,[12,score+3,score*12,key-3],f'Atur menentukan nilai awal {score}, lalu empat penambahan memberi 12. Skor akhir {key}.',{'kind':'program','initial':0,'ops':[['set',score],['repeat',4,[['add',3]]]]})
 right=v+2;left=v;rounds=3;key=rounds*(right-left)
 add(I,4,'perpindahan-sprite-bertanda',v,f'Sprite mulai x=0. Tiga kali ia menjalankan: geser kanan {right}, lalu kiri {left}. Kanan menambah x dan kiri mengurangi x; arah layar tidak berubah. Berapa x akhir?',key,[rounds*(right+left),right-left,rounds*right,-key,0],f'Setiap putaran memberi perpindahan bersih {right-left}. Tiga putaran menghasilkan x={key}, berbeda dari panjang seluruh perjalanan.',{'kind':'program','initial':0,'ops':[['repeat',3,[['add',right],['add',-left]]]]})
 initial=v+1;key=(initial+2)*3
 add(I,4,'pesan-dengan-urutan-eksplisit',v,f'Dalam simulator blok, skor mulai {initial}. Pesan P menjalankan ubah skor +2 sampai selesai, lalu pesan Q menjalankan kalikan skor 3 sampai selesai. Tidak ada rangkaian paralel. Berapa skor akhirnya?',key,[initial*3+2,initial+5,initial*6,key+2],f'Urutan yang ditentukan memberi ({initial}+2)×3={key}. Mengalikan dahulu menghasilkan nilai berbeda.',{'kind':'program','initial':initial,'ops':[['add',2],['mul',3]]})
 n=v+2;key=4+n
 add(I,4,'atur-berbeda-dari-ubah',v,f'Rangkaian blok: atur nilai 99; atur nilai 4; ulang {n} kali ubah nilai +1. Berapa nilai akhir jika kedua atur mengganti isi variabel?',key,[99+4+n,99+n,n,4*n],f'Atur 4 mengganti 99, bukan menambahnya. Sesudah {n} penambahan satu, hasil {key}.',{'kind':'program','initial':0,'ops':[['set',99],['set',4],['repeat',n,[['add',1]]]]})
 n=v+3;key='terlihat'if n%2==0 else'tersembunyi'
 add(I,4,'toggle-dan-paritas',v,f'Sprite mula-mula terlihat. Blok balik-tampilan mengubah terlihat menjadi tersembunyi dan sebaliknya. Blok itu dijalankan {n} kali tanpa blok tampilan lain. Keadaan akhir ialah …',key,['terlihat','tersembunyi','terhapus','keduanya sekaligus'],f'Setiap dua pembalikan mengembalikan keadaan awal. {n} pembalikan memberi keadaan {key}.',{'kind':'toggle','times':n})
 values=[v,v+2,v+4];new=values.copy();new.insert(1,9);new.pop(2);key=new[2]
 add(I,4,'list-indeks-setelah-perubahan',v,f'List awal {values}; indeks dimulai dari 1. Sisipkan 9 pada indeks 2 sehingga isi berikutnya bergeser, lalu hapus isi pada indeks 3 dari list yang baru. Berapa isi indeks 3 sesudahnya?',key,[9,values[1],values[0],0],f'List sesudah sisip {values[:1]+[9]+values[1:]}; sesudah hapus menjadi {new}. Isi ketiga adalah {key}.',{'kind':'list_edit','initial':values,'insert_index':2,'insert_value':9,'delete_index':3,'read_index':3})
 n=v+1;key=n
 add(I,4,'event-reset-tiap-klik',v,f'Setiap klik tombol menjalankan atur skor=0 lalu tambah skor 1 sebanyak {n} kali. Tombol diklik tiga kali secara berurutan setelah rangkaian sebelumnya selesai. Berapa skor akhir?',key,[3*n,3,0,n+3],f'Setiap klik mereset skor, sehingga hasil klik sebelumnya tidak dijumlahkan. Klik terakhir tetap menghasilkan {n}.',{'kind':'reset_event','increment_count':n,'clicks':3})
 start=v+2;threshold=8;key='aktif'if start+3>=threshold else'nonaktif'
 add(I,4,'keadaan-tombol-dari-hasil-proses',v,f'Skor mulai {start}, lalu ditambah 3. Tombol lanjut aktif jika skor sekurang-kurangnya {threshold}; selain itu nonaktif. Tidak ada syarat lain. Keadaan akhirnya ialah …',key,['aktif','nonaktif','hilang','aktif dan nonaktif bersamaan'],f'Skor sesudah proses {start+3}. Bandingkan dengan batas {threshold}; keadaan yang sesuai ialah {key}.',{'kind':'button','initial':start,'add':3,'threshold':threshold})
 # Koding: different scenarios and goals from the Informatika packets.
 times=[2+v,3,4,2];key=times[0]+max(times[1],times[2])+times[3]
 add(K,1,'dekomposisi-proyek-cerita',v,f'Proyek cerita digital dimulai pemilihan bahan {times[0]} menit. Sesudahnya gambar 3 menit dan teks 4 menit dikerjakan dua orang bersamaan. Pemeriksaan gabungan 2 menit baru mulai setelah keduanya selesai. Berapa menit tercepat proyek selesai jika tidak ada jeda?',key,[sum(times),max(times),times[0]+3+2,key-1],f'Sesudah bahan dipilih, dua pekerjaan sejajar menunggu yang lebih lama, empat menit. Total {times[0]}+4+2={key}.',{'kind':'dag','durations':times,'depends':[[0,1],[0,2],[1,3],[2,3]]})
 tasks=[f'{x}{v}'for x in'ABC'];pairs=[[(0,2)],[(1,2)],[(0,1),(1,2)],[(0,2),(1,2)],[(0,1),(0,2)]][v-1];rules=[(tasks[a],tasks[b])for a,b in pairs];valid=[p for p in permutations(tasks)if all(p.index(a)<p.index(b)for a,b in rules)]
 add(K,1,'banyak-rencana-valid',v,f'Tiga bagian program {tasks} masing-masing ditulis sekali. Ketentuan: '+ '; '.join(f'{a} sebelum {b}'for a,b in rules)+'. Tidak ada syarat lain. Berapa susunan pekerjaan yang sah?',len(valid),[6,3,2,1,4],f'Pemeriksaan seluruh enam susunan menyisakan {len(valid)} susunan yang memenuhi seluruh urutan wajib.',{'kind':'topological','nodes':tasks,'edges':rules})
 module_names=[['AB','BC','CD','DE','AE'],['ABCDE','AB','CD','DE','AE'],['A','B','C','D','E'],['ABC','DE','AB','CD','AE'],['AB','BC','C','D','E']][v-1];sets=[set(x)for x in module_names];univ=set('ABCDE');key=min(k for k in range(1,6)if any(set.union(*cs)==univ for cs in combinations(sets,k)))
 witness=next(c for c in combinations(range(5),key)if set.union(*(sets[i]for i in c))==univ)
 add(K,1,'memilih-modul-pencakup',v,f'Paket karya memerlukan fungsi A,B,C,D,E. Lima modul masing-masing mencakup {", ".join(module_names)}. Setiap modul boleh dipilih sekali dan memberi seluruh fungsi yang disebut. Berapa modul minimum agar seluruh fungsi tercakup?',key,[1,2,3,4,5,6],f'Pilihan modul {[i+1 for i in witness]} sudah mencakup semua fungsi. Tidak ada kombinasi berukuran lebih kecil yang mencukupi; minimum {key}.',{'kind':'cover','universe':sorted(univ),'sets':[sorted(x)for x in sets]})
 n=13+v;cap=[4,3];key=math.ceil(n/min(cap))
 add(K,1,'alokasi-uji-dan-pendamping',v,f'Ada {n} anggota yang perlu uji satu sesi. Tersedia empat perangkat tetapi hanya tiga akun uji yang boleh digunakan serentak; satu peserta memerlukan satu dari masing-masing. Semua dapat dipakai ulang pada sesi berikutnya. Berapa sesi minimum?',key,[math.ceil(n/4),n//3,n,3,key+1],f'Akun membatasi tiga peserta per sesi. Pembulatan ke atas {n}/3 menghasilkan {key} sesi.',{'kind':'resource','n':n,'capacities':cap})
 edges=[('S','A',v+2),('A','T',3),('S','B',2),('B','T',v+5),('A','B',1)];key=distance(edges,'S','T')
 add(K,1,'optimasi-rute-instruksi',v,f'Robot dari S ke T memakai jalur dua arah: S–A {v+2}, A–T 3, S–B 2, B–T {v+5}, A–B 1 langkah. Berapa langkah minimum dengan memilih jalur yang benar-benar tersedia?',key,[v+5,v+7,key+1,2,3,v+2],f'Bandingkan rute melalui A, B, atau penghubung A–B. Biaya rute sah terendah adalah {key}.',{'kind':'route','edges':edges,'start':'S','end':'T'})
 costs=[[v+2,7],[4,v+3]];key=min(costs[0][0]+costs[1][1],costs[0][1]+costs[1][0])
 add(K,1,'pembagian-tugas-saling-eksklusif',v,f'Dua tugas, gambar dan teks, dibagi satu per orang kepada Ana dan Beni. Ana perlu {costs[0][0]} menit untuk gambar atau 7 untuk teks. Beni perlu 4 untuk gambar atau {costs[1][1]} untuk teks. Jika ukuran efisiensi ialah jumlah menit kerja kedua orang, berapa jumlah minimum?',key,[costs[0][0]+4,7+costs[1][1],sum(map(sum,costs)),max(costs[0][0],costs[1][1])],f'Hanya dua pembagian satu tugas per orang yang sah: {costs[0][0]}+{costs[1][1]} atau 7+4. Nilai terkecil {key}; ini jumlah kerja, bukan durasi paralel.',{'kind':'assignment','costs':costs})
 objects=2**(v+1);key=v+1
 add(K,1,'pohon-keputusan-dua-cabang',v,f'Kotak berisi tepat satu dari {objects} label. Setiap pertanyaan ya/tidak boleh membagi kemungkinan tersisa menjadi dua kelompok sama besar. Berapa pertanyaan minimum untuk menjamin satu label teridentifikasi pada keadaan terburuk?',key,[objects,objects-1,key+1,key-1],f'Setiap pertanyaan menyisakan paling banyak separuh. {objects} dibagi dua {key} kali menjadi satu kemungkinan.',{'kind':'binary_search','possibilities':objects})
 records=[('A',v),('B',v+1),('A',v+2),('C',v),('B',v+4)];key=len({x for x,_ in records})
 add(K,1,'dekomposisi-dan-unit-entitas',v,f'Log percobaan memuat pasangan ID perangkat/nomor sesi {records}. Tim ingin menghitung perangkat berbeda, bukan banyak sesi. Berapa perangkat perlu ditelusuri dalam laporan?',key,[len(records),2,4,5,6],f'ID yang berbeda hanya A,B,C. Nomor sesi tidak membuat perangkat yang sama menjadi perangkat baru.',{'kind':'unique_ids','records':records})
 outer=v+2;inner=3;key=outer*inner*2
 add(K,2,'loop-bersarang-blok-gerak',v,f'Sprite mulai x=0. Ulang {outer} kali: di dalamnya ulang tiga kali geser kanan 2. Tidak ada gerak kiri. Berapa x akhir?',key,[outer*2,inner*2,outer*inner,outer+inner+2],f'Tiap putaran luar memuat tiga gerak sepanjang dua, jadi {outer}×3×2={key}.',{'kind':'program','initial':0,'ops':[['repeat',outer,[['repeat',3,[['add',2]]]]]]})
 n=v+3;seq=[]
 for j in range(1,n+1):seq.extend(['A','B']if j%2 else['C'])
 key=len(seq)
 add(K,2,'keluaran-berbeda-per-cabang',v,f'Untuk i dari 1 sampai {n}, program menulis A lalu B jika i ganjil, dan hanya C jika i genap. Semua tulisan disambung; tiap huruf satu simbol. Berapa simbol tertulis?',key,[n,n*2,n*3,key+1,key-1],f'Ada {(n+1)//2} indeks ganjil yang masing-masing menulis dua simbol dan {n//2} genap yang menulis satu. Total {key}.',{'kind':'branch_output','n':n})
 target=10+v;x=1;count=0
 while x<target:x*=2;count+=1
 add(K,2,'perulangan-pelipatan-sampai-batas',v,f'Mulai x=1. Selama x kurang dari {target}, kalikan x dengan 2. Pemeriksaan dilakukan sebelum putaran. Berapa kali perkalian dijalankan?',count,[x,target,count+1,count-1,2],f'Urutan nilai setelah perkalian adalah {[2**k for k in range(1,count+1)]}. Sesudah {count} kali, x tidak lagi kurang dari {target}.',{'kind':'while_double','limit':target})
 lo=v+2;hi=v+6;candidates=[lo-1,lo,hi-1,hi];key=f'{lo-1} dan {lo}'
 add(K,2,'kasus-uji-dua-cabang-batas-bawah',v,f'Program menerima nilai jika x sekurang-kurangnya {lo}. Tim ingin dua nilai uji yang mengapit batas tepat: nilai bulat terakhir yang ditolak dan nilai pertama yang diterima. Pasangan yang sesuai ialah …',key,[f'{lo} dan {lo+1}',f'{lo-2} dan {lo-1}',f'{hi-1} dan {hi}',f'{lo-1} dan {lo+1}'],f'Batas diterima dimulai tepat {lo}; bilangan sebelumnya {lo-1} masih ditolak.',{'kind':'boundary_pair','threshold':lo})
 start=v+2;key=(start*2)+5
 add(K,2,'urutan-modul-yang-tidak-komutatif',v,f'Nilai mulai {start}. Modul M mengalikan dua dan modul N menambah lima. Program memanggil M sampai selesai, baru N. Berapa nilai akhirnya?',key,[(start+5)*2,start+7,start*10,key-1],f'Urutan M lalu N memberi {start}×2+5={key}; menukar urutannya menghasilkan angka berbeda.',{'kind':'program','initial':start,'ops':[['mul',2],['add',5]]})
 queue=list(range(v,v+4));queue.pop(0);queue.append(v+9);key=queue[0]
 add(K,2,'event-antrean-fifo',v,f'Antrean kejadian mula-mula {list(range(v,v+4))}, kiri diproses lebih dahulu. Satu kejadian depan diproses dan dihapus, lalu kejadian {v+9} ditambahkan paling belakang. Kejadian berikut yang diproses bernomor …',key,[v,v+9,v+3,v+2],f'Antrean baru {queue}; penambahan di belakang tidak mendahului kejadian yang sudah menunggu.',{'kind':'fifo','initial':list(range(v,v+4)),'append':v+9})
 target=12+v;step=4;count=math.ceil(target/step)
 add(K,2,'akumulator-dan-kondisi-berhenti',v,f'Total mulai 0. Setiap putaran menambah total empat. Program berhenti segera setelah total sekurang-kurangnya {target}. Berapa total pada saat berhenti?',count*step,[target,(count-1)*step,count,count*step+4],f'Kelipatan empat pertama yang mencapai {target} adalah {count*step}. Nilai sebelumnya {(count-1)*step} belum memenuhi batas.',{'kind':'first_multiple','target':target,'step':step})
 start=v+1;n=v+2;key=start+n
 add(K,2,'reset-di-luar-loop',v,f'Program mengatur skor {start} sekali sebelum loop, kemudian menambah satu sebanyak {n} kali. Teman memindahkan blok atur ke dalam setiap putaran sebelum tambah. Berapa hasil program asli?',key,[start+1,n,start*n,1],f'Pada program asli nilai awal hanya diatur sekali, sehingga {start}+{n}={key}. Pada perubahan teman, hasil akan kembali {start+1} tiap putaran.',{'kind':'program','initial':0,'ops':[['set',start],['repeat',n,[['add',1]]]]})
 records=[('A',1,v+2),('B',1,v),('A',2,v+5),('C',1,v+1)];key=v+5+v+v+1
 add(K,3,'rekor-terbaru-per-identitas',v,f'Data pasangan ID/versi/nilai adalah {records}. Untuk setiap ID pakai versi bernomor terbesar lalu jumlahkan nilainya. Berapa jumlah yang benar?',key,[sum(z for _,_,z in records),v+2+v+v+1,key+1,key-1],f'A memakai versi 2 bernilai {v+5}; B bernilai {v}; C bernilai {v+1}. Total {key}, tanpa menghitung dua versi A sekaligus.',{'kind':'latest','records':records})
 a=4+v;b=8+v;n1=2;n2=3;key=Fraction(a*n1+b*n2,n1+n2)
 add(K,3,'rata-rata-gabungan-berbobot',v,f'Dua kelompok data mempunyai rata-rata {a} untuk dua catatan dan {b} untuk tiga catatan. Seluruh catatan digabung tanpa duplikasi. Berapa rata-rata gabungannya?',key,[Fraction(a+b,2),a+b,a*n1+b*n2,Fraction(a+b,5)],f'Jumlah data kelompok pertama {a*2}, kedua {b*3}. Total dibagi lima catatan memberi {key}.',{'kind':'weighted_mean','means':[a,b],'counts':[2,3]})
 data=[v,0,None,v+4];key=Fraction(v+v+4,3)
 add(K,3,'nol-berbeda-dari-data-kosong',v,f'Data [ {v}, 0, kosong, {v+4} ]. Aturan rata-rata mengabaikan kosong tetapi tetap memasukkan angka nol. Berapa rata-rata data yang tersedia?',key,[Fraction(2*v+4,4),v+2,2*v+4,Fraction(2*v+4,2)],f'Ada tiga angka sah, termasuk nol. Jumlah {2*v+4} dibagi tiga menghasilkan {key}.',{'kind':'mean_missing','values':data})
 left=[('A',v),('B',v+1),('C',v+2)];right={'A':2,'C':3};key=v*2+(v+2)*3
 add(K,3,'gabung-data-dengan-kunci',v,f'Daftar jumlah barang {left}. Harga satuan tersedia A=2 dan C=3; harga B belum diketahui. Laporan menghitung subtotal barang yang memiliki harga saja, tanpa menebak harga B. Berapa subtotal yang dapat dihitung?',key,[sum(x for _,x in left),v*2+(v+1)*2+(v+2)*3,key+1,key-1],f'Subtotal yang didukung data adalah A {v}×2 ditambah C {v+2}×3, yaitu {key}. B tetap belum dinilai, bukan dinyatakan gratis.',{'kind':'known_price','items':left,'prices':right})
 n=10+v;yes=6+v;key=Fraction(yes*100,n)
 add(K,3,'persentase-dengan-penyebut-tepat',v,f'Dari {n} responden yang benar-benar menjawab, {yes} memilih pilihan A. Lima sasaran lain belum menjawab. Jika laporan menyebut persentase di antara responden saja, nilainya ialah …',key,[Fraction(yes*100,n+5),yes,n-yes,Fraction((n-yes)*100,n)],f'Penyebut untuk responden adalah {n}, bukan seluruh sasaran {n+5}. Persentasenya {yes}/{n}×100={key}.',{'kind':'sample_percent','yes':yes,'responded':n,'missing':5})
 lo=v+5;hi=lo+5;values=[lo-1,lo,hi-1,hi,hi+1];key=sum(lo<=x<hi for x in values)
 add(K,3,'pengelompokan-data-batas-kelas',v,f'Kelompok sedang didefinisikan {lo} sampai kurang dari {hi}. Data uji {values}. Berapa anggota kelompok sedang, jika setiap data dihitung sekali?',key,[3,4,5,1],f'Hanya {lo} dan {hi-1} memenuhi batas bawah termasuk dan batas atas tidak termasuk.',{'kind':'interval','values':values,'lower':lo,'upper':hi})
 first=20+v;second=first+5;base=first-5;key=Fraction(second,first)
 add(K,3,'grafik-terpotong-dan-rasio-data',v,f'Dua data bernilai {first} dan {second}. Grafik batang memulai sumbu pada {base}, bukan nol. Untuk membandingkan nilai data kedua terhadap pertama, berapa rasio yang benar?',key,[Fraction(second-base,first-base),Fraction(first,second),second-first,2],f'Rasio nilai asli ialah {second}/{first}={key}; panjang batang setelah sumbu dipotong bukan rasio besaran asli.',{'kind':'true_ratio','first':first,'second':second,'baseline':base})
 train=[f'G{x}'for x in range(v,v+5)];test=[f'G{x}'for x in range(v+3,v+8)];key=len(set(train)&set(test))
 add(K,3,'kebocoran-contoh-latih-dan-uji',v,f'ID gambar latihan {train}. ID gambar uji {test}. Untuk uji baru yang terpisah, ID yang muncul pada keduanya harus ditangani sebagai tumpang tindih. Ada berapa ID seperti itu?',key,[len(train),len(test),len(set(train)|set(test)),0,3],f'Irisannya {sorted(set(train)&set(test))}. Mengganti nama folder tidak menjadikan contoh yang sama sebagai data baru.',{'kind':'overlap','train':train,'test':test})
 # Four introductory AI computations, paired with twenty qualitative items.
 examples=[(0,'A'),(6,'B'),(12,'C')];point=v+1;dist=[(abs(point-x),i,label)for i,(x,label)in enumerate(examples)];chosen=min(dist);key=chosen[2]
 add(K,4,'klasifikasi-tetangga-terdekat-model',v,f'Model belajar sederhana menyimpan contoh angka 0 berlabel A, 6 berlabel B, 12 berlabel C. Masukan diberi label contoh dengan selisih angka terkecil; jika sama, pilih contoh yang disebut lebih dahulu. Apa label masukan {point}?',key,['A','B','C','tidak ada label'],f'Selisih masukan {point} terhadap contoh adalah {[abs(point-x)for x,_ in examples]}. Dengan aturan seri yang diberikan, label terpilih {key}. Ini simulasi terbatas, bukan semua cara kerja AI.',{'kind':'nearest','examples':examples,'point':point})
 correct1=8+v;total1=10+v;correct2=3;total2=5;key=Fraction((correct1+correct2)*100,total1+total2)
 add(K,4,'akurasi-gabungan-bukan-rata-rata-persen',v,f'Uji model terdiri atas {total1} gambar jenis A dengan {correct1} benar dan {total2} gambar jenis B dengan {correct2} benar. Setiap gambar dihitung sekali. Berapa persen ketepatan seluruh gambar?',key,[Fraction(Fraction(correct1*100,total1)+Fraction(correct2*100,total2),2),correct1+correct2,total1+total2,100],f'Jumlah benar {correct1+correct2} dari {total1+total2}; ketepatan gabungan {key} persen, bukan rata-rata dua persen tanpa bobot.',{'kind':'accuracy','correct':[correct1,correct2],'total':[total1,total2]})
 temp=26+v;light=3+v;key='tinjau manusia'if light<6 else('X'if temp>=30 else'Y')
 add(K,4,'keputusan-dengan-status-masukan',v,f'Pada simulasi pengenal, masukan cahaya di bawah 6 berarti data belum layak dan harus ditinjau manusia. Jika cahaya sekurang-kurangnya 6, label X dipakai untuk suhu mulai 30, selain itu Y. Cahaya={light}, suhu={temp}. Keluaran sesuai aturan ialah …',key,['X','Y','tinjau manusia','selalu kosong'],f'Periksa kelayakan cahaya dahulu, baru batas suhu jika layak. Untuk cahaya {light} dan suhu {temp}, hasil {key}.',{'kind':'sensor_rule','light':light,'temperature':temp})
 labels=['A']*(v+1)+['B']*4;key='A'if v+1>=4 else'B'
 add(K,4,'label-terbanyak-dengan-seri-jelas',v,f'Simulasi memilih label terbanyak dari contoh sekitar. Ada {v+1} contoh A dan 4 contoh B. Bila sama, aturan memilih A. Apa label hasil untuk kelompok contoh ini?',key,['A','B','A dan B sekaligus','tidak ada hasil'],f'Bandingkan jumlah A={v+1} dan B=4; aturan seri juga memilih A. Label akhir {key}; ini keputusan model yang dinyatakan, bukan kebenaran objek yang sudah dibuktikan.',{'kind':'majority','labels':labels,'tie':'A'})

if __name__=='__main__':
 digest=hashlib.sha256(Path(__file__).read_bytes()).hexdigest();flat=[]
 for (s,n),items in ALL.items():
  assert len(items)==(20 if(s,n)==(K,4)else 40),(s,n,len(items))
  for q in items:q['source'].update(authoring_file=str(Path(__file__).relative_to(ROOT)),authoring_file_sha256=digest);flat.append(q)
 (HERE/'QUANT-AUTHORING.json').write_text(json.dumps(flat,ensure_ascii=False,indent=2)+'\n')
 print('Computed questions:',len(flat),'designs:',len({(q['source']['subject'],q['source']['material'],q['source']['skill'])for q in flat}))
