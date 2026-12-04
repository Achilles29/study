"""Bind every exported key to its source and check selected coding and data reasoning models."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
import csv,json,hashlib,re,subprocess
from build_digital import ROOT,HERE,SUBJECT,destination,merged,ALIGNMENT,EXPECTED_NEW,MASTER
from digital_images import decorate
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
assert len(stems)==len(set(stems))==800 and len(shared)==len(set(shared))==417
assert not any('existing'in q for q in loaded[8])
for n in range(1,9):
 for q in loaded[n]:
  if'existing'not in q:
   assert q['source']['subject']==SUBJECT and q['source']['grade']=='sd_5'
   assert not re.search(r'\b(?:model tadi|P ada (?:model|simulasi|gawai)|pigmen|pianika|KPK|FPB)\b',q['prompt']+' '+q['explanation'],re.I),(n,q['prompt'])
# Semantic anchors cover every new context; finite models below independently compute key cases.
models=[]
def model(name,value,expected):
 assert value==expected,(name,value,expected);models.append({'name':name,'result':value,'status':'passed'})
def bind(n,case,offset,answer,reason):
 pool=[q for q in loaded[n]if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case]
 assert len(pool)==5
 q=pool[offset-1];assert q['answer']==answer,(n,case,offset,q['answer'],answer)
 checks.append({'material':n,'case':case,'offset':offset,'question_sha256':hashlib.sha256(q['prompt'].encode()).hexdigest(),'expected_answer':answer,'reason':reason,'status':'passed'})
anchors={
1:[('tampilkan judul dan ketersediaan, batasi catatan peminjam untuk petugas berizin','Kebutuhan umum tidak memerlukan riwayat pribadi.'),('rekam dan simpan di P, lalu pindahkan salinan ke Q untuk didengar','Masukan dan simpan di P, keluaran suara di Q.'),('angka masukan B sudah berbeda dari jumlah sebenarnya','4+8=12 benar terhadap masukan, tetapi B nyata6.'),('membaca salinan lokal dan menyiapkan koreksi yang disimpan di P','Kemampuan lokal tetap tersedia tanpa jaringan.'),('aturan atau masukan pemilihan foto pada program','Foto benar tersimpan, layar menampilkan pilihan program dengan tepat.'),('P','P menyimpan nilai dan waktu yang diperlukan untuk perbandingan.'),('C','C satu-satunya rancangan memuat tombol, layar dan speaker.'),('belum mencocokkan angka masukan dengan catatan hitung','Pemeriksaan hitung tidak mencakup salah penyalinan7 menjadi1.')],
2:[('memuat tabel Bima tetapi belum perbaikan judul Nara','Simpan B menggantikan seluruh N, bukan menggabungkan.'),('Rilis/V1','Salinan yang disetujui ditetapkan eksplisit; DrafV2 belum diperiksa.'),('D, dengan batas belum memuat perbaikan terakhir','P tak dapat diakses; D tersedia pada media lain.'),('perubahan angka pada tabel perlu dilakukan dan diverifikasi','Komentar bukan perubahan isi otomatis.'),('jalur rujukan masih menunjuk lokasi lama','Berkas utuh di Gambar tetapi poster masih mencari Foto.'),('nama Suka Jaya dan tanggal baru yang disetujui','Dua perubahan yang tidak bertentangan perlu masuk bersama.'),('konfirmasi sumber tanggal kepada penanggung jawab sebelum menetapkan kalimat akhir','Fakta Senin/Selasa belum disetujui; waktu simpan bukan sumber fakta.'),('keadaan sumber saat 09.00','Ekspor beku pada09.00, edit09.10 tidak mengubahnya.')],
3:[('2','A dan D mengumpulkan data; B/C bergantung A.'),('08.00 menurut P','Kunjungan8Juni sebelum awal berlakuQ10Juni.'),('waktu dan keadaan pengambilan yang membatasi makna foto','unused'),('P saja','Hanya P punya ketiga tag pada katalog dengan aturan semua kata.'),('jumlah anak berbeda dan ketuntasan menonton','Tiga perangkat30penayangan tidak menyatakan orang unik/selesai.'),('waktu dan keadaan pengambilan yang membatasi makna foto','FotoP dibatasi keadaan pagi sebelum penataan.'),('tidak, kebutuhan 32 lembar melebihi 24','8kelompok×4lembar=32.'),('Ruang B','V2 koreksi panitia yang berlaku untuk kegiatan sama.')],
4:[('teras 3, taman 2, belum memilih 1','T dan dua ejaan teras disatukan sesuai petunjuk.'),('dua peserta berada pada masing-masing rentang','Frekuensi diketahui, nilai individu tidak dipulihkan dari ringkasan saja.'),('10 dan 6','A2,5ikon×4=10; B1,5ikon×4=6.'),('tidak sesuai perbandingan jumlah sumber 8 terhadap 6','Panjang tampak dari sumbu5 berbeda dari perbandingan nilai.'),('10','5+4+1=10pilihan jelas, dua belum terkonfirmasi.'),('sama besar','6/10=12/20.'),('ringkasan jumlah yang dibutuhkan tanpa rincian pengamat dan kontak','unused'),('tidak, nilainya setara setelah satuan disamakan','Nilai mm dibagi10 setara daftar cm.')],
5:[('A–H–J–S','Rute melaluiJ tetap utuh saatK-Sputus.'),('Nia masih boleh P lewat izin langsung; Rafi tidak mendapat akses P atau Q dari aturan yang disebut','Cabut kelompok tidak mencabut izin langsung dalam model.'),('jangan beri izin tambahan itu; minta pendamping meninjau layanan atau cara lain','Tugas jadwal tidak memakai mic,kontak,lokasi.'),('belum ada bukti diterima dari status serta tanda K6 yang tersedia','K7Antre berbeda dari tandaK6diterima.'),('A saja','Hari6 hanya A punya kartu berlaku dan hakP.'),('pilihan tiap anak dapat dihubungkan kembali dengan nama','Daftar kode dan pemetaan nama digabung membuka hubungan.'),('waktu membuka bukan waktu isi diperbarui','V1lokal tidak ikut pembaruanV2.'),('ringkasan jumlah yang dibutuhkan tanpa rincian pengamat dan kontak','Kebutuhan timtataletak hanya ringkasan jumlah.')],
6:[('hubungi sekolah lewat kontak yang sudah dikenal bersama pendamping','Pemeriksaan tidak bergantung nomor baru dari peminta.'),('rahasia yang sama dapat memengaruhi akses lebih dari satu akun','Penggunaan ulang memperluas potensi dampak, belum membuktikan penyalahgunaanB.'),('asal, jalur, dan kewenangan tindakan berbeda','Istilah pembaruan tidak menyamakan sumber.'),('gunakan Q sebagai dasar lalu bangun ulang tambahan dari catatan yang diperiksa','CadanganQtersedia, dua paragrafakhir belumada.'),('tautan sempat dibuka, tindakan berikut belum dilakukan, pemeriksaan perlu bantuan','Hanya kejadian yang diketahui dilaporkan, akibat belumdidagnosis.'),('tujuan serta pemasangnya belum terkonfirmasi','QR hanyamedia, pengganti belumdikonfirmasi.'),('jangan setujui permintaan tak dikenal; laporkan dan amankan melalui pengelola','Konfirmasi tambahan tetaprahasia.'),('terbatas pada informasi relevan tanpa rahasia atau data keluarga yang tidak perlu','Kanalbenar tetapmemerlukan pembatasanisi.')],
7:[('Q karena pembaca dapat menemukan informasi tindakan yang diperlukan','Qmemuat5unsur, Ptakhadirtempatjelas.'),('nomor dan panah memberi dua urutan yang berbeda','NomorA1B2C3,panahA-C-B.'),('beri nama atau pola yang jelas dan tampilkan musik bernilai 0','Dua kebutuhan: akses tanpa warna dan seluruh kategori termasuknol.'),('A dengan kredit yang diwajibkan','Abolehpotongdanlaman, Btakbolehpotong, Chanyalatihantertutup.'),('nama Suka Jaya dan tanggal baru yang disetujui','unused'),('jumlah simbol bertunas dan cakupan klaim pada judul','Simbol6tidaksesuai4/6baki; judulsekolahmelampauisumber.'),('tambahkan identitas sumber yang terbaca pada halaman cetak terkait','Tombolinteraktifsendiritidakmenyediakanasalpadakertas.'),('hasil P lebih baik pada uji itu, tetapi pengaruh desain dan bantuan lisan belum dipisahkan','Desaindanbantuanberubahbersama.')],
8:[('46 menit dan melampaui alokasi kegiatan','36+5+5=46, bukanaturanmedis.'),('C–A–B','SkorC4A1B1;seriAsebelumB.'),('hasil Q berbeda, tetapi pengaruh notifikasi, panjang bahan, dan bantuan belum terpisah','Tigaaspekberubahbersama.'),('keuntungan akses malam bercampur dengan penilaian ketepatan laporan','Aksesberbedabukanukuranisi.'),('hentikan penerusan dan bantu mencari pendamping bila diperlukan','Permintaanberhentidandampakdihormati.'),('hasil pembaca uji Q mengikuti langkah, dengan batas empat pembaca','Tujuanpemahamanmemerlukanbukti,tandasukabukanbuktisama.'),('nonaktifkan Putar Otomatis sesuai pengaturan model','Jeda satu pemutaran tidak mengubah kunjunganberikut pada model.'),('pencarian bahan terbantu, kebutuhan akses petunjuk masih perlu ditangani','Capaian dan hambatan akses tersisa dicatat bersama.')]
}
anchors[3][2]=('menghilangkan pembatas sehingga cakupan dan makna berubah','Tidak semua diubah menjadi semua, bertentangan dengan sumber yang membatasi.')
anchors[4][6]=('Q','6 transaksi atas K,L,M yang hanya tiga buku berbeda.')
anchors[6][7]=('A secukupnya setelah ditinjau bersama pendamping','A ringkasan relevan, B/C memuat rahasia atau keluarga yang tak diperlukan.')
anchors[7][4]=('pisahkan foto Rani, teks Nia, diagram koleksi beserta sumbernya, dan tata letak Raka','Pembuat bahan berbeda dari penyusun tata letak.')
for n,cases in anchors.items():
 for case,(answer,reason)in enumerate(cases,1):bind(n,case,1,answer,reason)
# Compute numerical, routing, identity, version and policy outcomes separately.
model('entered-total',4+8,12);model('observed-total',4+6,10)
bind(1,3,2,'masukkan 4 serta 6 yang sudah diperiksa, lalu cocokkan hasil dengan 10','Nilai sumber benar dijadikan masukan pembanding tahap penjumlahan.')
bind(1,3,3,'menyimpan perubahan setelah koreksi','Simpan eksplisit diperlukan; layar10 tidak mengubah simpanan12 sendiri.')
requirements={'A':{'button','display'},'B':{'button','speaker'},'C':{'button','display','speaker'}}
model('all-output-devices',[k for k,v in requirements.items()if {'button','display','speaker'}<=v],['C'])
model('visual-output-required',[k for k,v in requirements.items()if {'button','display'}<=v],['A','C'])
bind(1,7,2,'A atau C','Tanpa bunyi wajib, dua rancangan berlatar layar mencukupi.')
initial={'title':'old','table':'old'};n=dict(initial,title='new');b=dict(initial,table='new')
replaced_file=n.copy();replaced_file=b.copy();model('replace-not-merge',replaced_file,{'title':'old','table':'new'})
combined=dict(n,table=b['table']);model('combine-approved-parts',combined,{'title':'new','table':'new'})
bind(2,1,2,'bandingkan N dan B, masukkan perbaikan yang disetujui ke salinan gabungan, lalu periksa','Salinan lama tidak digabung otomatis oleh model.')
model('approved-release',[k for k,v in {'Draf/V1':False,'Draf/V2':False,'Rilis/V1':True}.items()if v],['Rilis/V1'])
bind(2,2,2,'jalur folder dan status pemeriksaannya','Jalur membedakan dua berkasV1 dan status tidak ditentukan nomor saja.')
original={'text':'old'};export=original.copy();original['text']='new';model('frozen-export',export,{'text':'old'})
bind(2,8,4,'nama berkas, bukan keadaan isi ekspor','Ganti nama tidak menjalankan ekspor ulang.')
parents={'A':None,'B':'A','C':'B','D':None}
def root(k):
 while parents[k]is not None:k=parents[k]
 return k
model('independent-source-roots',sorted({root(k)for k in parents}),['A','D'])
bind(3,1,3,'samakan pertanyaan serta periksa definisi unit hitung','Kunjungan dan orang unik tidak selalu sama.')
schedules=[(3,9,'08.00'),(10,99,'09.00')]
def at(day):return next(value for begin,end,value in schedules if begin<=day<=end)
model('visit-day8',at(8),'08.00');model('visit-day11',at(11),'09.00')
bind(3,2,2,'Q, mulai 09.00','Pada11Juni berlakuQsejak10Juni.')
bind(3,3,3,'belum dapat dipastikan ditunda oleh syarat hujan','Syarat hujan belum diketahui; melukis tetap di aula.')
catalog={'P':{'burung','kota','2026'},'Q':{'burung','hutan','2026'},'R':{'burung','kota','2025'},'S':{'serangga','kota','2026'}}
def search(words):return[k for k,tags in catalog.items()if set(words)<=tags]
model('catalog-all-three',search(['burung','kota','2026']),['P']);model('catalog-two',search(['burung','kota']),['P','R']);model('catalog-old-year',search(['burung','kota','2025']),['R']);model('catalog-empty',search(['burung','kota','malam']),[])
bind(3,4,2,'P dan R','Kedua kartu mempunyai burung dan kota tanpa pembatas tahun.')
bind(3,4,3,'R','Tugas2025memilihR, bukan sekadar tahun terbaru.')
plays={'A':10,'B':10,'C':10};model('play-count',sum(plays.values()),30);model('device-count',len(plays),3)
bind(3,5,2,'3','Tiga kode perangkat berbeda; jumlah orang tidak dicatat.')
model('paper-needed',8*4,32);model('paper-shortfall',8*4-24,8)
bind(3,7,4,'24 lembar cukup untuk 6 kelompok jika masing-masing memakai 4','6×4=24; batas contoh tetap disebut.')
raw=['teras','Teras','T','taman','taman','belum memilih'];mapping={'T':'teras'}
normalized=[mapping.get(v,v.lower())for v in raw];model('normalization',dict(Counter(normalized)),{'teras':3,'taman':2,'belum memilih':1})
def groups(values):return(sum(1<=v<=2 for v in values),sum(3<=v<=5 for v in values))
model('original-bin-counts',groups([1,2,4,5]),(2,2));model('alternative-bin-counts',groups([1,1,3,3]),(2,2));model('grouped-sums-differ',sum([1,2,4,5])!=sum([1,1,3,3]),True)
bind(4,2,3,'1, 1, 3, 3','Dua nilai per rentang, meski jumlah tepat berbeda.')
model('pictogram-values',(2*4+2,4+2),(10,6));model('pictogram-difference',10-6,4);model('pictogram-new-B',6+2,8)
bind(4,3,2,'4','10−6=4, bukan selisih banyak gambar tanpa legenda.')
bind(4,3,4,'B menjadi dua kotak penuh','NilaiB8setara2ikonpenuh×4.')
model('truncated-bars',(6-5,8-5),(1,3));model('source-difference',8-6,2)
bind(4,4,4,'B dua lebih banyak daripada A','Angka8dan6berselisih2, bukanrasio3dari batang terpotong.')
model('clear-and-pending',(5+4+1,2),(10,2));model('possible-rank-change',4+2>5,True)
bind(4,5,3,'belum, dua jawaban kain dapat membuat kain menjadi 6','Dua status belum jelas dapat mengubah peringkat akhir.')
model('same-fraction',F(6,10)==F(12,20),True)
books=['K','K','K','L','L','M'];model('books-vs-transactions',(len(set(books)),len(books)),(3,6));books.remove('K');model('cancel-one-transaction',(len(set(books)),len(books)),(3,5))
bind(4,7,2,'3','KodeunikKLM, kejadian berulang tidak menambahidentitas.')
bind(4,7,3,'transaksi sah menjadi 5, buku berbeda tetap 3','Kmasihmemiliki2transaksisah.')
model('units-cm',[x/10 for x in[50,80,100]],[5,8,10])
bind(4,8,3,'5, 8, 10','mmke cm dibagi10sesuaisatuanmodel.')
# Enumerate graph reachability after edge failures.
edges=[('A','H'),('H','K'),('K','S'),('H','J'),('J','S')]
def path(blocked=()):
 blocked={frozenset(e)for e in blocked};seen={'A'};queue=[['A']]
 while queue:
  trail=queue.pop(0);node=trail[-1]
  if node=='S':return trail
  for a,b in edges:
   if frozenset((a,b))in blocked:continue
   nxt=b if node==a else a if node==b else None
   if nxt and nxt not in seen:seen.add(nxt);queue.append(trail+[nxt])
 return None
model('route-one-break',path([('K','S')]),['A','H','J','S']);model('route-two-breaks',path([('K','S'),('H','J')]),None)
model('single-cut-edges',[list(e)for e in edges if path([e])is None],[['A','H']])
bind(5,1,2,'A tidak lagi mempunyai jalur ke S pada model','Dua cabang masing-masing terputus.')
bind(5,1,3,'A–H','Seluruh ruteAkeSmemakaiAH; cabanglainmasihadapengganti.')
rights={'Nia':{'P'},'Rafi':set()};model('rights-after-group-removal',{k:sorted(v)for k,v in rights.items()},{'Nia':['P'],'Rafi':[]})
bind(5,2,2,'izin langsung P juga perlu ditinjau dan dicabut oleh pengelola','Izinlangsungterpisahmenurutmodeltetapada.')
expiry={'A':7,'B':5,'C':8};grants={'A':{'P'},'B':{'P'},'C':{'Q'}}
def readers(day,doc):return[k for k in expiry if 1<=day<=expiry[k]and doc in grants[k]]
model('P-day6',readers(6,'P'),['A']);model('P-day7-inclusive',readers(7,'P'),['A']);model('Q-day6',readers(6,'Q'),['C'])
bind(5,5,3,'masih memenuhi masa berlaku serta hak P','Batas7ikutditerima menurutkonteks.')
joined={name:choice for code,name in{'X':'Nara','Y':'Bima','Z':'Sita'}.items()for c,choice in{'X':'robotik','Y':'melukis','Z':'membaca'}.items()if code==c}
model('joined-identities',joined,{'Nara':'robotik','Bima':'melukis','Sita':'membaca'})
bind(5,6,2,'belum cukup bila daftar penghubung tetap dibagikan bersamanya','Gabunganinformasi tetap membuka identitas.')
bind(5,7,3,'kemampuan membuka lagi bergantung ketersediaan salinan luring yang belum disebut','Tidakadajanji cacheluringQ pada deskripsi.')
# Security cases use general principles plus the explicit permission and incident facts.
bind(6,1,2,'kode masuk','Rahasia tetap rahasia selama konfirmasiidentitas.')
bind(6,2,3,'B pasti telah disalahgunakan','Potensidampak bukan bukti penyalahgunaanB.')
bind(6,3,5,'baru klaim yang masih perlu dikonfirmasi','Tulisanresmitidakmenggantikanbukti sumber atauizinpengelola.')
bind(6,5,3,'akibat belum diperiksa dan dua kepastian itu melampaui informasi','Tidakmenjaminamanataurusaktanpapemeriksaan.')
bind(6,7,2,'akun pasti sudah berhasil dimasuki','Tidakadacatatanmasukberhasildi konteks.')
bind(6,8,3,'bahan perlu disiapkan ulang agar rahasia benar-benar tidak ikut terkirim','Menutupvisualberbedadenganmenghilangkanteksdalamberkas.')
# Design and wellbeing: unit consistency, explicit license cards, criteria and ranking.
bind(7,2,2,'A–B–C','Pilihgambar sebelumketeranganlalucek kecocokan.')
model('reading-choice-icons',(6/2,4/2),(3,2))
bind(7,3,4,'tiga ikon dan dua ikon','Legenda2jawabanperikonmenyatakan6dan4.')
license_cards={'A':{'crop','class-page','credit'},'B':{'class-page','credit','whole'},'C':{'closed-practice'}}
model('license-compatible',[k for k,v in license_cards.items()if {'crop','class-page','credit'}<=v],['A'])
bind(7,4,3,'bukti untuk A tidak mengizinkan penggunaan C','Kartu terkaitbahan, bukansemuagambar.')
model('sprout-symbol-count',(4,6-4),(4,2))
bind(7,6,4,'Pada pengamatan ini, 4 dari 6 bibit di baki A bertunas.','Cakupanbaki danangka4/6dipertahankan.')
model('activity-with-extras',36+2*5,46)
bind(8,1,3,'angka ditetapkan untuk skenario kelas, bukan bukti kebutuhan universal','Tidakadaangkaanjuranmedisdari soalrekaan.')
scores={'A':1,'B':2,'C':0}
for ev in['C','C']:scores[ev]+=2
scores['B']-=1
model('ranking-scores',scores.copy(),{'A':1,'B':1,'C':4});model('ranking-order',sorted(scores,key=lambda k:(-scores[k],k)),['C','A','B']);scores['A']+=2;model('ranking-after-A',scores,{'A':3,'B':1,'C':4})
bind(8,2,3,'B–A–C','KeadaansebelumtindakanB2A1C0, berbedadariurutanakhir.')
bind(8,2,4,'C tetap pertama, A menjadi 3 dan B 1','Skorterbarumerunutpenambahan2padaA.')
model('access-groups-total',7+3+2,12)
bind(8,5,4,'belum, penerima lain mungkin menyimpan atau meneruskannya','Hapussatusalinantidakmenjaminsemuapenerimaikutterhapus.')
bind(8,6,3,'empat pembaca uji berhasil pada tugas yang dicoba','Batasempatpembaca bukanjaminansemuapengguna.')
bind(8,7,2,'pengguna masih dapat memilih bahan secara manual','Mengubahautoplaytidakmenghapusopsimanualmenurutmodel.')
keys=Counter();media=[];refs=0
for n in range(1,9):
 folder=destination(SUBJECT,n);review=json.loads((folder/'review.json').read_text());media.extend(review['sha256_images'].values());refs+=len(review['sha256_images'])
 keys.update(r['kunci']for r in csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
assert len(set(media))==11 and refs==15
assert sum(EXPECTED_NEW.values())==383 and len(shared)==417
old=json.loads((__import__('build_digital').BACKUP/'before-grade5.json').read_text())['questions']
assert not set(shared)&{int(q['id'])for q in old}
assert not {re.sub(r'\s+',' ',x).strip()for x in stems}&{re.sub(r'\s+',' ',q['prompt']).strip()for q in old}
report={'date':'2026-11-22','status':'passed','scope':'Pengayaan Informatika dan Literasi Digital kelas 5, delapan materi','questions_bound_to_sources':800,'new_items':383,'shared_foundations_unchanged':417,'new_hard_cases':64,'materials':materials,'targeted_checks':checks,'independent_models':models,'key_distribution':dict(keys),'media':{'distinct_images':11,'new_images':8,'question_references':15},'errors':[],
 'editorial_findings_fixed':['Tiga kandidat dasar keamanan yang mempunyai salah ketik P ada diganti soal sedang baru, tanpa mengubah sumber.','Ketersediaan program perekam/pemutar yang sesuai format dinyatakan pada kasus perangkat.','Konteks kepengarangan foto diperjelas menjadi tiga foto yang dipotret Rani agar tidak disangka hanya pembuat pot.','Awal berlaku kartu pada model gerbang dinyatakan hari1, batasakhir termasuk.','Pemutaran otomatis, status pesan, izin, penggantian berkas dan rekomendasi diberi ketentuan model, tidak dianggap universal.'],
 'review_process':['Prompt dan kunci kandidat dasar dibaca; tiga dikeluarkan. Opsi dan pembahasan kasus yang memerlukan perhatian diperiksa lebih lanjut.','Naskah baru ditinjau saat penulisan dan kurasi; perhitungan serta penelusuran terpilih dihitung terpisah.','Seluruh 800 soal, opsi, kunci dan pembahasan ekspor diikat ke sumber; sebelas gambar berbeda dibuka bersama konteks.'],
 'limits':['417 dasar memakai ID bersama dari pengayaan kelas 4, isi tetap; bukan 800 butir baru.','Jalur ini pengayaan Project Pintar, bukan klaim mapel Informatika wajib nasional SD.','Kesulitan editorial belum dikalibrasi peserta atau kisi-kisi lomba tertentu.','Model layanan/izin/rekomendasi bukan jaminan perilaku semua aplikasi.','Angka waktu latihan bukan aturan kesehatan universal; kegiatan didampingi dan mempunyai alternatif tanpa akun pribadi.','Asesmen praktik/proyek serta penilaian proses tetap diperlukan.','Pemeriksaan integritas dan model terpilih tidak menggantikan semua peninjauan semantik atau uji seluruh antarmuka.']}
(HERE/'DIGITAL-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','questions':800,'new':383,'shared':417,'targeted_checks':len(checks),'independent_models':len(models)}))
