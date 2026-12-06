from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-112';p=S/'PLAN.json';plan=json.loads(p.read_text());entries={e['number']:e for e in plan['entries']};checks={}
def ck(n,answer,proof):
 e=entries[n];assert e['action']=='revise'and e['new_options'][e['correct']]==answer,(n,answer,e['new_options'][e['correct']]);checks[str(n)]={'id':e['id'],'answer':answer,'editorial_rationale':proof}
for n,a,d in [
(2,'Kakak membantu menutup kardus yang diisi Bimo.','panel2 closure after Bimo puts books'),
(5,'Ibu memberi ide warna setelah melihat gambar kucingku.','Irfan shows unfinished cat picture and mother gives idea'),
(6,'buku tentang awan','new book chosen, not returned old book'),
(7,'Potongan hilang, Beni meminta bantuan, lalu potongan ditemukan.','problem, request help, found in box'),
(8,'Aku bertanya kepada Kakek, dan Kakek mengatakan itu pohon mahoni.','grandfather source, Lita not reading label'),
(9,'Sela memilih gambar bunga, menambahkan judul, lalu memperlihatkan hasil kepada Ibu.','image flower selection then title then mother sees'),
(12,'Riko tidak ingat nama tokoh dongeng.','first obstacle memory, father helps locate'),
(13,'Mira melihat kupu-kupu sungguhan di halaman.','inaccurate: only reads illustrated story'),
(14,'Membaca Buku Karya Paman','central reading book authored by uncle'),
(18,'Doni mengumpulkan kartu kedua anak.','Nisa plus Doni own cards'),
(19,'kelinci','checkmark rabbit'),
(22,'Bibi membacakan bagian pembuka.','after Nino chooses stars story'),
(24,'2–1–3','morning preparation, noon performance, thanks afterward'),
(25,'Burung membantu kelinci dengan mengulang bagian awal lagu.','bird repeats forgotten opening'),
(26,'kartu angka','teacher reveals number cards'),
(29,'Tono memilih gambar, mengurutkannya bersama teman, lalu memakainya untuk bercerita esok hari.','choose then organize with friend then use tomorrow'),
(31,'Arum kehilangan halaman terakhir dan Ibu membantunya mencari di map.','one page absent and found after help in folder'),
(32,'Aku memberikan satu gambar kepada Nenek dan menyimpan gambar yang lain.','Lusi first person both actions'),
(34,'Jihan mencari di rak atas, mendengar petunjuk Kakak tentang rak bawah, lalu menemukan dan membaca buku.','initial search upper, new info lower, find and read'),
(35,'Sinta memasang kepingan yang ditemukan ke bagian gambar yang kosong.','panel2 insert missing triangle'),
(39,'Mila dan Ibu membaca jadwal, melihat gambar kapal lebih dulu di museum, lalu melihat patung.','three phases, ship before statue'),
(40,'Dito memilih sampul awan, lalu menempatkan judul di bawah awan atas saran Ibu.','cloud cover selected then placement advice'),
(41,'Halaman terlepas, Ayah membantu menyusunnya kembali, dan Tia bisa melanjutkan membaca.','problem loose page, help, reading resumes'),
(43,'Rana menambahkan sayap kanan, lalu sayap kiri, kemudian memperlihatkan kupu-kupu lengkap.','page-right only first, both second, show last'),
(45,'Fina menyukai cerita pertama, Ibu memilih cerita kedua.','audience asks preference, not seat'),
(46,'Ardi belum menemukan pensil, mendapat pinjaman dari Rina, menyelesaikan gambar, lalu mengembalikannya.','missing own pencil, borrowed Rina, draws then returns'),
(47,'Rara membaca di pojok baca; kegiatan Tio setelah menerima buku tidak disebutkan.','both receive, only Rara later action known'),
(50,'Nuri menulis nama dan Indra membuat gambar bunga.','paired roles per table'),
(52,'Ringkasan Pelangi siap hari ini; ringkasan Bintang akan dibawa besok.','two books, current vs planned tomorrow'),
(53,'Giliran yang dipanggil saat itu adalah giliran Sari, bukan Nino.','Sari called first'),
(54,'Setelah Ayah membawa kartu judul, Dila menaruhnya di tengah gambar.','Dila pictures then Ayah delivers title then Dila places'),
(55,'Kelompok belum serempak; guru mengulang hitungan agar latihan dapat dilanjutkan.','cause not synchronized; restart count'),
(57,'Kepiting bersembunyi pada akhir cerita; tidak ada informasi tentang kejadian sesudahnya.','ending hides, no later text'),
(60,'Nenek memilih dan menandai halaman; esok Rani membawa buku, lalu Nenek membacakan halaman tersebut.','grandmother selects and marks then next day Rani brings, grandmother reads'),
(61,'Rani menyerahkan dan menerima kembali buku merah sebelum Bimo menyerahkan buku biru.','Rara witnesses red transfer, Bimo witnesses red return before blue'),
(64,'Guru mengingatkan tanda yang sudah dibuat Rafi, bukan memilihkan halaman baru.','old blue marking recalled; no new page'),
(65,'Mila membuat bunga dan memberikannya kepada Ibu. Aku membuat rumah dan menyimpannya.','narrator Kakak makes keeps house, Mila creates and gives flower'),
(67,'Bu Guru meminta Fina membaca lebih pelan dan jelas; setelah mengulang, temannya dapat mengikuti.','slow but clear, peer follows'),
(68,'Lala membaca sebelum menggambar; Ayah memilih judul sebelum gambar Lala selesai.','two partial constraints only, cross-time unknown'),
(72,'Tia dan Wati menyiapkan judul bersama; Banu tetap membuat gambar.','Wati finished checking then helps Tia, Banu unchanged'),
(73,'Gambar merah dipamerkan pagi; gambar kuning baru diperlihatkan sore setelah judulnya diperbaiki, komentar penonton belum diketahui.','red morning; yellow title issue then correct then show, comments absent'),
(75,'Buku Ibu kembali dari Sasa kepada Dina, lalu kepada Ibu; buku milik Sasa dipinjamkan kepada Adik.','two books and owner chains distinct'),
(76,'tukar posisi peristiwa 1 dan 3 sehingga menjadi 2–1–3–4','must receive replacement before use; find original after practice'),
(78,'Bintang kehilangan kilau, mendapat kata penyemangat dari Bulan, lalu berani tampil saat mengingat kata itu.','fiction problem help bravery, no brightness claim'),
(81,'Dini awalnya membaca kapal, Raka membaca burung, lalu mereka bertukar buku.','exchange explains Dini bird summary'),
(83,'Kira bertopi cokelat tampil dahulu; Kiko bertopi putih tampil setelah menerima kartu perannya dari guru.','role-card problem and contrasting hats and sequence'),
(85,'3–1–4–2','yesterday morning3 noon1 evening4 today morning2'),
(86,'Bintang digambar pada buku merah, sedangkan buku biru dipinjam Sari lalu kembali tanpa gambar tambahan.','red sketch, blue read return'),
(89,'Lani mewarnai gambar bulan dengan warna putih dan dibantu Ibu menambahkan judul; gambar bunga merah Ibu belum selesai.','Lani white moon, mother red flower unfinished, title help'),
(90,'Naya menitipkan bukunya kepadaku. Aku menyerahkannya kepada Bima, lalu Bima mengembalikannya kepada Naya.','switch narrator to Sari, owner Naya unchanged'),
(92,'menggambar, mewarnai dengan bantuan Kakak, menulis judul, memperlihatkan kepada Nenek','yesterday evening, this morning, noon, evening'),
(93,'Raka menulis awal, Sita menulis akhir, lalu Nino menerima buku; tugas tambahan Nino belum diketahui.','diagram Raka->Sita->Nino, no further task'),
(97,'Perahu merah Nino berpindah ke kartu baru, perahu biru Adik tetap di kartu asal; Adik memperlihatkan keduanya.','red Nino moves after damage, blue unchanged, sibling shows both'),
(99,'Keping merah tidak tersedia, jadi ia menerima keping kuning berbentuk sama dari Paman.','unavailable red, same shape yellow substitution'),
(100,'Lala meminjam buku Sabtu, menyerahkannya kepada Nenek Minggu sore, mendengar Nenek membacakan Minggu malam, lalu membawa buku pulang Senin pagi.','combine Saturday borrow, Sunday afternoon hand, Sunday night grandmother reads, next morning Monday returns home')]:ck(n,a,d)
assert len(checks)==55
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==plan['retained_proof_sha256'] and r['count']==45
for rec in r['records']:
 n=rec['number'];e=entries[n];q=e['old'];assert e['action']=='retain'and e['id']==rec['id']and e['new_prompt']==q['prompt']and e['new_explanation']==q['explanation']and e['new_options']==[o['option_text']for o in q['options']]
 assert e['new_options'][e['correct']]==rec['answer'] and 'ABCD'[e['correct']]==rec['correct']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
 checks[str(n)]={'id':e['id'],'answer':rec['answer'],'editorial_rationale':rec['reason'],'action':'retain'}
assert len(checks)==100
(S/'UJI-CERITA-ULANG.json').write_text(json.dumps(dict(status='passed',count=100,revised_reference_checks=55,retained_editorial_records_verified=45,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Individually checked story retelling, chronological relationships, narrative perspectives, role, source and missing details and keys; retained items verified exact content and original evidence.',checks=checks),ensure_ascii=False,indent=2)+'\n')
print('100 reviewed checks, 55 revised and 45 retained')
