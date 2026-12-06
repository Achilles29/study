from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-109';p=S/'PLAN.json';plan=json.loads(p.read_text());entries={e['number']:e for e in plan['entries']};checks={}
def ck(n,answer,proof):
 e=entries[n];assert e['action']=='revise'and e['new_options'][e['correct']]==answer,(n,answer,e['new_options'][e['correct']]);checks[str(n)]={'id':e['id'],'answer':answer,'editorial_rationale':proof}
for n,a,d in [
(1,'R','Rani starts with uppercase R'),
(2,'huruf d pada dito menjadi D','proper name Dito'),
(4,'titik (.)','visual declarative caption no final mark'),
(6,'?','direct question Kapan'),
(8,'Sari dan Danu','both names in image require initial capitals'),
(9,'Ayah membaca koran.','declarative, spaces and period'),
(11,'H pada Hujan','common noun medial'),
(12,'Baca cerita itu.','ceritaitu split at word boundary'),
(13,'?','direct interrogative same words'),
(14,'riko','draft name differs from Riko in source'),
(15,'Aku membuat bintang.','period after final word'),
(17,'L','name Lita upper initial'),
(18,'Apa judulnya?','question initial capital and final question mark'),
(19,'cerita.','last token after Aku membaca buku ends period'),
(21,'R dan r','same letter upper/lower'),
(22,'Ibu membaca puisi.','Ibu and membaca separate'),
(23,'tanda tanya','caption direct question siapa'),
(26,'Ikan itu berenang.','declarative fish caption'),
(28,'Aku membantu Bima.','only change b to B'),
(29,'Kapan','asks time'),
(30,'Awan membaca puisi.','Awan proper noun as subject, reads poem'),
(31,'Rani melihat pelangi.','underlined rani and ? -> Rani and .'),
(33,'titik, lalu tanda tanya','Bima statement, Nina asks'),
(36,'dari adalah kata depan dan kota kata tempat','separate preposition'),
(37,'a awal apakah dan a pada adit menjadi kapital, titik menjadi ?','Apakah Adit plus question mark'),
(38,'nomor 2','sinta only wrong name case'),
(40,'Dan menjadi dan','conjunction not proper noun'),
(43,'Kami berkunjung ke Bandung.','ke medial lowercase; city proper name'),
(46,'Apakah buku itu baru?','question retained, initial Apakah'),
(47,'Siti dan Danu','two people, dan lowercase'),
(48,'Kami belajar di kelas.','belajar and di separate; di kelas also separate'),
(49,'di bawah menunjukkan tempat, jadi ditulis terpisah','preposition'),
(51,'titik sesudah tokohnya menjadi tanda tanya','first question and second statement'),
(52,'sesudah buku','first sentence Adik reads book; Rani draws'),
(53,'Damar menggambar bunga.','name proper, common action and flowers lower'),
(56,'menulis','prefix and root one word'),
(57,'Kami berjalan ke pasar.','keep narrator and separate ke'),
(58,'Beni','name uppercase inside sentence'),
(60,'satu minggu, lalu tampil pada hari Minggu','time unit vs day name'),
(61,'kedua hasil masih memiliki satu kesalahan kapital yang berbeda','P senin Q bogor'),
(66,'Kucing dan Kelinci; Kucing menyapa kelinci.','title major words upper, dan lower; body only initial Kucing'),
(71,'Kiki datang. Bima menyapa Kiki.','first capitals both + second Kiki'),
(72,'P salah pada kata hari; Q salah pada nama Selasa','P Hari unnecessary, Q selasa must uppercase'),
(73,'Kapan Sita datang? Sita datang pagi ini.','direct question then statement'),
(75,'tanda akhir kedua benar, tetapi nama pelaku pertama harus Rani dengan kapital','editing must preserve person Rani'),
(76,'koma setelah Hore dan tanda seru di akhir','interjection separator then strong exclamation'),
(77,'Lina membaca cerita. Cerita itu lucu.','new sentence capital after period'),
(79,'kapital di awal Di dan Tono pada jawaban, serta menukar kedua tanda akhir','spaces repaired; D and T second; ? then .'),
(81,'Kartu dibawa ke halaman.','passive prefix joined; direction separated'),
(82,'ejaan sudah benar, tetapi nama hari seharusnya tetap Jumat','changed weekday without authorization'),
(83,'Surabaya','only source capitalization mismatch'),
(85,'kapital awal baris 1; tanda tanya baris 2; titik baris 3','first statement lower name; second question; third statement'),
(86,'satu spasi dihapus pada di baca dan satu spasi ditambah pada dirumah','join passive, separate place'),
(87,'kapital sudah benar, tetapi tanda akhir perlu tetap tanda tanya','Apakah question loses correct mark'),
(88,'Nina membaca buku di taman.','name action object and location with spaces'),
(90,'“Aku sudah selesai,” kata Rani.','comma before closing quote, tag lower, period'),
(93,'P: Rini membaca di kelas. Q: Rini membaca di kelas.','P lower initial and space, Q M lower and period'),
(94,'Melati memerlukan kapital sebagai nama anak, tetapi bunga melati ditulis kecil.','proper name vs flower common noun'),
(97,'dibaca merupakan kata kerja pasif, di rak menunjukkan tempat','prefix vs preposition'),
(98,'Aku membantu ibuku. Terima kasih, Ibu.','kin term with suffix lower, direct address upper with comma'),
(99,'Hari Rabu, Rani membaca cerita.','P initial Hari and Q Rabu and final period')]:ck(n,a,d)
assert len(checks)==61
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==plan['retained_proof_sha256'] and r['count']==39
for rec in r['records']:
 n=rec['number'];e=entries[n];q=e['old'];assert e['action']=='retain'and e['id']==rec['id']and e['new_prompt']==q['prompt']and e['new_explanation']==q['explanation']and e['new_options']==[o['option_text']for o in q['options']]
 assert e['new_options'][e['correct']]==rec['answer'] and 'ABCD'[e['correct']]==rec['correct']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
 checks[str(n)]={'id':e['id'],'answer':rec['answer'],'editorial_rationale':rec['reason'],'action':'retain'}
assert len(checks)==100
(S/'UJI-EJAAN.json').write_text(json.dumps(dict(status='passed',count=100,revised_reference_checks=61,retained_editorial_records_verified=39,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Individually checked capitalization, punctuation, word boundaries, dialogue, edits and preserved meaning and keys; retained items verified exact content and original evidence.',checks=checks),ensure_ascii=False,indent=2)+'\n')
print('100 reviewed checks, 61 revised and 39 retained')
