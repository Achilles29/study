"""Recorded, pre-publication edits from reading the new texts; source foundations stay frozen."""
from pathlib import Path
import json,re,hashlib
HERE=Path(__file__).resolve().parent
assert not any((HERE.parents[1]/'docs/kurikulum/kelas-06-sd/bank-soal').rglob('import-receipt.json')), 'Published grade6 packages are frozen; use a recorded revision.'
EXPL={
'02':{30:'Ubah desimal menjadi pecahan: 0,125=1/8. Maka 7/8+1/8=1, tepat satu satuan.',35:'Pengeluaran kedua menyisakan 24. Seperempat dari sisa itu ialah 25%×24=6 unit uang.',40:'Jumlah tepat 4,9 m dikurangi jumlah perkiraan 4,8 m menghasilkan selisih 0,1 m.',45:'Kurangi jumlah dengan selisih untuk memperoleh dua kali pita pendek: (1,5−0,3)/2=0,6 m.',46:'Panjang kedua pita dalam meter adalah 0,9 dan 0,6. Hasil kali bilangannya 0,9×0,6=0,54.',47:'Bandingkan kedua bilangan panjang dengan membagi: 0,9÷0,6=1,5.',48:'Bagian P terhadap seluruh panjang ialah 0,9/1,5=3/5. Ubah ke persen menjadi 60%.'},
'03':{9:'Setiap cm mewakili 250 m. Ruas Q sepanjang 4,8 cm berarti 4,8×250=1200 m.',26:'Panjang gambar 5 cm dikalikan penyebut skala 400 menjadi 2000 cm, sama dengan 20 m.',28:'Ukuran sebenarnya 20 m dan 12 m. Kelilingnya 2×(20+12)=64 m.'},
'04':{3:'Setiap bentuk ke-n memuat n² ubin. Jumlahkan 1+4+9+16+25+36+49=140 ubin.',5:'Bentuk ke-10 memuat 100 ubin dan bentuk ke-7 memuat 49. Selisihnya 51 ubin.',6:'Bentuk ke-5 sampai ke-8 berturut-turut memuat 25,36,49,64 ubin; totalnya 174.',10:'Persegi pertama membutuhkan empat korek dan 30 tambahan masing-masing tiga: 4+30×3=94.',14:'Ikuti dua putaran sesuai urutan: 2×2+3=7, lalu 2×7+3=17.',17:'Aturan baru memberi (2+3)×2=10, lalu (10+3)×2=26, kemudian (26+3)×2=58.',23:'Lima suku pertama adalah 3,7,14,18,36. Jumlahnya 3+7+14+18+36=78.',27:'Isi satu paket sembilan benda. Tujuh paket berisi 63, lalu dua benda diambil: 63−2=61.',28:'Dua paket berisi 18 benda. Agar total 25, diperlukan 25−18=7 benda lepas.',29:'Satu paket berisi sembilan benda. Enam paket memberi 6×9=54 benda.',44:'Dari baris pertama ke baris ke-12 ada 11 kenaikan. Banyak kursinya 8+11×2=30.'},
'06':{6:'Volume penuh diperoleh dari panjang×lebar×tinggi: 12×10×12=1440 cm³.',14:'Kalikan ketiga ukuran A, yaitu 4×6×10. Volumenya 240 cm³.',20:'Jumlahkan banyak kubus tiap lapis: 1²+2²+3²+4²=1+4+9+16=30 kubus.',27:'Balok pembungkus memakai ketiga ukuran luar, sehingga volumenya 12×10×8=960 cm³.',32:'Pada ketiga arah terdapat 12/2=6, 8/2=4 dan 6/2=3 potongan. Total 6×4×3=72.',34:'Rusuk potongan harus membagi 12,8,6 sekaligus. Pembagi bersama terbesarnya 2 cm.',40:'Kapasitas B adalah luas alas×tinggi: (25×12)×40=12000 cm³.',41:'Dari kapasitas 12000 cm³ sudah terisi 7200 cm³. Ruang kosong 12000−7200=4800 cm³.'},
'07':{2:'Dari A, koordinat pertama bertambah lima dan kedua bertambah tiga: (2+5,1+3)=(7,4).',39:'Ketiga rusuknya 6,4,3 cm. Perkaliannya memberi volume 6×4×3=72 cm³.',40:'Masing-masing ukuran muncul pada empat rusuk. Jumlah kerangka 4×(6+4+3)=52 cm.'},
'08':{26:'Jumlah kelima ukuran 50 cm. Rata-rata adalah 50/5=10 cm, bukan nilai tengah.',28:'Setelah 30 dikeluarkan, tersisa 4,5,5,6. Jumlah 20 dibagi empat data memberi 5 cm.',29:'Mengganti 30 dengan 10 membuat jumlah 4+5+5+6+10=30. Rata-ratanya 30/5=6 cm.',41:'Sedikitnya satu klub diikuti 18 dari 20 murid. Yang tidak mengikuti kedua klub ada 20−18=2.'},
'03-dasar':{4:'Harga satuan sama berarti harga total dibagi banyak buku: 18/6=3 unit uang.',5:'Empat pensil masing-masing tiga unit uang memerlukan 4×3=12 unit uang.',6:'Dua belas gelas dibagi tiga liter memberi 12/3=4 gelas untuk setiap liter.',7:'Pada skala 1:100, setiap cm gambar mewakili 100 cm. Dua cm mewakili 200 cm.',8:'Kalikan 3 cm dengan 1000 menjadi 3000 cm. Karena 100 cm=1 m, hasilnya 30 m.',15:'Laju per menit dihitung dengan membagi jumlah air oleh waktu: 6/2=3 liter/menit.',16:'Satu cm gambar mewakili 200 cm sebenarnya. Ubah satuan: 200 cm=2 m.',24:'Sisi gambar yang lebih panjang 4 cm. Ukuran sebenarnya 4×50=200 cm, yaitu 2 m.',25:'Dengan laju tetap, 10 halaman dalam 5 menit setara 10/5=2 halaman per menit.',33:'Empat bagian setara 28, sehingga satu bagian 7. Sembilan bagian B bernilai 9×7=63.',34:'Jumlah bagian 3+5=8. Q mempunyai lima bagian, jadi 5/8×64=40.',35:'Satu bagian setara 81/9=9. A=36 dan B=45, sehingga tambahan pada A sebesar 9.',40:'Jarak dibagi waktu memberi laju: 15/1,5=10 km/jam.',41:'Jarak adalah laju×waktu. Dalam 2,5 jam, jaraknya 10×2,5=25 km.'},
'05-dasar':{1:'Luas kedua bagian adalah 8×5=40 dan 4×3=12 cm². Karena tidak bertumpuk, jumlahnya 52 cm².',2:'Luas awal 10×8=80 cm². Potongan 2×3=6 cm², jadi sisa 80−6=74 cm².',4:'Persegi panjang awal luasnya 7×6=42 cm². Kurangi potongan 3×2=6 cm² menjadi 36 cm².',5:'Jumlah luas 20+18 mencatat daerah bersama dua kali. Kurangi 6 sekali, menjadi 32 cm².',13:'Luas seluruh taman 16×12=192 m². Bagian tengah 12×8=96 m², sehingga sisanya 96 m².'},
'06-dasar':{1:'Volume kubus diperoleh dari rusuk pangkat tiga: 4×4×4=64 cm³.',2:'Kalikan panjang, lebar dan tinggi: 3×5×2=30 cm³. Penjumlahan ketiga ukuran bukan volume.',4:'Setiap lapisan setinggi satu cm memuat 12 cm³. Tinggi 5 cm memberi 12×5=60 cm³.',5:'Tinggi diperoleh dari volume dibagi luas alas, yaitu 96/24=4 cm.',6:'Ada tiga lapis dengan delapan kubus per lapis. Jumlah seluruhnya 3×8=24 kubus.',7:'Rusuk 2 cm berlaku pada tiga arah. Volume 2×2×2=8 cm³.',8:'Seribu mL sama dengan satu liter. Maka 750 mL=750/1000=0,75 liter.',9:'Tanpa tumpang tindih, kedua volume dijumlahkan: 20+36=56 cm³.',10:'Kapasitas memakai ukuran ruang dalam. Kubus rusuk 5 cm memuat 5×5×5=125 cm³.',11:'Setiap liter setara 1000 cm³. Maka 48 liter=48×1000=48000 cm³.',12:'Pada tiga arah terdapat 4,3,5 kubus. Kalikan banyaknya menjadi 4×3×5=60 kubus.',13:'Masing-masing dari tiga arah menjadi dua kali, sehingga volume berubah 2×2×2=8 kali.',16:'Susunan awal memuat 6×4×3=72 kubus. Sesudah delapan diambil, tersisa 64.',17:'Pada tiga arah muat 12/2=6, 6/2=3, 4/2=2 kubus. Totalnya 6×3×2=36.',19:'Tambahan volume mengisi alas 40 cm² setinggi 3 cm. Volumenya 40×3=120 cm³.',24:'Rusuk adalah bilangan yang jika dipangkatkan tiga menghasilkan 216. Karena 6×6×6=216, rusuk 6 cm.',25:'Satu balok volumenya 4×4×3=48 cm³. Dua balok tanpa bertumpuk memberi 96 cm³.',26:'Ubah 2,4 liter menjadi 2400 mL. Pembagian sama ke enam botol memberi 2400/6=400 mL.',27:'Jumlah lapis penuh adalah jumlah kubus dibagi isi setiap lapis: 45/9=5 lapis.',29:'Volume luar 8³=512 dan rongga 6³=216 cm³. Volume bahan 512−216=296 cm³.',30:'Volume pindahan dibagi luas alas memberi kenaikan: 30/15=2 cm.'},
'07-dasar':{1:'Gerak ke timur menambah komponen pertama: x=3+4=7, sedangkan y tetap 2. Titiknya (7,2).',7:'Nilai x sama, sehingga jarak vertikal adalah selisih y, yaitu 7−1=6 petak.',13:'Empat langkah masing-masing lima meter memberi jarak 4×5=20 m.',15:'Dua langkah timur mengubah x menjadi 4, satu selatan mengubah y menjadi 2. Hasil (4,2).',18:'Perubahan mendatar 4−1=3 dan tegak 2. Dari (1,1) titik akhir (4,3).',21:'Selisih koordinat memberi sisi 5 dan 3. Kelilingnya 2×(5+3)=16 satuan.',26:'Setiap tinggi menyatakan jumlah kubus dalam satu kolom penuh. Total 2+1+3=6 kubus.',27:'Tiga langkah timur dan empat utara berjumlah tujuh langkah. Panjangnya 7×2=14 m.'}}
# Explicit plausible errors, rather than automatic answer +/- one.
WRONG={
'01':{3:[60,72,108],5:[3,12,18],10:[2,4,5],16:[12,18,36],22:[8,24,36],29:[4,7,14],38:[45,47,51],44:[4,6,10]},
'02':{3:[12,24,32],10:[144000,180000,200000],14:[100,250,300],15:[200,250,400],21:[12,24,21],22:[15,21,30],33:[18,36,40],34:[20,18,24],35:[15,12,18],39:['4,4','4,9','5,2'],44:['0,6','1,2','1,5'],45:['0,3','0,9','1,2']},
'03':{33:[12,32,60],34:[8,48,56],35:[15,48,84],39:[5,8,20]},
'04':{2:[10,12,100],4:[8,10,17],14:[7,14,20],20:[40,76,84],29:[45,48,63],32:[11,17,20],33:[80,200,320],35:[4,7,10]},
'06':{4:['6','7','12']},
'03-dasar':{3:[4,10,15],4:[6,15,18],5:[7,9,15],6:[3,9,12],8:[3,300,3000],9:[5,10,25],12:[1,10,5000],15:[2,4,12],16:['0,2',20,200],19:[2,6,12],20:[6,12,24],21:[11,24,32],24:[1,20,200],25:['0,5',5,10],26:[4,10,20],31:[24,32,56],32:[24,42,72],33:[28,36,252],34:[24,32,64],35:[18,36,45],36:['0,3',30,300],37:['1,5',6,12],40:[15,20,'22,5'],41:[4,10,250],43:[7,20,45],44:[8,25,40],45:[21,28,84],48:[9,12,15],49:[16,21,36],53:[6,60,180],54:[14,16,72],57:['1,35','5,4','10,8']},
'05-dasar':{1:[28,40,64],2:[68,78,86],3:[20,24,36],4:[30,40,48],5:[26,38,44],6:[100,1000,1000000],7:[18,36,48],8:[18,32,36],9:[44,48,88],13:[48,144,288],15:[2,8,16]},
'06-dasar':{1:[12,16,48],2:[10,15,60],3:[20,200,20000],4:[17,30,120],5:[24,72,120],6:[8,11,16],7:[4,6,12],8:['0,075','7,5',750],9:[16,36,72],10:[15,25,75],11:[480,4800,480000],12:[12,20,30],16:[8,56,72],18:[2,6,27],19:[43,80,160],20:[3,6,11],22:[24,60,240],24:[36,72,108],25:[48,72,144],26:[4,40,2400],27:[9,36,54],30:['0,5',15,45]},
'07-dasar':{6:[1,6,7],7:[3,7,8],13:[4,9,25],20:[8,16,30],21:[8,15,30],22:[1,4,12],26:[3,5,9],27:[2,7,24],28:[18,27,36],30:[3,4,7]}}
changes=[]
for p in sorted(HERE.glob('*.txt')):
 if 'foundation-review'in p.name:continue
 before=p.read_text();s=before
 for a,b in {'a danya':'adanya','ca dangan':'cadangan','ba dan':'badan','Menela dani':'Meneladani','menela dani':'meneladani','1,25 makan':'1,25 m akan','padaNovember':'pada November','Novembertidak':'November tidak','Agustussemua':'Agustus semua','ruasABdibagi':'ruas AB dibagi'}.items():s=s.replace(a,b)
 # Boundaries of math symbols and units, limited to explicit tokens.
 s=re.sub(r'\b(cm|km|mm|mL|kg)(?=[a-z])',r'\1 ',s)
 s=re.sub(r'(?<=%)(?=[a-z])',' ',s)
 s=re.sub(r'\b(m)(?=daripada|per\b|akan\b)',r'\1 ',s)
 s=re.sub(r'(?<=[a-z])(?=[ABCDPQRSTXYZ](?:[=,;:.?]|[A-Z]|[a-z]))',' ',s)
 verbs='agar|ambil|atau|berbeda|berapa|berhadapan|biaya|dibagi|diambil|diberi|di|dua|juga|ke|lima|memberi|memerlukan|mengelilingi|mula|saja|sisi|sebanyak|seorang|tiga|tinggi|turun|tersisa|volume'
 s=re.sub(r'\b([ABCDPQRSTXYZabcdnxyz])(?=(?:'+verbs+r'))',r'\1 ',s)
 s=re.sub(r'(?<=[,;:])(?=[A-Za-z])',' ',s)
 s=s.replace('caraI,','cara I,').replace('CaraII','Cara II').replace('caraII','cara II')
 s=s.replace('Rasio 9:27 disederhanakan menjadi apa?','Bentuk paling sederhana dari rasio 9:27?')
 lines=s.splitlines();stem=p.stem.removeprefix('matematika-')
 if p.name.startswith('matematika-'):
  for lineno,why in EXPL.get(stem,{}).items():
   fields=lines[lineno-1].split('|');assert len(fields)==7;fields[6]=why;lines[lineno-1]='|'.join(fields)
  for lineno,wrong in WRONG.get(stem,{}).items():
   fields=lines[lineno-1].split('|');assert len(fields)==7
   match=re.match(r'^[0-9.,/]+(.*)',fields[2]);assert match
   unit=match[1];fields[3:6]=[str(v)+unit for v in wrong];assert len(set(fields[2:6]))==4
   lines[lineno-1]='|'.join(fields)
 s='\n'.join(lines)+'\n'
 if s!=before:
  p.write_text(s);changes.append({'file':p.name,'before':hashlib.sha256(before.encode()).hexdigest(),'after':hashlib.sha256(s.encode()).hexdigest(),'changed_lines':sum(a!=b for a,b in zip(before.splitlines(),s.splitlines()))})
(HERE/'EDITORIAL-CHANGES.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('Edited',len(changes),'new draft files; explanations',sum(map(len,EXPL.values())),'numerical choice sets',sum(map(len,WRONG.values())))
