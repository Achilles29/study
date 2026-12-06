from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-107';p=S/'PLAN.json';plan=json.loads(p.read_text());entries={e['number']:e for e in plan['entries']};checks={}
def ck(n,answer,proof):
 e=entries[n];assert e['action']=='revise'and e['new_options'][e['correct']]==answer,(n,answer,e['new_options'][e['correct']]);checks[str(n)]={'id':e['id'],'answer':answer,'editorial_rationale':proof}
for n,a,d in [
(1,'roti','source third word'),
(2,'Danu','Danu arranges; Sari carries'),
(4,'biru','image adjective color'),
(5,'Kucing','body first word, after title Siang yang Tenang'),
(7,'buku gambar','red cover modifies drawing book not separate object'),
(9,'dua orang: Nina dan Rara','two actors joined by dan'),
(10,'buku','third word in image source'),
(11,'di bawah pohon','image caption exact'),
(14,'membuka','action, other words actor/object'),
(16,'tiga','first sentence states3, second states2'),
(18,'payung','image caption Rafi membawa payung'),
(22,'paket memuat buku serta penggaris','dan includes both objects'),
(24,'menyusun','image underlined empat, preceding menyusun'),
(25,'Edo','Edo umbrella vs Nita bag'),
(27,'bulan','first sentence bulan vs second bunga'),
(29,'membuka buku','first card'),
(31,'Nisa membawa buku. / Riko membawa pensil.','first punctuation boundary after buku'),
(34,'apel lalu pir','image apple then pear'),
(37,'kotak gambar','dalamnya refers to box named before'),
(39,'kucing putih','intact noun adjective, no slash inside words'),
(40,'menggambar bintang','Rani actor after lalu'),
(42,'Kelompok P','image story book label'),
(43,'merah, kuning','word order in source'),
(47,'membuka buku','pencerita aku in second sentence'),
(50,'jumlah anak','tiga to dua, action same'),
(52,'dua buku gambar dan satu buku cerita','2+1=3; correct categories'),
(54,'menata tiga bentuk','before title'),
(55,'berlari di dalam kelas','only explicit prohibition'),
(56,'merah','Nino red; Lala blue'),
(59,'lantai','restore exact word'),
(60,'Kiki mengambil A, Sinta mengambil B','two actors two cards'),
(65,'benda yang diletakkan tiap tokoh saling tertukar','source items book card ribbon -> card ribbon book; actors and places same'),
(66,'buku biru Lina kepada Raka','Lina blue, Raka red, Lina gives her book'),
(67,'cocok; kelompok P tinggal dua kartu dan Q sekarang tiga kartu',str((3-1,2+1))),
(68,'bertemu di awan merah, kemudian ke awan biru','di sana=red cloud; next blue in fictional picture'),
(74,'penghapus, penggaris, dan pensil','two original plus borrowed pencil'),
(77,'kedua petunjuk menunjuk halaman lima',str((4+1,6-1))),
(79,'benda yang dipindahkan Rani berada di kelompok Q','image star P to Q'),
(82,'melihat judul, membaca, kemudian menceritakan isi','before/read/after'),
(83,'empat judul dan dua gambar',str((3+1,2))),
(87,'Siti, Raka, Tono','page-relative left Siti, Raka middle, Tono right'),
(88,'menyiapkan kartu menjadi sesudah membaca, menyimpan kartu menjadi sebelum membaca','both before/after swap'),
(91,'dua lingkaran dan dua bintang',str((2,5-2-1))),
(92,'Rani memperlihatkan pilihan, Lala menemukan judul, lalu Lala menuliskannya','chronology from sebelum then setelah'),
(96,'buku cerita menjadi P dan buku gambar menjadi Q','image expected P/Q, actual Q/P'),
(97,'Fajar','Dita < Fajar < Roni'),
(100,'Nita memberi dua kartu kepada Bimo; Bimo menyimpan satu dan memajang satu','source giver and recipient plus two individual actions')]:ck(n,a,d)
assert len(checks)==47
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==plan['retained_proof_sha256'] and r['count']==53
for rec in r['records']:
 n=rec['number'];e=entries[n];q=e['old'];assert e['action']=='retain'and e['id']==rec['id']and e['new_prompt']==q['prompt']and e['new_explanation']==q['explanation']and e['new_options']==[o['option_text']for o in q['options']]
 assert e['new_options'][e['correct']]==rec['answer'] and 'ABCD'[e['correct']]==rec['correct']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
 checks[str(n)]={'id':e['id'],'answer':rec['answer'],'editorial_rationale':rec['reason'],'action':'retain'}
assert len(checks)==100
(S/'UJI-MEMBACA.json').write_text(json.dumps(dict(status='passed',count=100,revised_reference_checks=47,retained_editorial_records_verified=53,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Individually checked reading, word order, punctuation, reference and text meaning and keys; retained items verified exact content and original evidence.',checks=checks),ensure_ascii=False,indent=2)+'\n')
print('100 reviewed checks, 47 revised and 53 retained')
