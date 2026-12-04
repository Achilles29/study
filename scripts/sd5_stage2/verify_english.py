"""Check source/export binding, option keys, scoped coverage, and selected finite interpretations."""
from pathlib import Path
from collections import Counter
import csv,json,hashlib,re,subprocess
from build_english import load,ROOT,HERE,destination
from english_images import decorate

checks=[];materials=[];prompts=[]
items_by_material={}
for n in range(1,9):
 folder=destination('bahasa-inggris',n)
 items=load(n);decorate(n,items)
 assert items==json.loads((folder/'AUTHORING.json').read_text())
 items_by_material[n]=items
 rows=list(csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
 assert len(rows)==100 and Counter(r['kesulitan']for r in rows)=={'mudah':30,'sedang':30,'sulit':40}
 by_prompt={q['prompt']:q for q in items}
 for row in rows:
  assert row['mapel']=='bahasa-inggris'and row['kelas']=='sd_5'
  source=by_prompt[row['soal']]
  assert row[row['kunci'].lower()]==source['answer']
  assert {row[k]for k in'abcd'if k.upper()!=row['kunci']}==set(source['wrong'])
  assert source['explanation']==row['bahasan']
  assert not re.search(r'\b(?:pilihan|jawaban|opsi) (?:pertama|kedua|ketiga|keempat)\b',row['bahasan'],re.I)
  assert not row['soal'].startswith(('Dengarkan:','Dini bercerita:'))
  prompts.append(row['soal'])
 for case in range(1,11):
  assert Counter(q['difficulty']for q in items if q['source']['case']==case)=={'mudah':3,'sedang':3,'sulit':4}
 result=subprocess.run(['python3',str(ROOT/'scripts/audit_bank_material.py'),str(folder/'impor.csv'),'--mapel','bahasa-inggris','--kelas','sd_5'],capture_output=True,text=True,check=True)
 audit=json.loads(result.stdout);assert not audit['errors']
 review=json.loads((folder/'review.json').read_text())
 for name,digest in review['sha256_images'].items():assert hashlib.sha256((folder/'gambar'/name).read_bytes()).hexdigest()==digest
 materials.append({'number':n,'folder':str(folder.relative_to(ROOT)),'questions':100,'source_and_key_matches':100,'structure':audit,'sha256_csv':hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest()})
assert len(prompts)==len(set(prompts))==800

def bind(n,needle,prefix,detail):
 candidates=[q for q in items_by_material[n]if needle in q['prompt'].split('\n\n')[-1]]
 assert len(candidates)==1,(n,needle,len(candidates))
 q=candidates[0];assert q['answer'].startswith(prefix),(needle,q['answer'])
 checks.append({'material':n,'question_sha256':hashlib.sha256(q['prompt'].encode()).hexdigest(),'expected_answer':q['answer'],'reason':detail,'status':'passed'})
assert 2*10==20 and 5*2*10==100 and(15*60+15)-(14*60+45)==30
bind(1,'How much practice is stated for one school day?','Twenty minutes.','Dua sesi × 10 menit = 20 menit.')
bind(1,'Which total is supported for Monday to Friday only?','One hundred minutes.','Lima hari × 20 menit = 100 menit; Sabtu tidak diketahui.')
bind(1,'Which day gives more time between art ending','Friday.','Jumat 30 menit, Selasa 15 menit sebelum bus berangkat.')
bind(1,'What is the earliest of these actions','Having breakfast.','Konteks diperjelas: pemeriksaan serta pemilihan buku terjadi saat berkemas setelah sarapan.')
bind(2,'order from shortest to tallest','Tono, Rafi, Jaya.','Relasi Tono < Rafi < Jaya bersifat transitif.')
bind(2,'small cottage with a brown roof','C.','Irisan ukuran kecil serta atap cokelat hanya C pada tiga pondok yang dideskripsikan.')
bind(2,'Why is that unclear?','Two listed objects are red.','Kotak makan dan botol sama-sama merah; satu ciri warna belum unik.')
bind(3,'Can we say the top of this map is north?','No, north is not marked.','Acuan atas pada gambar tidak otomatis arah utara.')
bind(3,'Which phrase leaves the amount of water','As directed by the teacher.','Petunjuk takaran merujuk guru; tidak dikarang sebagai jumlah pasti.')
bind(4,'How many seeds were planted in these pots?','Three.','Tiga pot × satu benih = tiga benih.')
bind(4,'Which claim is not supported?','The teacher personally found the card.','Orang yang mengembalikan tidak otomatis dinyatakan penemu kartu.')
bind(4,'Does packing the book on Thursday','No, returning happened Friday.','Berkemas dan pengembalian merupakan kejadian berbeda.')
bind(5,'Can Wednesday be called fully confirmed now?','No,','Syarat semua hadir belum dipenuhi informasi ketersediaan Cici.')
bind(5,'Is the later game already confirmed?','No,','Rencana meminta waktu baru belum sama dengan persetujuan sepupu.')
bind(5,'Which statement confuses a condition','“The park is definitely closed','Rencana cadangan tidak membuktikan kondisi penutupan sudah terjadi.')
assert len({'comic','story1','story2'})==3
bind(6,'one comic twice and two different stories','Three.','Pengulangan satu judul komik tidak menambah judul berbeda.')
bind(6,'time from East Pier to Market Pier?','No,','Waktu perjalanan penuh tidak menentukan masing-masing ruas.')
bind(6,'exact calendar date of the deadline','No,','Hari sekolah terakhir memerlukan kalender sekolah, bukan selalu tanggal terakhir bulan.')
bind(7,'Which sentence describes the difference correctly?','B has one more pocket','Tiga kantong dikurangi dua = satu.')
bind(7,'Why is “It feeds her every morning”','It reverses who feeds whom.','Penggantian pronomina harus mempertahankan pelaku serta penerima tindakan.')
bind(7,'Which change would make the paragraph falsely report completion?','Replace the plan','Kegiatan yang masih direncanakan tidak boleh dinyatakan selesai.')
assert {'Monday'}&{'Monday','Tuesday'}&{'Monday'}=={'Monday'}
bind(8,'Which day suits all three','Monday.','Irisan ketersediaan Lani, Bimo, dan Cika ialah Senin.')
bind(8,'Can we conclude Cika is unavailable','No,','Konfirmasi Senin tidak membuktikan penolakan Selasa.')
bind(8,'Does Eka\'s suggestion prove the base is uneven?','No,','Usul memeriksa dugaan penyebab bukan hasil pemeriksaan.')
bind(8,'Which progress report is accurate now?','The model is complete','Model selesai; label dan pemeriksaannya belum selesai.')
report={'date':'2026-11-20','status':'passed','scope':'Bahasa Inggris kelas 5: delapan materi','source_bound_questions':800,'materials':materials,'targeted_checks':checks,'errors':[],
 'limits':['Pemeriksaan struktur dan jangkar terpilih tidak menjamin semua penafsiran semantik.','Label kesulitan editorial belum diuji empiris atau disamakan dengan kisi-kisi lomba tertentu.','Pilihan ganda menguji keputusan membaca/menulis serta respons dialog; praktik lisan, menyimak, dan tulisan bebas tetap diperlukan.']}
(HERE/'ENGLISH-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','questions':800,'materials':8,'targeted_checks':len(checks)}))
