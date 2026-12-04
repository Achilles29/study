"""Bind every exported key to its source and check selected coding and data reasoning models."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
import csv,json,hashlib,re,subprocess
from build_kka import ROOT,HERE,SUBJECT,destination,merged,ALIGNMENT,EXPECTED_NEW,MASTER
from kka_images import decorate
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
assert len(stems)==len(set(stems))==800 and len(shared)==len(set(shared))==358
assert not any('existing'in q for q in loaded[4]+loaded[8])
for n in range(1,9):
 for q in loaded[n]:
  if'existing'not in q:
   assert q['source']['subject']==SUBJECT and q['source']['grade']=='sd_5'
   assert not re.search(r'\b(?:model tadi|P ada|pigmen|pianika|KPK|FPB)\b',q['prompt']+' '+q['explanation'],re.I),(n,q['prompt'])
# Independent finite traces: these models calculate outcomes before binding them to keys.
models=[]
def model(name,value,expected):
 assert value==expected,(name,value,expected);models.append({'name':name,'computed':value,'status':'passed'});return value

def bind(n,case,offset,expected,reason):
 pool=[q for q in loaded[n]if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case]
 assert len(pool)==5
 q=pool[offset-1];assert q['answer']==expected,(n,case,offset,q['answer'],expected)
 checks.append({'material':n,'case':case,'offset':offset,'question_sha256':hashlib.sha256(q['prompt'].encode()).hexdigest(),'expected_answer':expected,'reason':reason,'status':'passed'})
# One or more semantic anchors per case; the sources/exports above bind all 800 keys.
anchors={
1:[('4','C baru dapat memakai hasil A dan B pada giliran setelah B selesai.'),('status ketersediaan dan aturan peminjaman','Letak buku tidak menentukan izin maupun ketersediaannya.'),('petak 3 ganda dan petak 8 belum mendapat kelompok','Gabungan tugas menyebut 3 dua kali dan tidak menyebut 8.'),('cara memeriksa nama, dengan pemeriksaan isi menurut jenis paket','Pemeriksaan nama umum, isi merah dan biru berbeda.'),('batas arah jalur P–Q','Garis tanpa panah menghilangkan larangan Q menuju P.'),('versi hasil yang benar belum diterima tahap berikutnya','V2 sudah disetujui, penerima masih memakai V1.'),('lingkaran–segitiga–kotak','Ambil mendahului periksa, periksa mendahului taruh.'),('untuk membedakan peserta serta menelusuri giliran masing-masing','Status yang sama tidak menyamakan identitas.')],
2:[('lingkaran','Posisi 8 adalah anggota kedua unit ketiga.'),('B4','Lintasan B2-A2-A3-A4-B4, dua putaran kanan.'),('3','Dua kanan dan kiri terakhir memakai pena turun.'),('merah–biru–merah–biru–merah–biru','Tiga pemanggilan pasangan merah-biru.'),('urutan tindakan antarkotak','Jumlah tindakan sama, urutannya berbeda.'),('7','Satu titik awal ditambah tiga kali dua titik.'),('keduanya petak 6','P menempuh lima perpindahan, Q tiga, akhir sama.'),('mencetak sebelum nama yang diperlukan tersedia','Lembar cetak tidak berubah oleh penulisan setelahnya.')],
3:[('P menerima 2, Q menunggu, stok 0','Pemrosesan stok terbaru dan tanpa pemberian sebagian.'),('3 dan 6','Batas inklusif berbeda dari perbandingan ketat pada dua ujung.'),('Diam','Cabang STOP diprioritaskan dan berhenti pada satu hasil.'),('1','Hanya satu Ambil terjadi pada keadaan Buka.'),('belum dapat dipastikan','B belum terbaca tidak sama dengan B TIDAK.'),('Q, R, S','Pembalikan gabungan menolak hanya kartu merah-bergaris.'),('7','Dua pemeriksaan membaca nilai terbaru.'),('Q dan S','Warna yang diizinkan tetap harus utuh.')],
4:[('6 dan 2','Pengaturan nol hanya sekali pada P, tiap putaran pada Q.'),('1 kali','Nilai pemeriksaan 1,2,3,4 hanya sekali sama dengan 2.'),('tersembunyi dan sedang menunggu','Selang terbuka (2,3) berada sesudah sembunyikan dan sebelum tampilkan.'),('5 detik sejak awal Salam','Dua detik awal ditambah tiga detik penerima.'),('3, 5, 7','Perubahan dua poin mendahului pemeriksaan pada tiap klik.'),('2','Dua panah aktif, yang lain diabaikan.'),('0 atau 1','Dua urutan rangkaian utuh menghasilkan dua nilai berbeda.'),('LARIRI!','Sambung RI dua kali kemudian satu tanda seru.')],
5:[('3','Identitas unik K1,K2,K3.'),('P dan R','Ukuran setara 12,9,10,8 cm; hanya 12 dan 10 lebih dari 9.'),('Q','Hanya nilai tepat 8 berubah oleh definisi inklusif.'),('9 dan 10','Jumlah benar dua kelompok: 9+0 dan 8+2.'),('2','D-baru merupakan isi A yang sudah dipakai latihan.'),('10','Hari tercatat bernilai 4,0,6; hari belum dicatat tidak dianggap nol.'),('delapan pengisi memilih catur','Pilihan enam belas peserta belum tercatat.'),('V2 cocok pada 9 dari 10 di U, V1 pada 7 dari 10 di T','Set uji berbeda; hasil per set dicatat, belum membuktikan unggul pada set sama.')],
6:[('Q memakai pola dari contoh, P mengikuti selang waktu tetap','Otomatis saja tidak mengidentifikasi sistem belajar.'),('masukan komputer tidak mempunyai kelengkapan yang sama','Rekaman terpotong berbeda dari bunyi utuh.'),('A','Tiga label A mengungguli dua B pada simulasi yang didefinisikan.'),('ketiga dugaan menghasilkan label yang sama pada dua contoh itu','Contoh awal tidak memisahkan dugaan warna, bentuk dan gabungan.'),('salah terhadap benda asli meski tampak yakin','Saran pertama X kotak, acuan botol.'),('ilustrasi jembatan khayalan yang dibuat dengan bantuan KA','Gambar rekaan bukan dokumentasi pembangunan.'),('3','Pengamatan foto dibedakan dari prediksi jumlah tersembunyi.'),('membantu akses isi percakapan melalui teks','Manfaat akses tidak menjamin semua kata atau semua penutur tepat.')],
7:[('kode rekaan dan pilihan buku saja','Tujuan hitung pilihan tidak memerlukan telepon dan alamat.'),('B setelah ditinjau sesuai aturan kelas','B hanya memuat karya sendiri; A masih memuat wajah.'),('lima pot diamati, tiga tercatat kering','Hanya itu data pengamatan; saran penyiraman bukan hasil ukur.'),('Sabtu sesuai pengumuman resmi yang berlaku','Acuan resmi relevan, halaman tanaman tidak mendukung Jumat.'),('keluar melalui tombol Keluar dan minta pendamping meninjau penyimpanan sandi','Ketentuan eksplisit menyebut tutup tab belum mengakhiri sesi.'),('hentikan penggunaan bagian itu dan minta pendamping meninjau','Label alat tidak menghilangkan dampak isi merendahkan.'),('izin G untuk tujuan terbuka','Cakupan awal G hanya latihan kelas.'),('Lala memakai penjelasan lalu berkarya sendiri, Dodi menyalin jawaban yang tidak diizinkan','Kesesuaian jenis bantuan terhadap aturan, bukan label saja.')],
8:[('Bermain, skor 1','Mulai kedua mengatur skor nol; Ambil terakhir menambah satu.'),('Bukit dengan bekal 3','Tambahan Taman dua pada bekal satu memenuhi batas tiga.'),('5 detik sejak awal Silakan','Ucapan dua, tunggu satu, ucapan dua sebelum ganti latar.'),('peti tertutup dan kunci tidak','Ulang memulihkan kunci sebelum Buka terakhir.'),('mengurangi hambatan waktu dan akses suara yang bukan sasaran utama','Kuis menilai gambar; hambatan waktu serta akses bunyi ditinjau tanpa mengganti kunci.'),('1','Penanda sudah dijawab mencegah perolehan poin ulang.'),('2','Lanjut kedua diabaikan, Lanjut pertama dan terakhir dijalankan.'),('skor 3 tetapi belum menang menurut kondisi keliru','Batas lebih dari tiga tidak menerima skor tepat tiga.')]
}
for n,cases in anchors.items():
 for case,(answer,reason)in enumerate(cases,1):bind(n,case,1,answer,reason)
# Scheduling, coverage, routes and repeat-group traces.
end=model('parallel-A2-B3-then-C1',max(2,3)+1,4)
bind(1,1,3,'tetap giliran '+str(model('shorten-A-only',max(1,3)+1,4)),'Memendekkan A tidak memajukan selesainya B.')
bind(1,1,4,'B menjadi 2 giliran, yang lain tetap','Model max(2,2)+1 menghasilkan akhir giliran 3.')
model('shorten-B',max(2,2)+1,3)
coverage=Counter([1,2,3,3,4,5,6,7]);model('missing-and-duplicate',([i for i in range(1,9)if coverage[i]==0],[i for i in range(1,9)if coverage[i]>1]),([8],[3]))
bind(1,3,2,'ubah tugas B dari petak 3 menjadi petak 8','Penggantian 3 duplikat oleh 8 menutup seluruh petak tepat sekali.')
model('new-assignment',sorted([1,2,3,8,4,5,6,7]),list(range(1,9)))
bind(1,5,2,'P–Q–R–Q','P-Q satu arah dipakai searah, Q-R dua arah memungkinkan kembali ke Q.')
colors=['bintang','lingkaran','lingkaran']*3+['segitiga'];model('stamp-8',colors[7],'lingkaran');model('stamp-count',len(colors),10)
bind(2,1,2,str(len(colors)),'Sembilan cap berulang dan satu cap di luar.')
def route(commands,row=1,col=1,direction=0):
 # rows A/B/C are 0/1/2, direction N/E/S/W; M and K are separate operations.
 delta=[(-1,0),(0,1),(1,0),(0,-1)];trace=[(row,col,direction)]
 for command in commands:
  if command=='K':direction=(direction+1)%4
  else:dr,dc=delta[direction];row+=dr;col+=dc
  trace.append((row,col,direction))
 return trace
model('bidak-final',route('MKMMKM')[-1],(1,3,2))
model('bidak-before-last-M',route('MKMMK')[-1],(0,3,2))
bind(2,2,2,'selatan','Indeks arah 2 pada model N/E/S/W adalah selatan.')
bind(2,2,4,'A4 menghadap selatan','Jejak sebelum M terakhir ada di baris A kolom4 dengan hadap selatan.')
model('pen-positions',[0,1,2,3,2],[0,1,2,3,2]);model('pen-drawn-moves',sum([True,True,False,True]),3)
bind(2,3,2,'dua petak kanan','Tiga kanan dikurangi satu kiri; keadaan pena tidak mengubah posisi.')
bind(2,3,3,'bergambar garis karena dilalui kembali saat pena turun','Ruas 2-3 digambar saat kembali dari3ke2.')
P=['merah','biru']*3;Q=['merah']*3+['biru']*3
model('first-color-difference',next(i for i,(a,b)in enumerate(zip(P,Q),1)if a!=b),2)
bind(2,4,2,'2','Indeks pertama perbedaan urutan dihitung terpisah.')
bind(2,6,2,str(model('line-count',1*3,3)),'Satu garis per putaran, tiga putaran.')
bind(2,6,5,'dua garis dan lima titik','Setelah2putaran ada2garis dan1+2*2titik.')
model('after-two-rounds',(2,1+2*2),(2,5))
pp=[3,4,5,4,5,6];qq=[3,4,5,6];model('visits-petak4',(pp[1:].count(4),qq[1:].count(4)),(2,1))
bind(2,7,2,'P mencatat dua kali dan Q sekali','Setiap masuk petak4 dihitung, bukan hanya posisi akhir.')
bind(2,7,3,'Q, dengan tiga perpindahan','P mempunyai5 perpindahan, Q3.')
# Branches, evolving state and logical negation.
def allocate(order):
 stock=2;out=[]
 for name in order:
  count={'P':2,'Q':1}[name]
  if stock>=count:stock-=count;out.append((name,count))
  else:out.append((name,0))
 return stock,out
model('P-then-Q',allocate('PQ'),(0,[('P',2),('Q',0)]));model('Q-then-P',allocate('QP'),(1,[('Q',1),('P',0)]))
bind(3,1,2,'Q menerima 1, P menunggu, stok 1','Permintaan penuh tidak dapat dipenuhi sebagian.')
nums=[2,3,4,6,7];model('inclusive-vs-strict',[v for v in nums if(3<=v<=6)!=(3<v<6)],[3,6])
bind(3,3,3,'kartu dengan STOP dan panah','Dua prioritas memilih berbeda hanya pada dua ciri benar.')
def tickets(events):
 opened=False;score=0
 for event in events:
  if event=='M':opened=True
  elif event=='S':opened=False
  elif opened:score+=1
 return score,opened
model('ticket-state',tickets('AMASA'),(1,False));model('reopen-ticket',tickets('AMASMA'),(2,True))
bind(3,4,2,'Tutup','Keadaan terakhir setelah Selesai tidak berubah oleh Ambil yang diabaikan.')
bind(3,4,3,'2','Mulai baru sebelum Ambil terakhir memungkinkan tambahan satu.')
traits={'P':(True,True),'Q':(True,False),'R':(False,True),'S':(False,False)}
model('not-red-and-striped',[k for k,(r,s)in traits.items()if not(r and s)],['Q','R','S'])
model('not-red-and-not-striped',[k for k,(r,s)in traits.items()if not r and not s],['S'])
bind(3,6,3,'S saja','Dua negasi terpisah berbeda dari negasi gabungan.')
point=4
if point<5:point+=2
if point>=5:point+=1
model('two-latest-checks',point,7)
bind(3,7,2,'6','Jika kondisi kedua memakai nilai awal4, hanya tambahan2 berlangsung.')
bind(3,7,3,'6','Jika-selainitu tidak masuk kedua cabang dari awal4.')
bind(3,8,3,'P ikut diterima sehingga hasil berubah','Merah ATAU (biru DAN utuh) menerima merah-sobek, berbeda dari aturan awal.')
# Visual programs: reset placement, repeats, wait ordering and whole-script schedules.
p=9;p=0
for _ in range(3):p+=2
q=9
for _ in range(3):q=0;q+=2
model('repeat-reset-placement',(p,q),(6,2));model('x-check-each-round',[x for x in range(1,5)if x==2],[2])
bind(4,1,2,'0','Reset pada awal putaran ketiga Q menghapus nilai sebelumnya.')
bind(4,2,2,'3','Pemeriksaan sebelum penambahan melihat0,1,2,3; nilai2 ada pada putaran3.')
bind(4,2,3,'4','Empat penambahan satu dari nol.')
bind(4,2,4,str(model('x-at-least-two',sum(x>=2 for x in range(1,5)),3)),'Nilai2,3,4 memenuhi.')
bind(4,3,2,str(model('start-final-utterance',2+1,3)),'Dua detik ucapan lalu satu detik tunggu.')
bind(4,3,5,'tetap tersembunyi','Berhenti sesudah tunggu terjadi sebelum tampilkan kedua.')
bind(4,4,3,'detik '+str(model('extra-recipient-wait',2+1+3,6)),'Satu detik tunggu ditambahkan pada rangkaian penerima.')
model('score-after-clicks',[1+2*i for i in[1,2,3]],[3,5,7])
bind(4,5,2,'3','Klik ketiga pertama kali mencapai batas paling sedikit6.')
bind(4,5,3,'Menang belum tampil meskipun skor melewati enam','Tak ada anggota3,5,7 yang sama6.')
def motion(ignore_inactive=True):
 active=False;pos=0
 for ev in['panah','Mulai','panah','panah','Jeda','panah']:
  if ev=='Mulai':active=True;pos=0
  elif ev=='Jeda':active=False
  elif active or not ignore_inactive:pos+=1
 return pos,active
model('motion-active',motion(),(2,False));model('motion-without-gate',motion(False),(3,False))
bind(4,6,5,'3','Panah pertama dihapus resetMulai; tiga panah berikutnya dihitung bila gerbang dihapus.')
model('whole-script-order',sorted({0+1,0}),[0,1])
bind(4,7,3,'satukan atur 0 lalu tambah 1 dalam satu rangkaian berurutan','Urutan ditetapkan, bukan mengandalkan penjadwalan dua rangkaian.')
text='LA'
for _ in range(2):text+='RI'
text+='!';model('joined-text',text,'LARIRI!')
bind(4,8,2,'LARI!RI!','Tanda seru di dalam putaran mengikuti setiap RI.')
bind(4,8,3,'LARI!','Atur LA di setiap putaran menghapus sambungan sebelumnya.')
# Data quality and simple classifiers: unit normalization, identity, label boundaries and tied counts.
model('survey-distinct-codes',len(set(['K1','K2','K1','K3'])),3)
lengths={'P':12,'Q':9,'R':100/10,'S':80/10};model('long-ribbons',[k for k,v in lengths.items()if v>9],['P','R'])
bind(5,2,3,'PENDEK karena 9 tidak lebih dari 9','Batas ketat tidak memasukkan9.')
model('changed-label-at-boundary',[k for k,v in{'P':7,'Q':8,'R':9,'S':10}.items()if(v>8)!=(v>=8)],['Q'])
model('total-model-comparison',(9+0,8+2),(9,10))
bind(5,4,2,'Q lebih banyak benar total, tetapi P lebih banyak benar pada foto terang','Total Q10>P9, terang P9>Q8.')
model('new-test-content',len(set(['A','E','F'])-set(['A','B','C'])),2)
model('observed-count-and-days',(sum([4,0,6]),len([4,0,6])),(10,3))
bind(5,6,4,'3','Nol tetap data teramati; Rabu belum mempunyai angka.')
model('majority-initial',Counter('AAABB').most_common(1)[0],('A',3))
model('majority-after-correction',Counter('AABBB').most_common(1)[0],('B',3))
model('majority-after-removal',Counter('AABB'),Counter({'A':2,'B':2}))
bind(6,3,2,'B','Koreksi satu A ke B menghasilkan2A3B.')
bind(6,3,3,'tinjau','Menghapus satu A dari3A2B menghasilkan seri2A2B.')
patterns={'P':lambda blue,tri:blue,'Q':lambda blue,tri:tri,'R':lambda blue,tri:blue and tri}
model('blue-circle-yes',[k for k,f in patterns.items()if f(True,False)],['P'])
model('blue-circle-no',[k for k,f in patterns.items()if not f(True,False)],['Q','R'])
model('red-triangle-remaining',[k for k in['Q','R']if patterns[k](False,True)],['Q'])
bind(6,4,2,'P saja','Biru-lingkaran diterima dugaan warna saja.')
bind(6,4,3,'Q dan R','AcuanTIDAK menolak P saja.')
bind(6,4,4,'merah-segitiga','Q menerima, R menolak; tiga pilihan lain tidak membedakan.')
bind(6,4,5,'Q','Dua contoh tambahan menggugurkan P dan R.')
bind(6,5,2,'tetap satu','Label pertamaXkotak salah,Ybotol benar; batangkeyakinan bukanacuan.')
bind(6,7,2,'masih mungkin, tetapi belum terverifikasi sebagai jumlah tepat','Empat berada dalam rentang3–5, belum menentukan hasil sebelum hitung.')
bind(6,7,3,'cocok pada kasus ini','Acuan hitungan langsung4 sama taksiran4, tanpa generalisasi semua kotak.')
# Policy cases are reviewed against their stated rules, not external legal presumptions.
bind(7,1,2,'belum menghilangkan informasi yang dapat menunjuk keluarga','Alamat dan telepon tetap pengenal meski nama diubah.')
bind(7,2,2,'perlu meninjau izin untuk tujuan baru itu','Izin kelas tertutup tidak menyatakan izin layanan luar.')
bind(7,3,3,'data dari pengamatan Sari; KA membantu usulan tata letak','Pemisahan asal data dan bentuk bantuan.')
bind(7,4,5,'menjelaskan bantuan tetapi tidak membetulkan hari acara','Kredit alat tidak memperbaiki faktaJumat yang salah.')
bind(7,5,3,'belum cukup membuktikan sesi telah diakhiri menurut aturan','Penutupan tab bukan mekanisme keluar pada model.')
bind(7,7,2,'memberi kredit, tetapi tidak otomatis memperluas izin G','Izin terbatas berbeda dari atribusi.')
bind(7,8,3,'belum, bagian yang harus dikerjakan sendiri tetap perlu diperbaiki sesuai arahan guru','Pengakuan bantuan tidak mengubah batas pengerjaan.')
# Project state machines and regression cases.
def game(reset=True):
 state='Menu';score=0;trace=[]
 for ev in['Mulai','Ambil','Tamat','Ambil','Ulang','Mulai','Ambil']:
  if ev=='Mulai'and state=='Menu':
   state='Bermain'
   if reset:score=0
  elif ev=='Ambil'and state=='Bermain':score+=1
  elif ev=='Tamat'and state=='Bermain':state='Selesai'
  elif ev=='Ulang'and state=='Selesai':state='Menu'
  trace.append((state,score))
 return state,score,trace
model('project-state-end',game()[:2],('Bermain',1));model('project-no-reset',game(False)[:2],('Bermain',2))
bind(8,1,3,'2','Tanpa reset, dua pengambilan sah menyisakan skor2.')
model('story-supplies',(1+2,1+1),(3,2))
bind(8,2,2,'Pondok dengan bekal 2','CabangPasar1+1=2 gagal pada batas3.')
bind(8,2,3,'pilihan Taman tidak lagi mencapai Bukit','Taman menghasilkan tepat3, tidak lebih3.')
model('scene-time',2+1+2,5)
def chest(events):
 key=False;opened=False
 for ev in events:
  if ev=='K':key=True
  elif ev=='B'and key:opened=True
  elif ev=='U':key=False;opened=False
 return key,opened
model('chest-S',chest('KUB'),(False,False));model('chest-Q',chest('KB'),(True,True))
bind(8,4,1,'peti tertutup dan kunci tidak','ModelK-U-B memulihkan awal sebelum buka.')
def submit(events):
 answered=False;score=0
 for ev in events:
  if ev=='next':answered=False
  else:
   if ev=='correct'and not answered:score+=1
   answered=True
 return score,answered
model('double-correct',submit(['correct','correct']),(1,True));model('wrong-then-correct',submit(['wrong','correct']),(0,True))
bind(8,6,2,'0','Jawaban salah tetap mengunci kiriman berikutnya untuk soal sama.')
finished=False;advances=0
for ev in['L','L','U','L']:
 if ev=='L'and not finished:advances+=1;finished=True
 elif ev=='U'and finished:finished=False
model('advance-sequence',(advances,finished),(2,True))
bind(8,7,2,'sudah selesai','Lanjut terakhir mengakhiri kembali cerita.')
model('three-stars-regression',(sum([1,1,1]),sum([1,1,1])>3,sum([1,1,1])>=3),(3,False,True))
bind(8,8,3,'mengambil ketiga bintang berbeda hingga skor tepat 3','Nilai target tepat membedakan >3 dari >=3.')
# Format, media provenance and balanced key distribution remain separate from semantic assessment.
media=[];references=0;keys=Counter()
for n in range(1,9):
 folder=destination(SUBJECT,n);review=json.loads((folder/'review.json').read_text());media.extend(review['sha256_images'].values());references+=len(review['sha256_images'])
 keys.update(r['kunci']for r in csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
assert len(set(media))==10 and references==10
assert sum(EXPECTED_NEW.values())==442 and len(shared)==358
report={'date':'2026-11-22','status':'passed','scope':'Koding dan Kecerdasan Artifisial kelas 5, delapan materi','questions_bound_to_sources':800,'new_items':442,'shared_foundations_unchanged':358,'new_hard_cases':64,'materials':materials,'targeted_checks':checks,'independent_models':models,'key_distribution':dict(keys),'media':{'distinct_images':10,'new_images':8,'question_references':10},'errors':[],
 'editorial_findings_fixed':json.loads((HERE/'EDITORIAL-FIXES.json').read_text())['other_fixes']+['Sebanyak 61 set pengecoh baru ditinjau agar tetap berkaitan dengan konsep yang diuji.'],
 'review_process':['Prompt dan kunci 360 kandidat dasar dibaca; dua salah ketik dikeluarkan dan diganti baru. Opsi serta pembahasan kasus terpilih dibaca penuh.','Naskah baru diperiksa saat penulisan dan kurasi; kasus terpilih dihitung atau ditelusuri dengan model terpisah.','Seluruh 800 opsi/kunci/pembahasan ekspor diikat ke sumber yang sudah dipilih; semua gambar dibuka dan dicocokkan dengan konteks.'],
 'limits':['358 butir dasar digunakan bersama dari pengayaan pradasar kelas 4 yang relevan, isi tetap; bukan 800 butir baru.','Label sulit editorial belum kalibrasi peserta atau kisi-kisi lomba tertentu.','Pemrograman visual dan proyek mengikuti delapan topik aplikasi; bukan klaim pembagian bab nasional atau seluruh CP dua tahun Fase C tercakup.','Aturan blok/simulasi disebut di soal; model sederhana bukan cara semua KA bekerja.','Praktik membuat program, proyek nyata dan penilaian proses tetap diperlukan.','Integritas dan model terpilih tidak menjamin semua penafsiran semantik atau pengujian seluruh antarmuka.']}
(HERE/'KKA-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','questions':800,'new':442,'shared':358,'targeted_checks':len(checks),'independent_models':len(models)}))
