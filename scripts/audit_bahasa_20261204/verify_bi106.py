from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-106';p=S/'PLAN.json';plan=json.loads(p.read_text());entries={e['number']:e for e in plan['entries']};checks={}
def ck(n,answer,proof):
 e=entries[n];assert e['action']=='revise'and e['new_options'][e['correct']]==answer,(n,answer,e['new_options'][e['correct']]);checks[str(n)]={'id':e['id'],'answer':answer,'editorial_rationale':proof}
for n,a,d in [
(1,'“Sita, boleh aku pinjam penghapusmu sebentar?”','requests permission for correct object'),
(2,'“Terima kasih sudah membantuku menemukannya.”','gratitude following completed help'),
(5,'“Bu, di meja bundar atau meja persegi?”','image has round and square tabletop'),
(6,'“Boleh aku duduk di sini?”','empty seat does not imply permission'),
(7,'menunggu percakapan selesai, lalu menyampaikan maksudnya dengan sopan','turn-taking'),
(9,'“pukul berapa kita berkumpul?”','missing hour'),
(10,'“Bagaimana kalau kita mencoba congklak?”','invites consideration vs assertion of decision'),
(11,'“Ya, ada apa, Tia?”','acknowledges and invites question'),
(14,'bagian akhir mungkin berisi informasi yang diperlukan untuk menjawab','no guarantee partial context suffices'),
(15,'“Permisi, boleh aku melihat buku di rak ini?”','request rather than location statement'),
(17,'“Sama-sama, Boni.”','reciprocal gratitude response'),
(19,'siapa','asks actor not time/location/count'),
(20,'“Tolong bantu aku menyusun buku-buku ini, ya.”','suitable request'),
(22,'“Terima kasih, aku sudah punya pensil.”','thanks plus refusal'),
(25,'“Halo, mau membaca bersama kami?”','friendly invitation without personal data'),
(26,'“Nek, kapan kita membaca ceritanya?”','time question'),
(28,'dengarkan jawaban Wina, lalu minta giliran menyampaikan pendapat','respect ongoing turn'),
(30,'“Maaf, aku tidak seharusnya menertawakan gambarmu.”','accepts responsibility without blaming friend'),
(32,'“Maksudnya baki P atau baki Q?”','two neighboring trays'),
(34,'“Kedua kartunya sama besar. Yang merah atau kuning?”','both dimensions 300x250, labels red/yellow'),
(37,'“Maaf, aku selesaikan gambar dulu. Nanti kita bermain, ya?”','task now, play later'),
(38,'“Rak atas di lemari P atau Q, Bu?”','two fictional top shelves, intended one unknown'),
(40,'“Bu, di mana latihan akan diadakan?”','only place missing on announcement'),
(41,'“Kapan kamu selesai membaca? Boleh aku meminjamnya setelah itu?”','time and permission'),
(45,'“Kertas kita hanya dua warna. Bagaimana kalau kita memilih rancangan dua warna?”','states limit and proposes alternatives'),
(48,'“Boleh, tunggu sebentar. Aku selesaikan susunan kartu ini dulu.”','acceptance plus clear condition'),
(49,'judul poster yang dimaksud','Taman Pelangi vs Taman Bintang, same theme'),
(50,'“Terima kasih, aku sudah mendapat satu kartu.”','truth plus gratitude, one per person'),
(52,'“Maaf, nomor halamannya berapa?”','only page number unknown'),
(54,'“Bu, tugas P atau Q yang harus saya kerjakan lebih dahulu?”','teacher sets priority'),
(55,'“Boleh aku pinjam penggarismu setelah kamu selesai?”','request after current user finishes'),
(60,'“Bagaimana kalau kita undi siapa yang mulai?”','first player not specified, fair proposed choice'),
(64,'“Apakah kartu B bergambar bintang?”','A no star, C large, B only size candidate'),
(65,'“Permisi, membaca bersama Bu Lita pukul delapan diadakan di mana?”','all event/person/time and missing place'),
(66,'“Apakah satu pita saja cukup, atau kertas dan pita harus dibawa bersama?”','clarifies one option vs both'),
(68,'“Latihannya mulai pukul berapa, dan judul bacaan apa yang dipakai?”','exact missing hour and title'),
(71,'“Bagaimana kalau kita tambahkan judul pada lembar bergambar ini?”','one paper already picture, needs title'),
(72,'“Kita membaca Kamis pukul sembilan di ruang B.”','Wed 9 A → room B → Thu, hour fixed'),
(73,'“Jadi, bintangnya di kotak Q, benar?”',str(set('PQR')-set('PR'))),
(75,'minta perhatian Sela dengan sopan; setelah siap, hadapilah ia dan sampaikan nama permainan','respect communication preference plus convey information'),
(76,'“Aku membaca bagian awal. Perlukah selesai sebelum kegiatan siang, atau boleh setelah sore?”','role fixed, only timing uncertain'),
(79,'“Bu, pukul berapa kegiatan dimulai, dan di mana tempatnya?”','missing time/place not day/event'),
(82,'“Aku belum siap menjadi pembaca utama, tetapi aku bisa membantu menyusun kartu.”','truthful boundary and alternative contribution'),
(85,'“Bu, adakah lembar kecil bersisi kosong yang bisa kami gunakan?”','needs both small and blank side'),
(86,'“Ada perubahan: bermain pukul sembilan, menggambar pukul sepuluh. Membaca tetap pukul delapan.”','image updated 8,10,9'),
(87,'“Awan belum bisa Senin dan baru bisa Selasa setelah pukul empat, jadi bukan pukul tiga.”','3<4; preserve Monday unavailable'),
(89,'“Bu, saya mendengar bukunya dibagikan setelah istirahat. Apakah judulnya Bintang Kecil?”','separate known time from tentative title'),
(90,'“Aku bisa membantu menata gambar sekarang, sementara Cici melanjutkan catatannya.”','free Ani can help Banu before deadline, preserve Cici role'),
(92,'“Bu, berarti kartu harus siap pukul 08.45, lima belas menit sebelum pukul sembilan, benar?”','09:00 −15 min =08:45'),
(96,'“Pada daftar, P untuk cerita hewan dan Q untuk cerita tumbuhan. Maksudmu memilih Q?”','P animal Q plant, confirm choice'),
(98,'“Bu, ini buku A yang berisi latihan hitung. Apakah ini buku yang Ibu maksud?”','plausible candidate not certainty'),
(100,'“Bu, cerita mana yang boleh kubaca sekarang sambil menunggu Kakak untuk cerita satunya?”','asks selection preserves joint reading')]:ck(n,a,d)
assert len(checks)==52
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==plan['retained_proof_sha256'] and r['count']==48
for rec in r['records']:
 n=rec['number'];e=entries[n];q=e['old'];assert e['action']=='retain'and e['id']==rec['id']and e['new_prompt']==q['prompt']and e['new_explanation']==q['explanation']and e['new_options']==[o['option_text']for o in q['options']]
 assert e['new_options'][e['correct']]==rec['answer'] and 'ABCD'[e['correct']]==rec['correct']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
 checks[str(n)]={'id':e['id'],'answer':rec['answer'],'editorial_rationale':rec['reason'],'action':'retain'}
assert len(checks)==100
(S/'UJI-UJARAN.json').write_text(json.dumps(dict(status='passed',count=100,revised_reference_checks=52,retained_editorial_records_verified=48,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Individually checked communication targets and keys; retained items verified exact content and original evidence.',checks=checks),ensure_ascii=False,indent=2)+'\n')
print('100 reviewed checks, 52 revised and 48 retained')
