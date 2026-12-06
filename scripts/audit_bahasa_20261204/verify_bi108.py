from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-108';p=S/'PLAN.json';plan=json.loads(p.read_text());entries={e['number']:e for e in plan['entries']};checks={}
def ck(n,answer,proof):
 e=entries[n];assert e['action']=='revise'and e['new_options'][e['correct']]==answer,(n,answer,e['new_options'][e['correct']]);checks[str(n)]={'id':e['id'],'answer':answer,'editorial_rationale':proof}
for n,a,d in [
(1,'warnai','visible imperative'),
(2,'pita','PITA label'),
(3,'sesudah bentuk selesai dicocokkan','after = following completion'),
(5,'membaca judul','judul precedes isi'),
(7,'membaca cerita','09.00 in schedule'),
(8,'map Karya','exact label'),
(9,'lembar kosong','must be blank'),
(13,'lantai basah dan tunggu arahan orang dewasa','explicit board warning and wait'),
(14,'penggaris','listed item'),
(15,'draf cerita','exact label'),
(16,'kartu Q','Q has star'),
(17,'gambar tanpa bingkai','tanpa excludes frame'),
(18,'pensil','Selasa book and pencil'),
(19,'bentuk ditambahkan satu per satu','one each time'),
(21,'bagian Q','arrow points to Q'),
(22,'Kirana','source letter order'),
(24,'menulis judul gambar','after selecting drawing'),
(27,'kartu R','small square intersection'),
(30,'ruang cerita','place row'),
(31,'memilih dua bentuk','step2 after finished step1'),
(33,'dua kartu bintang','P group only'),
(36,'kartu S','blank field only S'),
(37,'meminta pemeriksaan guru','between writing title and pajangan'),
(42,'membandingkan susunan dengan contoh','last action'),
(45,'isi daftar bahan','check list before choosing'),
(46,'Rabu','B updated Wednesday'),
(50,'membaca judul kartu','step2'),
(51,'wadah Q','PENSIL vs PENGHAPUS'),
(52,'menurut jadwal, waktu mulai latihan masih sesudah istirahat','describes schedule only'),
(54,'satu kartu segitiga','two circles fulfilled'),
(57,'menggambar satu bintang pada kartu itu','selected blank number2 then one star'),
(61,'Tia menambahkan gambar; Riko menulis judul lalu menambahkan gambar','Tia has1+2; Riko has1; check is4'),
(67,'dua pasangan dapat memperoleh kedua kartu; satu pasangan belum mendapat kartu judul','two title and five image cards; min(2,5)=2 complete sets'),
(70,'R ke Q, lalu Q ke P','fictional paper row reverse via Q'),
(76,'Q masih memerlukan gambar dan R masih memerlukan judul','P both; Q title only; R picture only'),
(79,'P perlu menulis judul terlebih dahulu; Q dapat lanjut mencocokkan gambar','P next2; Q next3'),
(80,'empat judul dan sembilan gambar','2x2 titles,3x3 pics; source reverse types'),
(82,'B dan E','only B and E both Ya'),
(87,'bintang masuk A dengan label Judul, kotak tetap B dengan label Isi','star maps A and Judul; square maps B and Isi'),
(88,'Nina membaca; Sari dan Dito menggambar','two alternatives; Nina reading, Sari different, Dito same Sari'),
(91,'P lengkap, Q belum lengkap','P gains missing picture; Q loses title'),
(92,'Sela, Nisa, Rafi, Dito','Sela < Nisa adjacent Rafi < Dito last'),
(93,'buku tetap perlu dibawa pada Rabu dan Kamis','Wednesday rule explicitly remains plus Thursday same book'),
(96,'Farhan saja','both selection and consent satisfied only Farhan'),
(99,'lihat judul, perhatikan gambar, baca, ceritakan kembali','title < image < read < retell')]:ck(n,a,d)
assert len(checks)==45
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==plan['retained_proof_sha256'] and r['count']==55
for rec in r['records']:
 n=rec['number'];e=entries[n];q=e['old'];assert e['action']=='retain'and e['id']==rec['id']and e['new_prompt']==q['prompt']and e['new_explanation']==q['explanation']and e['new_options']==[o['option_text']for o in q['options']]
 assert e['new_options'][e['correct']]==rec['answer'] and 'ABCD'[e['correct']]==rec['correct']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
 checks[str(n)]={'id':e['id'],'answer':rec['answer'],'editorial_rationale':rec['reason'],'action':'retain'}
assert len(checks)==100
(S/'UJI-PETUNJUK.json').write_text(json.dumps(dict(status='passed',count=100,revised_reference_checks=45,retained_editorial_records_verified=55,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Individually checked instructions, sequence, labels, conditions, updated schedules and textual limits and keys; retained items verified exact content and original evidence.',checks=checks),ensure_ascii=False,indent=2)+'\n')
print('100 reviewed checks, 45 revised and 55 retained')
