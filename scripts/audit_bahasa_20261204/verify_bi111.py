from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-111';p=S/'PLAN.json';plan=json.loads(p.read_text());entries={e['number']:e for e in plan['entries']};checks={}
def ck(n,answer,proof):
 e=entries[n];assert e['action']=='revise'and e['new_options'][e['correct']]==answer,(n,answer,e['new_options'][e['correct']]);checks[str(n)]={'id':e['id'],'answer':answer,'editorial_rationale':proof}
for n,a,d in [
(1,'Ada tiga buku di meja.','image three books'),
(3,'Ada empat pot pada rak.','four pictured pots'),
(6,'Bima menganggap bagian akhir cerita lucu.','reported laughter indicates personal amusement, not count'),
(8,'catatan Q','Q Dita comfort vs P time'),
(10,'Ada ikan merah dan ikan putih.','two red one white visible, feelings not visible'),
(12,'Lomba gambar dijadwalkan hari Sabtu.','announcement day Saturday'),
(13,'Kakak menganggap ceritanya lucu, sedangkan Adik menganggap akhirnya sedih.','individual contradictory subjective responses both allowed'),
(16,'Lani meminjam dua buku pada Senin.','Lani Monday 2 in table'),
(18,'Dika membawa buku gambar.','explicit recorded item'),
(20,'Panjang pita 20 sentimeter.','measurement card numeric 20 vs beauty opinion'),
(22,'Danu berharap kegiatan Selasa menyenangkan.','hope explicit, not schedule or universal reaction'),
(24,'mengukur panjang kedua bingkai dengan cara yang sama','checkable length claim requires comparable measurements'),
(30,'Pagi adalah waktu membaca yang paling nyaman bagiku.','comfort is personal comment'),
(32,'Kartu A mempunyai tiga bentuk, kartu B dua bentuk.','counts recorded independent of appeal'),
(33,'Nia menyukai petualangan, Fikri menyukai hewan; pilihan Rina belum diketahui.','two stated individual preferences, third absent'),
(34,'Judul Pelangi tercantum, sedangkan judul Ikan tidak lagi tercantum.','updated list adds Pelangi removes Ikan'),
(38,'Terlihat tiga bintang dan dua lingkaran; Adik menilai bintang paling menarik.','three stars two circles and source Adik'),
(39,'Pita P lebih panjang daripada Q; Wawan menilai Q paling cantik.','12 > 10, shorter Q chosen'),
(43,'Kartu awan memuat satu gambar lebih banyak daripada kartu bunga.','3 - 2 = 1; separate subjective preference'),
(44,'Menurut Tia, dongeng P sangat lucu; aku belum membacanya.','Sari only hears Tia, no own reading'),
(45,'perasaan semua pembuat karya','image supports count four and shapes but not feelings'),
(52,'Pada Senin tertulis SERU dan pada Kamis ASYIK; waktu penggantian belum diketahui.','two observations only; time of change unknown'),
(54,'Kartu bintang dipindah dari P ke Q; Danu merasa susunan baru lebih mudah dibaca.','image P->Q; Danu subjective'),
(58,'Apakah pohon dan bunga terlihat pada ilustrasi?','verify existence in picture rather than preferences'),
(60,'alasan setiap anggota lain memilih cerita masing-masing','only Tono gives reason; counts known'),
(61,'Pernyataan Rani sesuai gambar; pernyataan Bimo adalah penilaian pribadi.','P four Q three; attraction subjective'),
(64,'Dua teman mengubah pilihan; alasan yang disebutkan hanya penilaian Nia.','Nia and Wina change, Dito and Raka same, only Nia reasons'),
(65,'Kedua ulasan menyebut tokoh Sari, tetapi berbeda dalam menilai akhir cerita.','shared character facts, differing evaluations'),
(67,'Keduanya memilih biru, tetapi hanya Riko yang menyatakan alasannya.','identical choice not identical motivation'),
(69,'Label menyebut lima, hasil pemeriksaan empat; menarik adalah penilaian Rani.','label5 actual pictured4 and opinion Rani'),
(70,'Penilaian pembaca dalam catatan berbeda, jadi klaim setiap pembaca tidak didukung.','two find funny one confusing contradicts universal confusion'),
(73,'Catatan A menunjukkan pilihan anggota; pilihan B belum dicatat, dan Fira menilai cerita bulan menarik.','B explicitly unrecorded not zero and Fira personal'),
(75,'Tulisan guru melaporkan ucapan Tia, bukan kesepakatan semua murid.','reported utterance does not endorse claim'),
(76,'Kelas lebih tenang pada ketiga kegiatan; penyebabnya belum dapat dipastikan dari catatan itu saja.','images and reading silently simultaneous'),
(77,'buku P memiliki lebih banyak halaman daripada Q','P count absent, Q 24, star visible, preference stated'),
(81,'Menurut laporan Edo, Dita menilai gambar kapal indah; aku belum melihatnya.','Dita original, Edo reports, Rani no own view'),
(82,'Pada papan baru karya bintang berpindah ke baris bawah; Sari menilai susunan baru lebih rapi.','star top middle to bottom middle, others fixed'),
(83,'Panjang cerita dan keberadaan gambar sama-sama berbeda, jadi penyebabnya belum dapat dipisahkan.','two differing factors; speed not sole image effect'),
(84,'Rani melihat Bima membawa map biru, Danu melihat map biru di meja; siapa yang menaruhnya belum pasti.','neither saw Bima place it'),
(87,'Perkiraan Q sesuai gambar; perkiraan P tidak sesuai.','three stars and three circles equal'),
(89,'daftar nama tokoh yang benar-benar disebut dalam kedua cerita, memakai cara hitung yang sama','check named characters in both actual texts'),
(92,'P tercatat dipinjam pada Selasa; tempat Q pada Selasa belum diperiksa, dan Dafa menilai rak bawah lebih rapi.','P newest record, Q absent newer check, opinion source'),
(93,'Ganti kalimat kedua menjadi “Menurut Rini, cerita kelinci paling menarik.”','first sentence reports activity, replace generalization only'),
(96,'Jumlah gambar bintang berkurang satu, pelaku perubahan belum diketahui; penjaga kelas menilai papan siang lebih rapi.','three to two; no witnessed cause, opinion source'),
(97,'P lebih panjang menurut pengukuran, tetapi Lusi mendapat kesan P lebih kecil dari gambar di dalamnya.','12 versus10 length, subjective impression based on contents'),
(99,'Keduanya menghitung enam karya, tetapi Rafi memilih gambar pohon dan Sari memilih gambar kapal.','same count6, different tree vs boat opinions')]:ck(n,a,d)
assert len(checks)==46
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==plan['retained_proof_sha256'] and r['count']==54
for rec in r['records']:
 n=rec['number'];e=entries[n];q=e['old'];assert e['action']=='retain'and e['id']==rec['id']and e['new_prompt']==q['prompt']and e['new_explanation']==q['explanation']and e['new_options']==[o['option_text']for o in q['options']]
 assert e['new_options'][e['correct']]==rec['answer'] and 'ABCD'[e['correct']]==rec['correct']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
 checks[str(n)]={'id':e['id'],'answer':rec['answer'],'editorial_rationale':rec['reason'],'action':'retain'}
assert len(checks)==100
(S/'UJI-FAKTA.json').write_text(json.dumps(dict(status='passed',count=100,revised_reference_checks=46,retained_editorial_records_verified=54,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Individually checked observations, judgments, attribution, scope, conflicting evidence and causal uncertainty and keys; retained items verified exact content and original evidence.',checks=checks),ensure_ascii=False,indent=2)+'\n')
print('100 reviewed checks, 46 revised and 54 retained')
