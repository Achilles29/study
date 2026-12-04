"""Bind every exported key to its source and check selected program traces and evaluation models."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
import csv,json,hashlib,re,subprocess
from build_pradasar import ROOT,HERE,SUBJECT,destination,merged,ALIGNMENT,EXPECTED_NEW,MASTER
from pradasar_images import decorate
(HERE/'PRADASAR-REVIEW.json').unlink(missing_ok=True)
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
assert len(stems)==len(set(stems))==800 and len(shared)==len(set(shared))==99
assert sum(EXPECTED_NEW.values())==701
from itertools import permutations,combinations,product
from collections import deque
models=[]
def model(name,actual,expected):
 assert actual==expected,(name,actual,expected)
 models.append({'name':name,'result':json.loads(json.dumps(actual,default=str)),'status':'passed'})
def bind(n,case,offset,answer,reason):
 q=[q for q in loaded[n]if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case][offset-1]
 assert q['answer']==answer,(n,case,offset,q['answer'],answer)
 checks.append({'material':n,'case':case,'offset':offset,'question_sha256':hashlib.sha256(q['prompt'].encode()).hexdigest(),'expected_answer':answer,'reason':reason,'status':'passed'})
A={
1:[('P–A–B–C–D','Ketergantungan A<B<C<D, P bebas.'),('tunggu, periksa, data kurang','K1 aktif; K2 tetes; K3 belum punya informasi tetes.'),('A–D–C–E','Jalur B dilarang; D-C tersedia dan C wajib.'),('R1, R3','Saring belum, pertahankan kemunculan pertama setiap identitas.'),('B','Kapasitas 9 cukup untuk 8; seri B/C dipilih B.'),('posisi 2','N pertama pada posisi dua, pencarian berhenti di sana.'),('jumlah pengguna pada setiap pengamatan','Volume per pengguna memerlukan pembagi pada setiap periode.'),('4','Empat tak memenuhi kurang atau lebih dari empat.')],
2:[('3 bintang, 2 lingkaran','Tiga putaran total, dua panggilan fungsi.'),('1','Penanda permintaan menyimpan status, bukan hitungan tekan.'),('7','Jejak setelah dua putaran:1→4→7.'),('(2,2)','Dua gerak utara lalu timur, masing-masing dua.'),('6','Merah-bulat memberi3, biru-bulat1, merah-kotak2.'),('2 dan 2','Empat layanan dengan stok dua:dua berhasil, dua gagal.'),('6,6,6','Masukan3/4/3 memberi t5/6/5, dibulatkan ke genap atas.'),('2','A dan C diterima, B diabaikan saat sibuk.')],
3:[('3,4,8','Tiga bug punya pemicu tunggal berbeda, semua perlu dicakup.'),('2,2,3','Tanpa reset antar-panggilan, kosong mempertahankan2.'),('tambahan merah menjadi 2','Cabang biru sudah satu; besar tambahan merah yang salah.'),('total benar, sebaran tidak diperiksa','P membuat tiga titik, tetapi ketiganya di tempat sama.'),('0 dan 5','Dua kasus pernah gagal pada versi berbeda.'),('3','A menetapkan0+1, B menambah2.'),('daftar kosong','Akses anggota pertama dilakukan sebelum pemeriksaan kosong.'),('belum dapat memisahkan pengaruh label saja','Label, ukuran dan latar berubah bersama.')],
4:[('T dan S','Gambar lokal dan unggah selesai; G belum unduh.'),('A mengirim D ke printer P melalui jaringan lokal','Putus W hanya jalur luar; jalur lokal tetap bekerja.'),('2','Kedatangan3,1,1 belum memuat nomor2.'),('hapus rincian pribadi yang tidak diperlukan dan tinjau penggunaan bersama pendamping','Identitas anak tak diperlukan; izin pengiriman belum ada.'),('penulis ubah, guru komentar, pengunjung tanpa akses','Hak sesuai tugas minimum yang diberikan.'),('Q','Q sudah versi3, P lokal versi2.'),('suara dapat masuk meski kamera mati','Mikrofon aktif merupakan masukan terpisah.'),('persediaan kertas melalui petugas','Bukti pengiriman, antrean dan daya sudah baik; keluaran fisik kehabisan kertas.')],
5:[('A dan D','Satu bundar dan satu bersudut; foto per benda tetap bersama.'),('tunggal, campuran, tunggal','Warna bukan banyak bahan; Q memiliki dua bahan.'),('X','Enam benda bersudut berbeda menyeimbangkan10 dan4.'),('7 benar, 2 salah, 1 ragu','Semua lima A benar ditambah dua B benar.'),('rata di alas hitam, bergerigi di alas putih','Uji silang mengubah hubungan latar-label.'),('6,5,7 cm','Konversi60/70mm menjadi6/7cm.'),('nama berkas sudah memberi jawaban label','Bukan pengenalan piksel sesuai tugas, melainkan petunjuk bocor.'),('ragu','Ciri penentu tertutup; aturan menyediakan status ragu.')],
6:[('Q pada enam uji tersebut','5/6 lebih baik daripada2/6 pada set baru yang sama, tanpa klaim universal.'),('bundar, ragu, bersudut','Bandingkan8:3,4:4,2:7 dengan aturan seri.'),('9 benar dari 12','Delapan terang dan satu redup benar dari dua belas.'),('pensil tanpa stiker dan cangkir dengan stiker','Dua uji silang mematahkan petunjuk stiker.'),('masing-masing 6','Set benar masing-masing beranggota enam meski anggotanya berbeda.'),('V','V baru terpisah; U sudah berkali-kali memandu perubahan.'),('ada pola pilihan kelompok pada data yang dipakai','Agregat tidak menetapkan semua individu atau sebab.'),('mainan dan keamanan obat merupakan tugas berbeda','Data model mainan tidak memberi bukti keputusan kesehatan.')],
7:[('18 dari 30 peserta memilih kebun secara sukarela','Jumlah, cakupan dan modalitas dipertahankan.'),('tidak didukung oleh rujukan P yang diperiksa','P nyata tetapi memuat hari4, bukan2.'),('Senin hanya jika hujan Jumat pagi; jika tidak tetap Jumat','Kondisi belum diketahui; tidak boleh dipastikan.'),('alat memberi calon judul; tim memilih dan menyusun laporan sendiri','Kontribusi bantuan dan manusia sesuai proses yang diberikan.'),('C','Irisan ketiga kriteria wajib hanya C.'),('sesuaikan menjadi empat, betulkan label, tandai ilustrasi','Ketiga tuntutan dipenuhi; rupa foto bukan asal pemotretan.'),('menyamaratakan kemampuan dari minat tanpa bukti','Minat tidak membuktikan semua kemampuan individu.'),('bibit lebih 2 dari target','6×4=24,24−22=2lebih.')],
8:[('Q','Q empat langkah, kode kelompok dan label teks memenuhi semua.'),('4 dari 6 peserta','Empat mandiri; satu dibantu; satu berhenti; semua tercatat.'),('B','Kode-alat-tenggat cukup; identitas berlebih tidak dibutuhkan.'),('“Lanjut”, huruf besar, latar polos','Hanya label diganti terhadap P.'),('tahan keluaran untuk peninjauan sesuai kebutuhan sebelum laporan','Aturan mewajibkan tinjauan salah/ragu.'),('petunjuk bantuan','Wajib4+2+1=7 dari8, sisa1.'),('pratinjau tujuan kirim dan pemulihan hasil terhapus','Dua perubahan menyasar salah penerima serta kehilangan hasil.'),('uji terbatas dengan pendamping, bug kode kosong masih dicatat','Pernyataan kesiapan tidak melampaui uji dan masalah yang diketahui.')]
}
for n,cases in A.items():
 for c,(ans,reason)in enumerate(cases,1):bind(n,c,1,ans,reason)
# Recompute actual traces independently of the authoring/export code.
orders=['–'.join(p)for p in permutations('ABCDP')if all(p.index(a)<p.index(b)for a,b in zip('ABC','BCD'))]
model('dependency-valid-orders',len(orders),5)
graph={'A':['B','D'],'B':['A','C'],'D':['A','C'],'C':['B','D','E'],'E':['C']}
todo=deque([['A']]);solutions=[]
while todo:
 p=todo.popleft()
 if p[-1]=='E':solutions.append(p);continue
 for v in graph[p[-1]]:
  if v not in p and v!='B':todo.append(p+[v])
model('closed-route-shortest',min(solutions,key=len),['A','D','C','E'])
model('unique-unchecked',list(dict.fromkeys(k for k,s in[('R1',False),('R2',True),('R1',False),('R3',False)]if not s)),['R1','R3'])
capacity={'A':6,'B':9,'C':9,'D':12}
select=lambda need:min((k for k,v in capacity.items()if v>=need),key=lambda k:(capacity[k],k),default=None)
model('capacity-and-tie',[select(i)for i in[8,10,13]],['B','D',None]);bind(1,5,2,'D','Kebutuhan10 hanya dipenuhi kapasitas12; kebutuhan13 tidak ada.')
model('search-first-and-checks',[['M','N','P','N'].index('N')+1,['M','N','P','N'].index('P')+1],[2,3]);bind(1,6,2,'3','M,N,P dibaca sebanyak tiga kartu.')
model('volume-per-user',[F(60,20),F(48,12),48<60],[3,4,True]);bind(1,7,2,'total turun, volume per pengguna naik','3→4perorang,60→48total.')
model('decision-partition',[(x,x<4,x>=4)for x in range(1,8)],[(1,True,False),(2,True,False),(3,True,False),(4,False,True),(5,False,True),(6,False,True),(7,False,True)])
pos=1;caps=[]
for n in[2,1]:
 for _ in range(n):caps.append(('bintang',pos));pos+=1
 caps.append(('lingkaran',pos))
model('function-motif-trace',caps,[('bintang',1),('bintang',2),('lingkaran',3),('bintang',3),('lingkaran',4)]);model('function-motif-position',pos,4)
bind(2,1,2,'3','Dua perpindahan mendahului lingkaran pertama.');bind(2,1,3,'3','Panggilan kedua mulai pada lingkaran pertama.');bind(2,1,4,'petak 4','Awal1+3perpindahan.')
score=1;trace=[]
for _ in range(3):score=min(7,score+3);trace.append(score)
wrong=1
for _ in range(3):wrong=min(7,wrong)+3
model('function-cap-order',[trace,wrong],[[4,7,7],10]);bind(2,3,2,'7','Akhir jejak dibatasi7.');bind(2,3,3,'10','Urutan terbalik meninggalkan10 setelah tambah terakhir.')
x=y=0;direction=0;robot=[]
for _ in range(4):
 dx,dy=[(0,1),(1,0),(0,-1),(-1,0)][direction];x+=2*dx;y+=2*dy;direction=(direction+1)%4;robot.append([x,y,direction])
model('robot-square-trace',robot,[[0,2,1],[2,2,2],[2,0,3],[0,0,0]]);bind(2,4,2,'barat','Hadap setelah tiga putar kanan.');bind(2,4,3,'(0,0)','Empat sisi menutup lintasan.')
cards=[('merah','bulat'),('biru','bulat'),('merah','kotak')]
p=sum((2 if a=='merah'else 0)+(1 if b=='bulat'else 0)for a,b in cards)
q=sum(2 if a=='merah'else 1 if b=='bulat'else 0 for a,b in cards)
model('independent-if-versus-else',[p,q],[6,5]);bind(2,5,2,'5','Q tidak menambah bonus bulat saat merah.')
stock=2;served=failed=0
for _ in range(4):
 if stock>0:stock-=1;served+=1
 else:failed+=1
model('stock-service-bounds',[stock,served,failed],[0,2,2]);bind(2,6,2,'0','Pengurangan terlindungi kondisi positif.');bind(2,6,3,'3','Panggilan kelima gagal setelah2gagal.')
model('per-call-local-value',[(a+2)+(a+2)%2 for a in[3,4,3]],[6,6,6])
state='SIAP';started=0
for event in['klik','klik','selesai','klik']:
 if event=='selesai':state='SIAP'
 elif state=='SIAP':started+=1;state='SIBUK'
model('event-accept-ignore',[started,state],[2,'SIBUK'])
faults={'A':4,'B':8,'C':3}
sets=[s for size in range(1,5)for s in combinations(range(2,10),size)if set(faults.values())<=set(s)]
model('boundary-smallest-cover',min(sets,key=len),(3,4,8))
value=0;actual=[]
for count in[2,0,1]:value+=count;actual.append(value)
model('missing-reset-multi-call',[actual,[2,0,1]],[[2,2,3],[2,0,1]]);bind(3,2,2,'2,0,1','Pengisian ulang terpisah setiap daftar.')
model('red-branch-fixed-score',2+2+1,5);bind(3,3,2,'5','Dua merah@2danbiru@1.')
model('point-coverage',[counts[:3]==[1,1,1] and sum(counts[3:])==0 for counts in [[3,0,0,0],[1,1,1,1],[1,1,1,0]]],[False,False,True])
def runblocks(order):
 x=5
 for b in order:
  if b=='A':x=0;x+=1
  else:x+=2
 return x
model('shared-write-order',[runblocks('AB'),runblocks('BA')],[3,1]);bind(3,6,2,'1','Penetapan A menghapus tambahan B jika B lebih dahulu.')
model('empty-max-contract',[None,max([7,7])],[None,7])
model('packet-received-ids',sorted(set([3,1,1])),[1,3]);model('packet-missing',sorted(set([1,2,3])-set([3,1,1])),[2]);bind(4,3,2,'2','Dua identitas paket walau tiga kedatangan.');bind(4,3,3,'AIR','Isi disusun nomor1,2,3.')
model('printer-queued-jobs',len(['same','same','same']),3);bind(4,8,2,'3','Tiap klik menambah pekerjaan, tak digabung.')
model('object-wise-data-split',[2*2,6-2],[4,4]);bind(5,1,2,'4','Dua benda@dua foto.');bind(5,1,3,'4','Enam asal dikurangi dua asal.')
model('balance-distinct-classes',[10,4+6,10+4+6],[10,10,20]);bind(5,3,3,'20','Setelah penambahan10+10benda.')
model('labelled-evaluation-count',[5+2,2,1,(5+2)+2+1],[7,2,1,10])
model('unit-conversion-boundary',[F(60,10),F(70,10),60/10>=6,5<6],[6,7,True,True]);bind(5,6,2,'panjang, pendek, panjang','6/5/7mengikuti batas6inklusif.')
model('heldout-model-count-difference',5-2,3);bind(6,1,5,'3','Lima benar dikurangi dua pada set sama.')
scorepairs=[(8,3),(4,4),(2,7)]
model('classifier-compare-and-tie',['bundar'if a>b else'bersudut'if b>a else'ragu'for a,b in scorepairs],['bundar','ragu','bersudut']);bind(6,2,2,'bundar','5lebihbesar4setelahperubahan.')
model('conditions-results-total',[8+1,8+4],[9,12])
oldgood=set('ABCDEF');newgood=set('ABCDGH')
model('same-total-different-failures',[len(oldgood),len(newgood),sorted(newgood-oldgood),sorted(oldgood-newgood)],[6,6,['G','H'],['E','F']]);bind(6,5,2,'G dan H','Baru benar, lama salah.');bind(6,5,3,'E dan F','Lama benar, baru salah.')
model('audit-survey-coverage',30-18,12);bind(7,1,2,'12','Selisih jumlah, bukan alasan pilihan.')
model('draft-readiness',[k for k,v in{'A':(1,1,0),'B':(1,0,1),'C':(1,1,1),'D':(0,1,1)}.items()if all(v)],['C'])
model('audit-dependent-conclusion',[6*4,6*4-22],[24,2])
model('prototype-required-criteria',[k for k,steps,privacy,alternative in[('P',3,False,True),('Q',4,True,True),('R',2,True,False)]if steps<=4 and privacy and alternative],['Q'])
model('user-test-status-total',4+1+1,6)
model('project-required-budget',[4+2+1,8-(4+2+1),8+1-(4+2+1+1)],[7,1,1]);bind(8,6,4,'tidak, sisa tambahan baru satu jam','Petunjuk tetap dikerjakan, sesudah tambahan waktu hanya1tersisa untuk animasi2.')
# Additional foundation computations, with exported answers fixed to independently solved quantities.
def basic(n,ordinal,answer,reason):
 q=[q for q in loaded[n]if'existing'not in q and q['difficulty']!='sulit'][ordinal-1]
 assert q['answer']==answer,(n,ordinal,q['answer'],answer)
 checks.append({'material':n,'case':0,'basic_index':ordinal,'question_sha256':hashlib.sha256(q['prompt'].encode()).hexdigest(),'expected_answer':answer,'reason':reason,'status':'passed'})
for args in[(1,34,'Q','Kapasitas8terkecilcukup7.'),(1,50,'5','2+1+2ketukan.'),(2,31,'6','2+2×(3−1).'),(2,32,'petak 6','Awal1+2+3.'),(2,35,'7','4→6→7pada dua pemeriksaan terpisah.'),(2,40,'1, 2, dan 3','Cap sebelum maju.'),(2,45,'tidak membuat permintaan baru','Aturan mengabaikan tombol saat fase aktif.'),(3,24,'8','Batas maksimum8 setelah7+3.'),(5,31,'6 persegi','8−2.'),(5,52,'12 benda','Unit benda asal bukan24foto.'),(6,44,'komposisi uji didominasi A','SelaluA benar18/20bukanbuktiB.'),(8,22,'Q','P gagalprivasi,Qmemenuhikeduanya.')]:basic(*args)
media=[];refs=0;keys=Counter()
for n in range(1,9):
 folder=destination(SUBJECT,n);review=json.loads((folder/'review.json').read_text());media.extend(review['sha256_images'].values());refs+=len(review['sha256_images'])
 keys.update(r['kunci']for r in csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
 for q in loaded[n]:
  text=q['existing']['prompt']+' '+q['existing']['explanation']if'existing'in q else q['prompt']+' '+q['explanation']
  assert not re.search(r'\bP ada\b|\u200b|Dengarkan:|Dini bercerita:',text)
assert len(set(media))==refs==9
old=json.loads((__import__('build_pradasar').BACKUP/'before-grade5.json').read_text())['questions']
assert not set(shared)&{int(q['id'])for q in old}
assert not {re.sub(r'\s+',' ',s).strip()for s in stems}&{re.sub(r'\s+',' ',q['prompt']).strip()for q in old}
assert {(c['material'],c['case'])for c in checks if c['case']>0}==set(product(range(1,9),repeat=2))
report={'date':'2026-11-22','status':'passed','scope':'Koding dan Kecerdasan Artifisial pradasar kelas5; delapan unit pengayaan','questions_bound_to_sources':800,'new_items':701,'shared_foundations_unchanged':99,'new_hard_cases':64,'materials':materials,'targeted_checks':checks,'independent_models':models,'key_distribution':dict(keys),'media':{'distinct_images':9,'new_images':8,'question_references':9},'errors':[],
 'editorial_findings_fixed':['Dasar yang sudah ada pada kelas5 tidak ditambahkan ulang ke jalur ini.','Empat kandidat generatif dikeluarkan karena salah ketik atau konteks kelas4 yang ingin diganti: nomor20,23,42,48. Sumber bersama tetap.','Sebanyak121 set pengecoh baru diperbaiki agar terkait kesalahan konsep, bukan warna atau nama tak relevan.','Soal tambahan waktu diperjelas: fitur bantuan tetap dikerjakan sehingga tak ada tafsir menggantinya dengan animasi.','Spasi awal opsi koordinat dibersihkan sebelum ekspor.'],
 'review_process':['Kurikulum dan progres dipetakan, sumber pendidikan ditelusuri, snapshot isi diambil sebelum penulisan.','Naskah baru dibaca saat penulisan dan kurasi; pengecoh serta syarat kasus direvisi sebelum penerbitan.','Kandidat dasar yang dipilih ditinjau dan semua bidangnya dibandingkan dengan sumber terbit.','Semua sembilan gambar dibuka bersama kasus, termasuk satu gambar draf sumber yang sengaja memuat hitungan salah untuk diaudit.','Penelusuran, batas, hitungan dan himpunan terpilih dihitung terpisah serta diikat ke jawaban ekspor.'],
 'limits':['701 baru dan99 dasar bersama, bukan800baru.','Fungsi berparameter, kasus batas dan generalisasi merupakan pendalaman pada jalur tahunan aplikasi; tidak dinyatakan semuanya tuntutan wajib kelas5 nasional.','Kesulitan editorial belum dikalibrasi peserta atau seleksi lomba tertentu.','Program visual, jaringan, skor model, izin karya dan pengumuman adalah model latihan dengan aturan eksplisit, bukan uraian semua layanan nyata atau ketentuan hukum umum.','Anak tidak diminta membuat akun atau mengirim data pribadi ke layanan AI; praktik dilakukan dengan pendamping.','Pemeriksaan sumber, struktur dan model terpilih tidak menjamin ketiadaan mutlak semua kesalahan semantik atau pengujian seluruh antarmuka.']}
(HERE/'PRADASAR-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','questions':800,'new':701,'shared':99,'targeted_checks':len(checks),'models':len(models)}))
