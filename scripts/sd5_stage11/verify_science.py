"""Bind every exported key to its source and check selected coding and data reasoning models."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
import csv,json,hashlib,re,subprocess
from build_science import ROOT,HERE,SUBJECT,destination,merged,ALIGNMENT,EXPECTED_NEW,MASTER
from science_images import decorate
(HERE/'SCIENCE-REVIEW.json').unlink(missing_ok=True)
materials=[];loaded={};stems=[];shared=[];checks=[]
def canonical(text,names):
 return re.sub(r'\[GAMBAR:\s*([^\]]+)\s*\]',lambda m:'[GAMBAR:'+str(names.index(m[1].strip())+1)+']',text)
for n in range(1,9):
 folder=destination(SUBJECT,n);items=merged(n);decorate(n,items);loaded[n]=items
 assert items==json.loads((folder/'AUTHORING.json').read_text())
 rows=list(csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
 assert len(rows)==100 and Counter(r['kesulitan']for r in rows)=={'mudah':30,'sedang':30,'sulit':40}
 for row,it in zip(rows,items):
  assert row['mapel']==MASTER and row['kelas']=='sd_5'and row['kesulitan']==it['difficulty']
  assert not re.search(r'\b(?:pilihan|jawaban|opsi) (?:pertama|kedua|ketiga|keempat)\b',row['bahasan'],re.I)
  assert not row['soal'].startswith(('Dengarkan:','Dini bercerita:'))
  assert not re.search(r'\b(?:detik|menit|meter|hitungan)\d|\d(?:denyut|langkah|detik|menit|meter)\b',row['soal']+' '+row['bahasan'])
  names=[name for name in row['gambar'].split('|')if name]
  if'existing'in it:
   q=it['existing'];assert canonical(row['soal'],names)==q['prompt']and row['bahasan']==q['explanation']
   for letter,option in zip('abcd',q['options']):
    assert canonical(row[letter],names)==option['option_text']and int(option['is_correct'])==int(letter.upper()==row['kunci'])
   shared.append(int(q['id']))
  else:
   assert row['soal']==it['prompt']and row['bahasan']==it['explanation']
   assert row[row['kunci'].lower()]==it['answer']
   assert {row[k]for k in'abcd'if k.upper()!=row['kunci']}==set(it['wrong'])
  stems.append(row['soal'])
 audit=json.loads(subprocess.run(['python3',str(ROOT/'scripts/audit_bank_material.py'),str(folder/'impor.csv'),'--mapel',MASTER,'--kelas','sd_5'],capture_output=True,text=True,check=True).stdout)
 review=json.loads((folder/'review.json').read_text());digest=hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest()
 assert digest==review['sha256_csv']
 for name,digest_image in review['sha256_images'].items():assert hashlib.sha256((folder/'gambar'/name).read_bytes()).hexdigest()==digest_image
 new=sum('existing'not in q for q in items);assert new==EXPECTED_NEW[n]
 materials.append({'number':n,'folder':str(folder.relative_to(ROOT)),'questions':100,'new':new,'shared':100-new,'alignment':ALIGNMENT[n],'csv_sha256':digest,'structure':audit})
assert len(stems)==len(set(stems))==800 and len(shared)==len(set(shared))==307
assert sum(EXPECTED_NEW.values())==493
from itertools import product
from statistics import mean
models=[]
def model(name,actual,expected):
 assert actual==expected,(name,actual,expected)
 models.append({'name':name,'result':json.loads(json.dumps(actual,default=lambda v:str(v))),'status':'passed'})
def bind(n,case,offset,answer,reason):
 pool=[q for q in loaded[n]if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case]
 answer=re.sub(r'(?<=[A-Za-z])(?=\d)|(?<=\d)(?=[A-Za-z])|(?<=\d)(?=°C)',' ',answer)
 q=pool[offset-1];assert q['answer']==answer,(n,case,offset,q['answer'],answer)
 checks.append({'material':n,'case':case,'offset':offset,'question_sha256':hashlib.sha256(q['prompt'].encode()).hexdigest(),'expected_answer':answer,'reason':reason,'status':'passed'})
A={
1:[('P 8,5 cm; Q 8,2 cm','Hitung selisih ujung, bukan bacaan akhir.'),('25 °C','Bacaan27 terlalu tinggi2 menurut dua acuan.'),('belum, rentang kemungkinan keduanya bertumpang tindih','P10,5 dan Q10,3 memberi urutan berlawanan dengan batas atas.'),('40 detik','Mean40,42,38 adalah40 untuk20 tetes.'),('suhu dan aliran udara juga berbeda','Tiga faktor berubah, belum khusus penutup.'),('lima daun A berasal dari satu tanaman saja','Unit daun dan tanaman dibedakan.'),('Y membedakan langkah bacaan lebih kecil','Resolusi bukan jaminan akurasi.'),('15 mL','Volume terpindah63−48 dengan semua kondisi batu dipenuhi.')],
2:[('darah yang diedarkan','Oksigen dipindahkan dari paru-paru menuju jaringan oleh peredaran.'),('naik sesudah kegiatan lalu turun saat istirahat, belum kembali ke nilai awal','80<92<116; urutan waktu80,116,92.'),('18 dan 24 napas per menit','Ubah9 dan12 per30detik menjadi18 dan24 permenit.'),('penarik bekerja dengan menarik, bukan mendorong batang dari posisi semula','Dua tarikan berlawanan mewakili dua arah gerak.'),('penguraian lebih lanjut dan penyerapan masih berlangsung sesudah mulut','Pengunyahan tidak sama dengan selesainya penguraian serta penyerapan.'),('perubahan ruang membantu udara masuk melalui jalur terbuka','Model hanya menyoroti mekanisme ventilasi, bukan semua pertukaran gas.'),('tempatkan jantung sebagai pemompa dan tampilkan jalur pertukaran gas','Jantung bukan pembuat oksigen; jalur keluarCO2 perlu diwakili.'),('belum, waktu, gangguan dan peserta juga berbeda','Perbandingan tidak memisahkan tidur dari variabel lain.')],
3:[('ular','Ada dua panah masuk dari katak dan kelinci.'),('Q, 8 tanaman per m²','Normalisasi50/10 dan40/5.'),('jumlah teramati berbeda antara lokasi kering dan lembap yang diperiksa','Sampel mendukung perbedaan setempat, bukan sebab tunggal atau sensus.'),('belum, keterlihatan dan cakupan pengamatan dapat berbeda','Jumlah terlihat belum sama dengan semua individu, terutama beda kekeruhan.'),('15','Makanan30 dibagi kebutuhan2, batas hanya untuk sumber itu.'),('wadah dan semua bahan yang masih berada di dalam','Batas sistem menimbang semua isi, bukan hanya daun utuh.'),('kunjungan teramati pada selang itu','Kunjungan bukan otomatis individu unik atau penyerbukan berhasil.'),('tidak, masih ada A–D–C','Telusuri graf setelah satu penghubung terputus.')],
4:[('P 3 g dan Q 1 g','Massa kering akhir dikurangi awal masing-masing.'),('penerimaan cahaya','Perlakuan yang dirancang berbeda adalah tutup cahaya.'),('penghasilan oksigen melalui fotosintesis melebihi pemakaiannya dalam respirasi pada uji itu','Hasil bersih positif dapat terjadi meski respirasi tetap berlangsung.'),('cadangan biji dapat menopang pertumbuhan awal tanpa fotosintesis aktif','Pertumbuhan awal tidak menghapus syarat cahaya fotosintesis.'),('tanah padat selalu wajib sebagai satu-satunya asal seluruh bahan tubuh tanaman','Air, udara dan mineral pada hidroponik membantah klaim tanah sebagai satu-satunya asal semua bahan.'),('sebagian materi dapat didaur ulang, energi tidak berputar kembali menjadi cahaya Matahari melalui pengurai','Siklus bahan dibedakan dari aliran energi.'),('jumlah gelembung terlihat per menit','Hitungan belum memberi volume gas atau identitas lengkap gas.'),('kecukupan air berkaitan dengan hasil lebih baik pada kondisi yang dicoba','Dua taraf tidak membuktikan manfaat air tanpa batas.')],
5:[('ambil besi dengan magnet, larutkan garam, saring pasir, lalu uapkan air dari larutan','Kemagnetan, kelarutan, filtrasi dan penguapan dipakai sesuai komponen.'),('20 g','Total30 dikurangi air keluar10.'),('pengambilan permukaan dengan alat sesuai','P tetap padat tak larut dan mengapung.'),('kerikil','4mm>2mm; pasir0,5 dan garam0,3 lolos model ayakan.'),('3 g','13g ditambahkan, kapasitas10g memberi3g tak larut.'),('ada komponen warna yang dapat dipisahkan dengan metode ini','Dua bercak mendukung komponen terpisah, bukan identifikasi molekul lengkap.'),('agar air gas mengembun menjadi tetes cair','Pelarut yang diuapkan ditampung dengan pengembunan, bukan dibuat baru.'),('warna belum memberi semua sifat pemisahan yang dibutuhkan','Pemilihan metode perlu sifat pembeda yang relevan.')],
6:[('lampu→buku→mata','Sumber menerangi objek, cahaya dari objek diterima mata.'),('2','Ada dua titik pantulanA danB.'),('12 cm','Aturan model4×60/20.'),('P','P meneruskan detail jelas, Qkabur danRtidak meneruskan pada uji.'),('tinggi nada','Frekuensi berkaitan dengan tinggi nada, bukan otomatis keras.'),('B','Bacaan22 paling rendah dibanding28 dan40 pada kondisi sebanding.'),('68 m','Lintasan pergi–pulang=340×0,2.'),('getaran dapat diteruskan melalui bahan padat','Benang menjadi jalur mekanis, sambil jalur udara tetap perlu dibedakan.')],
7:[('sambungan kabel dan kontak sakelar pada jalur model','Sumber dan beban sudah lolos uji; jalur masih perlu diperiksa.'),('B saja','UdanBtertutup, Aterbuka.'),('P dapat menghantarkan cukup arus untuk indikator pada uji itu','Indikator menyala mendukung kelancaran jalur pada kondisi itu, bukan semua sifat bahan.'),('N','KutubX menolakN sehingga sejenis.'),('pengaruh magnet dapat bekerja melalui kedua lembar pada susunan itu','Tarikan teramati tanpa sentuhan melalui bahan yang disebut.'),('ya,10+8+6=24','Semua keluaran sesuai masukan pada batas tanpa simpanan berubah.'),('A','Btakcukupcahaya,Cmemenuhi tapi masukan lebih besarA.'),('sumber dan kondisi lain ikut berbeda','Banyak lilitan tidak dipisahkan dari sumber dan kondisi uji.')],
8:[('keduanya 1,2 cm','Kedua volume dibagi luas memberi tinggi sama.'),('hari 1 dan 2 sama-sama 6 °C','Selisih30−24 dan31−25 sama6, bukan menilai suhu akhir saja.'),('keduanya berjumlah 10 sesuai masukan','2+7+1=10 dan7+2+1=10.'),('menuju C melalui jalur resmi bersama pendamping sesuai arahan petugas','Tidak melintasi genangan atau penutupan demi rute pendek.'),('yang berubah menjadi gas terutama air, garam tertinggal pada kondisi itu','Penguapan air dibedakan dari perpindahan tetes larutan.'),('25 unit','40+3×5−3×10.'),('keadaan saluran juga berbeda','Dua faktor berubah, perlu pembanding untuk memisahkan.'),('tidak, peluang 70 persen bukan kepastian setiap lokasi selalu hujan','Prakiraan mengacu kejadian pada wilayah dan periode, bukan janji hasil tunggal.')]
}
for n,cases in A.items():
 for case,(answer,reason)in enumerate(cases,1):bind(n,case,1,answer,reason)
# Independent numeric recomputation uses exact rational arithmetic.
p=F('11.7')-F('3.2');q=F('13.2')-F('5.0')
model('ruler-lengths',[str(p),str(q),str(p-q)],['17/2','41/5','3/10'])
bind(1,1,2,'P lebih panjang 0,3 cm','Selisih dua panjang hasil koreksi titik awal.');bind(1,1,4,'9,5 cm','Titikawal1 ditambah panjang8,5.')
model('thermometer-corrected',[27-2,31-2,(31-2)-(27-2)],[25,29,4]);bind(1,2,2,'tetap 4°C','Koreksi konstan sama tidak mengubah selisih.')
model('overlap-admissible-counterexample',F('10.1')<=F('10.5')<=F('10.5')and F('10.3')<=F('10.3')<=F('10.7')and F('10.5')>F('10.3'),True)
model('separated-new-intervals',F('10.4')>F('10.25'),True);bind(1,3,4,'Q lebih panjang pada seluruh kemungkinan baru','MinimumQlebihbesar maksimumP.')
model('drop-times',[mean([40,42,38]),sum([40,42,38])/60],[40,2]);bind(1,4,3,'2 detik','Total120detikuntuk60tetes.');model('displacement',63-48,15)
model('pulse-change',[116-80,116-92,92-80],[36,24,12]);bind(2,2,2,'36 per menit','Perubahan116−80.')
model('breathing-rates',[F(9*60,30),F(12*60,30),F(20*60,60)],[18,24,20]);bind(2,3,2,'lebih rendah4 napas per menit','24−20 setelah normalisasi durasi.')
model('population-density',[F(50,10),F(40,5),F(50-10,10)],[5,8,4]);bind(3,2,4,'4 tanaman per m²','40individu tersisa pada10m².')
model('sample-quadrats-mean',mean([2,2,8,8]),5);bind(3,3,2,'5','20/4 petak sama luas.')
model('resource-limits',[30//2,30-10*2,15*2+15],[15,10,45]);bind(3,5,2,'10','Sisa30−20untukBberkebutuhan1.');bind(3,5,3,'tidak, perlu45 satuan','Jumlah kebutuhanA30+B15.')
edges=[('A','B'),('B','C'),('C','D'),('A','D')]
def reachable(blocked):
 seen={'A'};todo=['A']
 while todo:
  node=todo.pop()
  for a,b in edges:
   if frozenset((a,b))in{frozenset(e)for e in blocked}:continue
   v=b if node==a else a if node==b else None
   if v and v not in seen:seen.add(v);todo.append(v)
 return 'C'in seen
model('habitat-link-loss',[reachable([('B','C')]),reachable([('B','C'),('A','D')])],[True,False]);bind(3,8,2,'tidak, jalur yang tersisa tidak menghubungkan kedua sisi','Graf terpisahAB danCD.')
model('plant-dry-matter-gain',[5-2,3-2],[3,1]);model('oxygen-production-from-net',4+2,6);bind(4,3,4,'tidak, pada model penghasilannya6 satuan','Produksi−respirasi=bersih;6−2=4.')
model('bubbles-not-monotonic',[12<18,18<17],[True,False])
model('salt-solution-mass',[30-10,27-10,3+17],[20,17,20]);bind(5,2,2,'garam3 g, air17 g','Garam tidak keluar, hanya air10g keluar.');model('concentration-before-after',[str(F(3,30)),str(F(3,20))],['1/10','3/20'])
model('dry-sieve-passing',[[k for k,v in{'kerikil':F(4),'pasir':F('.5'),'garam':F('.3')}.items()if v<F(pore)]for pore in['2','.4']],[['pasir','garam'],['garam']]);bind(5,4,4,'garam saja','Hanya0,3mmlebihkecil0,4mm.')
model('solubility-capacity',[13-min(13,10),min(13,10),13-min(13,15)],[3,10,0]);bind(5,5,2,'10 g','Larutan memuat10gterlarut,3gpadatan ditahan.');bind(5,5,5,'3 g','Kapasitasakhir10gdan total13g.')
model('shadow-height',[F(4*60,20),F(4*60,30),F(2*60,20)],[12,8,6]);bind(6,3,2,'8 cm','Aturan model dengan posisi30.');bind(6,3,4,'6 cm','Tinggibenda2danjarak20.')
model('linear-sound-attenuation',[40-28,40-22],[12,18]);bind(6,6,2,'18','Satuan simulasi linear, bukan skala desibel.')
model('echo-distance',[F(340)*F('.2'),F(340)*F('.2')/2,F(340)*F('.4')/2],[68,34,68]);bind(6,7,2,'34 m','Setengah total68.');bind(6,7,4,'dua kali jarak awal','Waktu dua kali pada kecepatan sama.')
model('parallel-circuit-table',[[u,a,b,bool(u and a),bool(u and b)]for u,a,b in product([0,1],repeat=3)],[[0,0,0,False,False],[0,0,1,False,False],[0,1,0,False,False],[0,1,1,False,False],[1,0,0,False,False],[1,0,1,False,True],[1,1,0,True,False],[1,1,1,True,True]])
bind(7,2,2,'kedua lampu padam','UtamaUterbuka memutusdua cabang.');bind(7,2,3,'B tetap dapat menyala','CabangBtetaplintasanmandiri.');bind(7,4,2,'S','UjunglawandariN.');bind(7,4,4,'tarik-menarik','NberhadapanS.')
model('energy-accounting',10+8+6,24);bind(7,6,2,'8 satuan','Tujuan gerak memakai keluaran8.');model('lamp-model-heat',8-5,3);bind(7,7,2,'3 satuan','Masukan8−cahaya5, panas satu-satunya lain.')
lamps={'A':(10,6),'B':(8,5),'C':(12,8)}
for need,expected in[(6,'A'),(5,'B')]:model('least-input-for-light-'+str(need),min((k for k,(energy,light)in lamps.items()if light>=need),key=lambda k:lamps[k][0]),expected)
bind(7,7,3,'B','Semua memenuhi5danBmasukan8terendah.')
model('rainfall-height',[F(120,100),F(240,200)],[F('1.2'),F('1.2')]);bind(8,1,2,'12 mm','1,2cmdikalikan10.')
model('day-temperature-change',[30-24,31-25,29-24],[6,6,5]);model('tray-water-balances',[2+7+1,7+2+1],[10,10])
model('water-reserves',[40+3*5-3*10,40+2*5-3*10],[25,20]);bind(8,6,3,'20 unit','Satumasukan5hilang, 25−5.')
# Every newly authored quantitative foundation has a separate check where a numerical key is specified.
def basic(n,index,answer,reason):
 q=[q for q in loaded[n]if'existing'not in q and q['difficulty']!='sulit'][index-1]
 answer=re.sub(r'(?<=[A-Za-z])(?=\d)|(?<=\d)(?=[A-Za-z])|(?<=\d)(?=°C)',' ',answer)
 assert q['answer']==answer,(n,index,q['answer'],answer)
 checks.append({'material':n,'case':0,'basic_index':index,'question_sha256':hashlib.sha256(q['prompt'].encode()).hexdigest(),'expected_answer':answer,'reason':reason,'status':'passed'})
# Position in authored foundations, after easy/medium sorting, is checked against its stem as well.
basic(2,21,'sama-sama24 napas per menit','12/30setara24/60.');basic(2,22,'naik24 per menit pada pengamatan itu','100−76=24.')
basic(4,31,'P bertambah5 cm, Q3 cm','8−3dan8−5.');basic(4,37,'4 satuan','7−3.');basic(4,46,'tambahan2 g bahan kering menurut metode itu','6−4=2.')
basic(6,36,'Q,30 getaran per detik','200/10dan300/10.');basic(6,39,'A, turun12 dibanding9','30−18dan30−21.');basic(6,41,'30 m','300×0,1lintasantotal.');basic(6,42,'20 m','40/2satuarah.');basic(6,50,'ya,6+3+1=10','Neracacahaya10.')
# Text hygiene, source integrity, duplicates and attached image hashes.
for n in range(1,9):
 for q in loaded[n]:
  text=q['existing']['prompt']+' '+q['existing']['explanation']if'existing'in q else q['prompt']+' '+q['explanation']
  assert not re.search(r'P ada|\u200b|Dengarkan:|Dini bercerita:',text)
assert {(c['material'],c['case'])for c in checks if c['case']>0}==set(product(range(1,9),repeat=2))
keys=Counter();media=[];refs=0
for n in range(1,9):
 folder=destination(SUBJECT,n);review=json.loads((folder/'review.json').read_text());media.extend(review['sha256_images'].values());refs+=len(review['sha256_images'])
 keys.update(r['kunci']for r in csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
assert len(set(media))==12 and refs==14
old=json.loads((__import__('build_science').BACKUP/'before-grade5.json').read_text())['questions']
assert not set(shared)&{int(q['id'])for q in old}
assert not {re.sub(r'\s+',' ',x).strip()for x in stems}&{re.sub(r'\s+',' ',q['prompt']).strip()for q in old}
report={'date':'2026-11-22','status':'passed','scope':'Pengayaan Sains Olimpiade IPA kelas 5, delapan materi','questions_bound_to_sources':800,'new_items':493,'shared_foundations_unchanged':307,'new_hard_cases':64,'materials':materials,'targeted_checks':checks,'independent_models':models,'key_distribution':dict(keys),'media':{'distinct_images':12,'new_images':8,'question_references':14},'errors':[],
 'editorial_findings_fixed':['Enam belas kandidat lama dengan salah ketik P ada pada soal atau pembahasan dikeluarkan dan diganti baru, tanpa mengubah butir bersama.','Unit fotosintesis serta cahaya/bunyi seluruhnya baru; dasar sistem organ dibatasi23 butir agar tidak didominasi pengenalan indra.','Satu dasar awan yang promptnya sudah ada pada bank kelas5 dikeluarkan dan diganti butir tentang alat ukur cuaca.','Spasi kata, angka dan satuan diperbaiki; pengecoh yang hanya menyinggung nama atau warna tak relevan diganti kekeliruan konsep yang berkaitan.','Satuan bunyi linear simulasi dibedakan dari desibel; lintasan gema pergi-pulang dibedakan dari jarak dinding.','Batas sistem massa/energi, kapasitas larut rekaan, syarat batu terendam dan model bayangan diberikan eksplisit.'],
 'review_process':['Kandidat dasar ditinjau dari prompt dan kunci; seluruh bidang dipindai untuk salah ketik dan integritas, butir meragukan dikeluarkan.','Naskah baru ditelaah saat penulisan serta revisi; model hitungan dan penelusuran terarah dilakukan terpisah.','Seluruh800 butir ekspor dibanding dengan sumber dan kunci setelah pengacakan; dua belas gambar dibuka bersama konteks.'],
 'limits':['307 dasar memakai ID bersama, bukan800 butir baru.','Pengayaan aplikasi melengkapi IPAS; sumber internasional tidak dianggap penetapan jenjang kurikulum Indonesia.','Kesulitan editorial belum dikalibrasi pada peserta atau kisi-kisi olimpiade tertentu.','Data rekaan, model sederhana dan gambar memiliki batas yang disebut; angka bukan diagnosis atau petunjuk menguji diri hingga tidak nyaman.','Praktik aman, investigasi dan penilaian proses tetap diperlukan.','Integritas ekspor serta model terpilih tidak membuktikan ketiadaan mutlak semua kesalahan semantik atau bahwa semua antarmuka telah diuji.']}
(HERE/'SCIENCE-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','questions':800,'new':493,'shared':307,'targeted_checks':len(checks),'independent_models':len(models)}))
