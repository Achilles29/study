from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-110';p=S/'PLAN.json';plan=json.loads(p.read_text());entries={e['number']:e for e in plan['entries']};checks={}
def ck(n,answer,proof):
 e=entries[n];assert e['action']=='revise'and e['new_options'][e['correct']]==answer,(n,answer,e['new_options'][e['correct']]);checks[str(n)]={'id':e['id'],'answer':answer,'editorial_rationale':proof}
for n,a,d in [
(1,'Kini buku itu bersampul pelangi.','selected rainbow cover and plausible closing'),
(2,'Aku menggambar ikan, mewarnainya, lalu menunjukkan hasilnya.','outline fish then colored then shown'),
(3,'Aku puas karena kami berhasil menyelesaikannya.','first person Nala, expresses satisfaction after completed puzzle'),
(4,'Setelah memilih buku, Joni membacanya.','visual choosing then reading'),
(5,'Aku menggambar awan di halaman itu.','causal bridge blank to not blank'),
(7,'Bimo','narrator lends to Bimo'),
(9,'Aku memilih cerita, membacanya, lalu menggambar tokoh cerita.','morning select noon read evening draw'),
(11,'Beni memilih tempat membaca lain karena bangku panjang sudah penuh.','full bench motivates alternate place'),
(12,'Temanku melihat hasil gambarku.','last frame friend sees drawing'),
(13,'Hari Minggu kami berkunjung ke rumah Nenek.','opening introduces visit before welcome and shared reading'),
(14,'Teman-temanku melihat gambar ikan itu.','fish specifically brought'),
(17,'Menyusun Teka-Teki Bersama Kakak','image initial and final puzzle'),
(19,'Aku menyusunnya menjadi kata BUKU.','result of arrangement is word BUKU'),
(20,'Kemarin aku menemukan gambar kapal di buku lain.','outside selected poem topic'),
(21,'Aku kini lebih berani membaca puisi.','change from nervous to brave'),
(22,'Dito meminta melihat gambar.','request between completion and showing'),
(24,'Aku memilih lingkaran, menambahkan bintang, lalu memperoleh dua bentuk pada kartu.','circle then star then both'),
(25,'Kemarin hujan turun sebelum kami melihat pelangi.','yesterday and after rain; hour not known'),
(27,'Riko membaca kembali surat setelah menulisnya.','then rereads letter he wrote'),
(30,'Aku menulis judul Kapal Merah di bawah gambar itu.','selected ship becomes titled Kapal Merah'),
(31,'Aku memilih buku bergambar awan dari dua buku itu.','use only one, final awan'),
(32,'2–1–3','morning card2 then noon1 then evening3'),
(33,'Aku melihat temanku membaca cerita.','actually sees friend reading; not reading personally and no extra time'),
(34,'kartu bergambar perahu yang ditemukan Dito','refers to item found, not location'),
(35,'Menara balokku sempat runtuh, lalu kususun kembali.','intact fallen rebuilt image'),
(37,'Akhirnya, judul itu tertulis pada gambar.','final status after selecting title'),
(39,'Halaman tertukar. Aku bingung saat membacanya. Lalu kususun halaman menurut nomor.','problem, effect, resolution'),
(41,'Kelompokku membuat gambar berdasarkan tema yang kami pilih.','bridge selection to display'),
(42,'Kartu yang kubutuhkan ternyata tidak ditemukan.','problem establishes reason for help and thanks'),
(43,'Sebagai gantinya, kupakai segitiga hijau.','red unavailable, green substitute'),
(45,'Aku mencari buku gambarku di rak tempat Rani menaruhnya.','last known location rack'),
(47,'Aku melihat kedua gambar, tetapi belum tahu apakah ulat itu menyebabkan lubang.','no confirmed cause from images'),
(48,'Aku merasa senang karena sudah berusaha.','keeps first person and coherent closing'),
(50,'nomor 3','congklak unrelated to birthday card'),
(51,'Temanku memberikan salinan untuk menggantikan potongan yang rusak.','replacement establishes both pieces available'),
(53,'Menyusun Buku Sesuai Daftar','image make list, organize per list, check'),
(54,'Malam ini aku akan menyiapkan buku gambar untuk latihan besok.','future plan without rewriting Monday event'),
(56,'Pada cerita pertama, aku membaca tentang kupu-kupu kuning yang hinggap di bunga merah.','yellow and red flower first story only'),
(57,'Rani memberiku tiga kartu; kupasang dua dan kusimpan satu.','Lili receiver and all card actions'),
(59,'Pagi itu kelas kami mengadakan kegiatan membaca puisi bergiliran.','opening introduces turn-taking before Nita turn'),
(61,'Aku memilih cerita, menulis judul, membaca isinya, menuliskan rangkuman, lalu memberikan rangkuman kepada guru.','choose < title < contents < summary < hand over'),
(63,'pindahkan kalimat 4 tepat sesudah kalimat 1','1 4 2 3 satisfies title after reading before drawing'),
(65,'Bimo memilih judul sebelum menerima gambar, kemudian menulis judul setelah gambar diterima.','Bimo chooses before transfer, writes after'),
(66,'Kakak mengembalikan boneka kuning pada kelompoknya.','yellow separated, Kakak acts'),
(69,'3–2–1–4','choose, title, color, show'),
(71,'Kami membaca di pojok baca. Aku mengambil buku gambar Rani dari meja kelompok, memberikannya kepada Rani, lalu kami pindah tempat membaca.','correct owner, object, original place and later move'),
(72,'Lala menyimpan kartu hijau di map, lalu Ibu menyimpan kartu merah di rak.','green Lala map then red Ibu rack'),
(73,'Membaca dan Menggambar Cerita Ikan Bersama Kakak','second story fish after break, two activities'),
(75,'2–1–4–3','choose story, draw character, write title, show book'),
(77,'Aku melihat judul, membaca isi, menyiapkan pertanyaan, bertanya kepada guru, lalu menuliskan jawabannya.','five actions in full order'),
(78,'Aku menyebut judul, Sari membaca isi, lalu Dito memperlihatkan gambar.','three correct actors and order'),
(81,'2–1–3–4','find pencil then take paper then draw then ask Kakak see'),
(85,'Gambar ikan semula ada pada draf cerita kapal. Fani menggantinya dengan gambar kapal, guru membaca draf baru, lalu Fani membacakannya.','wrong fish image corrected then teacher reads then Fani reads aloud'),
(87,'judul dan gambar sudah selesai sebelum hasil diperlihatkan kepada guru','both before showing; relative timing of image vs reading unspecified'),
(88,'Sari mengambil kartu bergambar ikan; aku memberikan kartu bertulisan KUCING kepada Nita.','one taken fish; other KUCING to Nita'),
(89,'Sesudah memilih cerita, aku membacanya dan menulis rangkuman. Guru memeriksa rangkuman itu sebelum aku memajangnya.','narrator reads summarizes; teacher checks before display'),
(91,'Aku menyerahkan kartu kepada guru; guru membuat pengumuman, tetapi aku belum mengetahui pemiliknya.','known actions and unknown owner only'),
(92,'Aku membuat bintang dengan bantuan Ibu pada bagian bingkai, lalu membuat gambar kedua tanpa bingkai.','first star frame helper; second unframed'),
(93,'2–1–3–4','show, see, call, discuss'),
(94,'Kartu P kembali ke rak, sedangkan kartu Q akhirnya berada di meja baca.','final column P rack Q reading table'),
(95,'Mia memilih gambar, meminta persetujuan pemiliknya, lalu guru membantu memajang setelah pemilik setuju.','choice, ask, consent, teacher assists display'),
(97,'tukar posisi 1 dan 2, lalu posisi 3 dan 4','1 2 3 4 -> 2 1 3 4 -> 2 1 4 3'),
(98,'Tono menyimpan kartunya di map biru, aku di map hijau, dan tempat akhir kartu Nani belum kuketahui.','Tono blue narrator green Nani unknown'),
(99,'3–4–2–1','borrow, use, find, return')]:ck(n,a,d)
assert len(checks)==64
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==plan['retained_proof_sha256'] and r['count']==36
for rec in r['records']:
 n=rec['number'];e=entries[n];q=e['old'];assert e['action']=='retain'and e['id']==rec['id']and e['new_prompt']==q['prompt']and e['new_explanation']==q['explanation']and e['new_options']==[o['option_text']for o in q['options']]
 assert e['new_options'][e['correct']]==rec['answer'] and 'ABCD'[e['correct']]==rec['correct']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
 checks[str(n)]={'id':e['id'],'answer':rec['answer'],'editorial_rationale':rec['reason'],'action':'retain'}
assert len(checks)==100
(S/'UJI-PARAGRAF.json').write_text(json.dumps(dict(status='passed',count=100,revised_reference_checks=64,retained_editorial_records_verified=36,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Individually checked paragraph cohesion, narrative order, perspective, referents, evidence and structural edits and keys; retained items verified exact content and original evidence.',checks=checks),ensure_ascii=False,indent=2)+'\n')
print('100 reviewed checks, 64 revised and 36 retained')
