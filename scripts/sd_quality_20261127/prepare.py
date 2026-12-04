"""Concrete reviewed edits; no database writes. Preserve identity, option positions and historical scope."""
from pathlib import Path
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1];BACKUP=Path('/root/backups/sd-quality-20261127')
assert not(HERE/'APPLY-RECEIPT.json').exists(),'Already published'
D=json.loads((BACKUP/'before.json').read_text());by={int(q['id']):q for q in D['questions']};changes=[]
def revise(ident,prompt=None,why=None,options=None,status=None,reason=''):
 q=by[ident];r={'id':ident,'old_version':int(q['content_version']),'old_fingerprint':q['fingerprint'],'old_prompt':q['prompt'],'old_explanation':q['explanation'],'old_status':q['status'],'old_options':q['options'],'expected_scopes':q['scopes'],'rights_status':q['rights_status'],'source_note':q['source_note'],'image_json':q['image_json'],'question_difficulty':q['question_difficulty'],'new_prompt':prompt if prompt is not None else q['prompt'],'new_explanation':why if why is not None else q['explanation'],'new_options':options if options is not None else[o['option_text']for o in q['options']],'correct':next(i for i,o in enumerate(q['options'])if int(o['is_correct'])),'new_status':status or q['status'],'reason':reason}
 assert len(set(r['new_options']))==len(q['options'])==4
 assert r['new_prompt']!=q['prompt']or r['new_explanation']!=q['explanation']or options is not None or r['new_status']!=q['status']
 changes.append(r)
revise(91382,prompt='Nilai awal ditetapkan 0 satu kali sebelum pengulangan. Setelah itu, ulangi tiga kali: tambah nilai dengan 1, lalu tampilkan nilainya. Nilai tidak direset di antara putaran. Urutan tampilan ialah ....',why='Mulai dari 0, putaran pertama menambah lalu menampilkan 1. Putaran kedua melanjutkan nilai menjadi 2, dan putaran ketiga menjadi 3. Penetapan awal hanya sekali, sehingga hasil bukan 1, 1, 1.',reason='Penetapan awal ambigu; tegaskan sekali sebelum loop dan keadaan dipertahankan.')
BI={
4134:('Sari hendak membaca cerita, tetapi bukunya masih di dalam tas. Ia harus membuka tas sebelum mengambil buku. Apa yang perlu Sari lakukan lebih dahulu?','Tas harus dibuka agar buku dapat diambil. Setelah buku diambil, barulah Sari dapat membaca ceritanya.'),
4136:('Debu hasil sapuan Ika masih menumpuk di lantai. Ia ingin membuang debu itu ke tempat sampah. Langkah apa yang perlu dilakukan sebelum debu dibuang?','Debu yang masih menumpuk perlu dikumpulkan. Mengambil sapu dan menyapu telah dilakukan, sedangkan menaruh sapu tidak memindahkan debu ke tempat sampah.'),
4140:('Adit mengikuti urutan menanam: mengambil bibit, menggali tanah, lalu menaruh bibit di lubang. Kegiatan apa yang mengawali urutan itu?','Urutan yang diberikan dimulai dengan mengambil bibit, dilanjutkan menggali tanah dan menaruh bibit. Jawaban mengikuti petunjuk pada cerita.'),
4142:('Sita sudah mengambil dan melipat kertas. Ia hendak menghias lipatan itu dengan gambar, tetapi belum mulai menggambar. Apa yang perlu ia kerjakan sekarang?','Menggambar di kertas melanjutkan pekerjaan yang belum dilakukan. Mengambil serta melipat kertas sudah selesai, sedangkan menyimpan karya dilakukan setelah hiasan selesai.'),
4146:('Dara ingin membaca. Ia belum menentukan buku yang akan dipakai. Sebelum membuka halaman dan membacanya, Dara perlu melakukan apa?','Dara perlu memilih buku terlebih dahulu. Membuka dan membaca halaman baru dapat dilanjutkan pada buku yang dipilih.'),
4148:('Kiki sedang mencuci tangan. Keran sudah dibuka dan tangannya sudah basah, tetapi sabun belum dipakai. Langkah mana yang melanjutkan urutan itu?','Memakai sabun merupakan langkah yang belum dilakukan sesudah membasahi tangan. Membuka keran dan membasahi tangan sudah selesai; membilas dilakukan sesudah memakai sabun.'),
4152:('Nara akan makan roti. Ia diminta mencuci tangan dahulu, kemudian mengambil piring, baru makan. Apa yang harus ia lakukan sebelum mengambil piring?','Petunjuk menempatkan mencuci tangan sebelum mengambil piring. Makan roti dilakukan setelah kedua langkah tersebut.'),
4154:('Tas Raka sudah dibuka dan buku sudah diambil. Raka ingin melanjutkan kegiatan untuk mengetahui isi cerita di buku itu. Apa yang perlu ia lakukan?','Membaca cerita melanjutkan tujuan Raka setelah buku tersedia. Membuka tas dan mengambil buku sudah dilakukan, sedangkan menutup buku belum membantu mengetahui isi cerita.'),
4158:('Botol Fani masih kosong. Ia akan mengisi botol, menutupnya, lalu memasukkannya ke tas. Kegiatan mana yang perlu dilakukan pertama?','Botol perlu diisi sebelum ditutup. Setelah terisi dan tertutup, botol dapat dimasukkan ke tas.'),
4160:('Niko sudah mengambil bibit dan menggali lubang tanam. Bibit masih di tangannya. Sebelum menyiram, apa langkah yang melanjutkan pekerjaan Niko?','Bibit perlu ditaruh di lubang yang sudah dibuat. Mengambil bibit dan menggali tanah telah selesai, sedangkan penyiraman mengikuti penempatan bibit.'),
4164:('Lani bersiap keluar rumah. Sepatunya belum dipakai. Ia akan memakai sepatu, mengikat talinya, lalu berjalan ke pintu. Apa awal urutan tersebut?','Memakai sepatu mendahului mengikat talinya. Sesudah itu Lani dapat berjalan ke pintu dan keluar rumah.'),
4166:('Rafi telah memilih buku dan membuka halaman yang ingin dibaca. Ia belum mengetahui isi halaman itu. Kegiatan apa yang perlu dilanjutkan?','Rafi perlu membaca halaman yang sudah dibuka. Memilih buku dan membuka halaman tidak perlu diulang, sedangkan mengembalikan buku menghentikan tujuan membaca.'),
4170:('Hani hendak menuang air untuk diminum, tetapi belum menyiapkan gelas. Apa yang diperlukan sebelum air dituangkan?','Gelas perlu disiapkan sebagai tempat menuang air. Menuang dan minum dilakukan sesudah gelas tersedia; cerita tidak meminta mencuci gelas terlebih dahulu.'),
4172:('Rina sudah mencuci tangan dan mengambil piring. Roti juga sudah tersedia di piringnya. Jika Rina ingin sarapan, kegiatan mana yang belum ia lakukan?','Makan roti merupakan kegiatan yang belum dilakukan untuk sarapan. Mencuci tangan serta mengambil piring sudah selesai, sedangkan menaruh piring bukan tujuan sarapan yang diminta.'),
4176:('Rani ingin menyapu lantai lalu mengumpulkan debu. Sapunya masih tersimpan di gudang. Apa yang perlu ia lakukan terlebih dahulu?','Rani perlu mengambil sapu sebelum dapat menyapu. Mengumpulkan debu dilakukan setelah penyapuan, sedangkan menaruh sapu belum membantu memulai pekerjaan.'),
4178:('Botol Juna sudah terisi dan tutupnya sudah rapat. Juna ingin menyimpan botol itu di dalam tas sebelum berangkat. Langkah berikutnya ialah apa?','Memasukkan botol ke tas memenuhi tujuan menyimpannya di dalam tas. Mengisi serta menutup botol sudah selesai; membawa tas saja belum memasukkan botol ke dalamnya.'),
4182:('Joni hendak melipat kertas lalu menggambar pada lipatan itu. Kertasnya masih di lemari. Kegiatan apa yang perlu dilakukan sebelum melipat?','Kertas harus diambil agar dapat dilipat. Setelah dilipat dan digambar, karya dapat disimpan; kedua kegiatan itu belum menjadi langkah pertama.'),
4184:('Tini sudah memakai sepatu dan mengikat talinya. Ia masih berada beberapa langkah dari pintu rumah. Apa yang perlu dilakukan sebelum keluar melalui pintu itu?','Tini perlu berjalan ke pintu sebelum keluar rumah. Memakai sepatu dan mengikat tali sudah dilakukan.'),
4188:('Dini akan mencuci tangan. Keran masih tertutup dan tangannya belum dibasahi. Sebelum membasahi tangan dengan air keran, apa yang perlu dilakukan?','Keran perlu dibuka agar air dapat mengalir untuk membasahi tangan. Memakai sabun dan membilas merupakan langkah setelah air tersedia.'),
4190:('Nina sudah menyiapkan gelas dan menuang air. Ia ingin minum air yang ada di gelas itu. Kegiatan mana yang melengkapi urutan tersebut?','Minum air melengkapi tujuan Nina setelah air tersedia di gelas. Menyiapkan gelas serta menuang air sudah selesai; mencuci gelas tidak disebut sebagai langkah berikutnya.'),
5668:('Catatan Dini memuat tiga hal: ia berjalan pagi di jalan, lalu membuat kartu di kelas, dan merasa gembira. Pilih tulisan tiga kalimat yang sesuai catatan serta memakai huruf kapital dan tanda titik dengan benar.','Tulisan yang tepat mempertahankan urutan berjalan pagi lalu membuat kartu serta perasaan gembira. Ketiga kalimat diawali huruf kapital dan diakhiri tanda titik.')}
for ident,(prompt,why)in BI.items():revise(ident,prompt=prompt,why=why,reason='Hilangkan pembuka template dan perjelas tujuan/urutan tanpa mengubah opsi atau kunci.')
q=by[54772]
revise(54772,prompt='A: "Which book should I bring: red, blue, or green?"\nB: "Not red. Bring blue if it is here. If there is no blue book, bring green."\nBuku biru tidak tersedia, tetapi buku hijau ada. Buku mana yang harus dibawa A?',why='B melarang buku merah. Buku biru menjadi pilihan pertama jika tersedia; jika tidak, A diminta membawa buku hijau. Karena buku biru tidak tersedia dan buku hijau ada, pilihan pengganti itulah yang sesuai percakapan.',options=['Bawa buku hijau, karena itulah pilihan pengganti saat buku biru tidak tersedia.','Tidak perlu membawa buku, karena buku biru wajib dipakai dalam semua keadaan.','Bawa buku merah, karena warna itu disebut pertama dalam pertanyaan A.','Bawa buku biru dengan menganggapnya tersedia meskipun tidak ditemukan.'],reason='Perbaiki campuran frasa book blue/green; jaga dialog, kondisi dan arti kunci.')
quarantine={18408:'Nilai tempat bilangan220.060tidak sesuai lingkup kelas2; tunggu penempatan/penyusunan ulang yang tepat.',18412:'Operasi panjang memakai bilangan tiga digit dan hasil144di luar paket dasar kelas2; perlu peninjauan jenjang.',18414:'Operasi bilangan negatif dan tanda kurung berlapis tidak sesuai paket kelas2.',18416:'Pola penjumlahan dengan elipsis ambigu; maksud jumlah nilai bilangan atau angka penyusunnya belum dinyatakan.',18430:'Nilai tempat bilangan489.230melampaui lingkup kelas2; perlu peninjauan jenjang.'}
for ident,reason in quarantine.items():revise(ident,status='draft',reason=reason)
math={
18410:('Delapan puluh dua dikurangi dua puluh delapan menghasilkan ....','Kurangi82dengan20menjadi62, lalu kurangi8menjadi54. Pemeriksaan balik54+28=82.',None),
18418:(None,'Jumlahkan7murid di kelas2A dengan6murid di kelas2B:7+6=13murid. Kedua kelompok berbeda sehingga semua murid dihitung sekali.',None),
18420:('Rosa sudah menanam1tanaman obat. Selama4minggu berikutnya, ia menanam3bibit baru setiap minggu. Semua bibit tumbuh dan tidak ada tanaman yang dipindahkan. Berapa jumlah tanaman Rosa sekarang?','Empat kelompok bibit baru masing-masing3memberi3+3+3+3=12tanaman. Tambahkan1tanaman awal, sehingga jumlahnya13.',None),
18422:('Hari ini Sabtu. Sembilan hari sesudah hari ini jatuh pada hari apa?','Tujuh hari sesudah Sabtu kembali Sabtu. Masih ada2hari: Minggu lalu Senin. Jadi9hari sesudah Sabtu adalah Senin.',['Minggu','Senin','Kamis','Jumat']),
18424:('Jarum panjang sebuah jam menunjuk angka9. Jarum pendek berada di antara angka2dan3. Pukul berapakah yang ditunjukkan jam itu?','Jarum panjang pada9menunjukkan45menit. Jarum pendek di antara2dan3berarti sudah lewat pukul2tetapi belum pukul3. Waktunya2.45.',None),
18426:('Makan siang dimulai pukul12.00dan makan malam pukul19.00pada hari yang sama. Berapa lama selang waktunya?','Dari pukul12.00ke19.00berselang19−12=7jam. Kedua waktu berada pada hari yang sama.',['7 jam','6 jam','5 jam','4 jam']),
18428:('[GAMBAR:1]\nBerapa banyak balon pada gambar?','Hitung setiap balon satu kali, termasuk balon yang sebagian tertutup balon lain. Pada gambar ada10balon, sehingga jawabannya10.',None),
18432:('Hasil dari tiga ditambah enam adalah ....','Tiga ditambah enam sama dengan sembilan. Dapat diperiksa dengan melanjutkan hitungan enam langkah dari3hingga9.',None),
18434:('[GAMBAR:1]\nBerapa banyak buah pisang pada gambar?','Gambar menunjukkan6buah pisang dalam satu keranjang. Hitung tiap buah sekali; keranjang tidak termasuk benda yang dihitung.',None),
18436:(None,'Pisahkan7menjadi5dan2. Dari15kurangi5menjadi10, lalu kurangi2menjadi8. Jadi15−7=8.',None),
18438:(None,'Dari11kurangi1menjadi10, kemudian kurangi3lagi menjadi7. Total yang dikurangkan4, sehingga11−4=7.',None),
18440:('Ibu memasak5panekuk untuk sarapan, lalu memasak3panekuk lagi. Berapa panekuk yang dimasak seluruhnya?','Lima panekuk ditambah tiga panekuk menghasilkan delapan:5+3=8. Yang ditanyakan seluruh hasil masakan, tanpa ada panekuk yang dikurangi.',None)}
# Separate numeric units in new prose, while retaining decimal clocks and codes stated in old text.
def prose(t):
 if t is None:return None
 t=re.sub(r'(?<=\d)(?=[A-Za-z])',' ',t);t=re.sub(r'(?<=[A-Za-z])(?=\d)',' ',t)
 return t
for ident,(prompt,why,options)in math.items():revise(ident,prompt=prose(prompt),why=prose(why),options=options,reason='Lengkapi pembahasan; perjelas model/kalimat dan bersihkan teks TypeB bila ada, dengan kunci tetap.')
assert len(changes)==len({e['id']for e in changes})==40
# Bind edits to every existing checked-in import package that contains the affected question.
folders={};source_index=defaultdict(list)if False else{}
for p in (ROOT/'docs/kurikulum').rglob('import-receipt.json'):
 r=json.loads(p.read_text());ids=list(map(int,r.get('question_ids',[])));selected=[(n+1,ident)for n,ident in enumerate(ids)if ident in{e['id']for e in changes}]
 if selected:
  folder=p.parent;folders[str(folder.relative_to(ROOT))]={'receipt':True,'positions':selected}
for rel in ['docs/kurikulum/kelas-01-sd/bank-soal/bahasa-indonesia/01-menyimak-cerita-dan-instruksi','docs/kurikulum/kelas-01-sd/bank-soal/bahasa-indonesia/08-kalimat-pengalaman']:
 rows=list(csv.DictReader((ROOT/rel/'impor.csv').open(encoding='utf-8-sig')));selected=[]
 for i,row in enumerate(rows,1):
  for e in changes:
   if row['soal'].strip()==e['old_prompt']:selected.append((i,e['id']))
 assert selected;folders[rel]={'receipt':False,'positions':selected}
backupfiles=BACKUP/'files';backupfiles.mkdir(mode=0o700,exist_ok=True)
for rel,info in folders.items():
 folder=ROOT/rel;info['csv_sha256']=hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest();info['files']={}
 for p in folder.iterdir():
  if not p.is_file():continue
  dest=backupfiles/p.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
  if not dest.exists():shutil.copyfile(p,dest);dest.chmod(0o600)
  info['files'][p.name]=hashlib.sha256(p.read_bytes()).hexdigest()
  # Do not include original files in the new public report; the hashes bind current edits.
 for number,ident in info['positions']:
  e=next(e for e in changes if e['id']==ident);e.setdefault('packages',[]).append({'folder':rel,'number':number})
plan={'date':'2026-11-27','review_complete':False,'baseline_sha256':hashlib.sha256((BACKUP/'before.json').read_bytes()).hexdigest(),'scope':'Audit bank SD: prioritas laporan, status draft, anomali struktural, pembahasan kosong, bahasa dan satu sumber loop ambigu.','entries':changes,'packages':folders,'preserve_keys_and_option_ids':True,'new_questions':0,'drafts_retained':{'sd_2':120,'sd_5':47},'quarantine_ids':sorted(quarantine),'limits':['Seluruh bank dipindai secara struktural; pembacaan semantik dilakukan terarah, bukan klaim kurasi manual baru seluruh51.683soal aktif.','Riset dan kurikulum membatasi tindakan;47draft lama tidak diaktifkan karena status sumber masih pending_review.']}
(HERE/'REVISION-PLAN.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'prepared':len(changes),'revised_active':sum(e['new_status']=='published'for e in changes),'newly_draft':len(quarantine),'packages':len(folders),'ids':list(e['id']for e in changes)},ensure_ascii=False))
