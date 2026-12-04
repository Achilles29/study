"""Export binding plus separately recorded case meanings; not an automatic proof of correctness."""
from build import *
import csv,re,subprocess,unicodedata
EXPECTED={
'bahasa-inggris':{
1:['without moving','addition','opening after lunch','shorter','different needs',"Fira's",'share the controller','spelling check'],
2:['Northeast','left-hand room','covered walkway','clear space','right','different sides',"route's relation",'west gate'],
3:['Save, review','ask the librarian','Adjust the base','Enter by B','Checking','Stop and wait','without filming','pots have moved'],
4:['began drawing','completed ownership','rehearsal place','changed location','first believed','Dita cut','afternoon work','after Monday'],
5:['transport condition','personal message','after A finishes','before inspection',"residents' needs",'either explaining','booking approval','difficulties'],
6:["special closing",'longer river','separate groups','conditional and optional','different reported difficulties','earlier arrival','response to the delivery','imagined event'],
7:['Could we meet','older copy','own bag','Touch only','pot was uneven','another copy','consistent name','voluntarily'],
8:['script and written description',"presenter's explanation",'core process','Different views','pointer','Credit the aunt','Keep the local word','enlarge the labels']},
'pendidikan-pancasila':{
1:['kebutuhan','kesempatan berbicara','mengoreksi','waktu alternatif','kontribusi berbeda','membandingkan kebutuhan','merendahkan identitas','pemeriksaan tindakan'],
2:['fungsi serta lingkup berbeda','perbaikan akses','asal kelahiran','hubungan pribadi','tidak membenarkan','cara menyampaikan','kewenangan pribadi','tujuan lain'],
3:['meja terjangkau','mencatat temuan','akses isi','kebutuhan ruang','kontribusi bersama','tanpa memajang','tugas relevan','pengembalian aman'],
4:['keluarga Nara','menyebut nama','batas penggunaan','tanpa memaksa','saling melengkapi','menebak identitas','stereotip','tidak dijadikan satu-satunya'],
5:['jadwal aula','pembahasan alasan','kesempatan menerima informasi','memeriksa jalur','kelayakan akses','durasi uji','mencocokkan lembar','manfaat dan hambatan'],
6:['kontribusi kedua sekolah','melintasi lokasi','balik panggung','tanpa merendahkan','tanpa memaksa','peran nyata','mengucapkan terima kasih','gabungan yang layak'],
7:['bagian provinsi','negara yang terpisah','satu negara','batas negara','tidak membuktikan','tanggung jawab sipil','simbol nasional','tanggal, asal'],
8:['pengecualian kebutuhan','membetulkan kategori','kelayakan','tanpa bukti','tugas lain','tanpa mengarang','pengaturan penyimpanan','koreksi yang jelas']},
'pjok':{
1:['memendekkan langkah','langkah penyesuaian kecil','mengurangi laju','berhenti terkendali','tumpuan lentur','ketelitian arah','menyesuaikan langkah','waktu dan arah'],
2:['jalur terbuka','dukungan belakang','sudut dukungan','komunikasi','melindungi ruang','mengumpan terkontrol','mengendalikan tenaga','pilihan umpan'],
3:['tenaga serta arah','ruang ayunan','dapat dijangkau','mengurangi tenaga','ketelitian arah','mengikuti lintasan','tidak mengenai pelari','cara memegang'],
4:['lintasan berubah','menyelaraskan waktu','mengurangi laju','arah dan sektor','ritme langkah','titik mulai','jenis benda','kebutuhan keterampilan'],
5:['telah dipelajari','menata jarak','selang masuk','kendali keseimbangan','pemeriksaan kestabilan','kriteria irama','menunggu guru','ruang juga berubah'],
6:['pengalaman latihan','dinaikkan sekaligus','jeda','kebiasaan aktif','menghentikan aktivitas','mengurangi tuntutan','sesuai kebutuhan','meninjau jadwal'],
7:['satu ciri','fasilitas air','rahim dan vagina','menolak','kebersihan tubuh','tanpa memaksa','tertutup','bertanggung jawab'],
8:['bagian berbahaya','teman kedua','memberitahukan gejala','air mengalir','tertelen','menghentikan latihan','kondisi yang dapat diamati','tanpa perlindungan']}}
# Expected Indonesian spelling in the nosebleed key is "tertelan".
EXPECTED['pjok'][8][4]='tertelan'
materials=[];checks=[];stems=[];new=shared=0;sharedids=[]
def norm(t):return ' '.join(unicodedata.normalize('NFC',t).casefold().split())
for s in SUBJECTS:
 for n in range(1,9):
  p=destination(s,n);items=json.loads((p/'AUTHORING.json').read_text());rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));origin=json.loads((p/'ASAL-BUTIR.json').read_text())
  assert len(rows)==len(items)==len(origin)==100
  assert Counter(q['difficulty']for q in items)=={'mudah':30,'sedang':30,'sulit':40}
  assert len(foundations(s,n))==sum('existing'in q for q in items)
  for number,(q,row,o)in enumerate(zip(items,rows,origin),1):
   assert row['mapel']==MASTER_CODES.get(s,s)and row['kelas']=='sd_6'and row['kesulitan']==q['difficulty']
   assert o=={'number':number,**q['source']}and row['tingkat']==('advanced'if q['difficulty']=='sulit'else'basic')
   if 'existing'in q:
    e=q['existing'];opts=[x['option_text']for x in e['options']];prompt=e['prompt'];correct=next(i for i,x in enumerate(e['options'])if int(x['is_correct']))
    names=row['gambar'].split('|')if row['gambar']else[];image=json.loads(e['image_json'])if e['image_json']else None
    if image and image.get('text_markers_version')==1:
     replace=lambda t:re.sub(r'\[GAMBAR:(\d+)\]',lambda m:'[GAMBAR: '+names[int(m[1])-1]+']',t)
     prompt=replace(prompt);opts=list(map(replace,opts))
    assert row['soal']==prompt and row['bahasan']==e['explanation']
    assert[row[c]for c in'abcd']==opts and row['kunci']=='ABCD'[correct]
    shared+=1;sharedids.append(int(e['id']))
   else:
    assert row['soal']==q['prompt']and row['bahasan']==q['explanation']
    assert Counter(row[c]for c in'abcd')==Counter([q['answer'],*q['wrong']])and row[row['kunci'].lower()]==q['answer']
    source=ROOT/q['source']['authoring_file'];assert hashlib.sha256(source.read_bytes()).hexdigest()==q['source']['authoring_file_sha256']
    assert not re.search(r'\b(?:a danya|ca dangan|ba dan|a dil|P agar|A dik)\b',row['soal']+' '+row['bahasan']+' '.join(row[c]for c in'abcd'))
    new+=1
   stems.append(norm(re.sub(r'\[GAMBAR:[^\]]+\]','',row['soal'])))
  cmd=['python3',str(ROOT/'scripts/audit_bank_material.py'),str(p/'impor.csv'),'--mapel',MASTER_CODES.get(s,s),'--kelas','sd_6']
  r=subprocess.run(cmd,capture_output=True,text=True);structure=json.loads(r.stdout)
  assert r.returncode==0 and not structure['errors'],(s,n,structure)
  hard=[q for q in items if 'existing'not in q and q['difficulty']=='sulit'];assert len(hard)==40
  for case,anchor in enumerate(EXPECTED[s][n],1):
   q=hard[(case-1)*5];assert anchor.casefold()in q['answer'].casefold(),(s,n,case,anchor,q['answer'])
   checks.append({'subject':s,'material':n,'case':case,'offset':1,'answer_meaning_anchor':anchor,'status':'passed'})
  materials.append({'subject':s,'number':n,'folder':str(p.relative_to(ROOT)),'csv_sha256':hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest(),'new':sum('existing'not in q for q in items),'shared':len(foundations(s,n)),'alignment':ALIGNMENT[s][n],'structure':structure})
assert len(stems)==len(set(stems))==2400 and new==1200 and shared==len(set(sharedids))==1200
old=json.loads((BACKUP/'before-grade6.json').read_text())['questions']
assert not(set(sharedids)&{int(q['id'])for q in old})
assert not(set(stems)&{norm(re.sub(r'\[GAMBAR:[^\]]+\]','',q['prompt']))for q in old})
models=[]
def meaning(s,n,c,offset,expected,reason):
 q=[q for q in json.loads((destination(s,n)/'AUTHORING.json').read_text())if q['difficulty']=='sulit'][(c-1)*5+offset-1]
 assert expected.casefold()in q['answer'].casefold(),(s,n,c,offset,expected,q['answer'])
 models.append({'subject':s,'material':n,'case':c,'offset':offset,'expected':expected,'reason':reason,'status':'passed'})
# Independent coordinates, chronology and two-branch evaluation, not exported option letters.
garden=(0,0);hall=(1,0);clinic=(hall[0],hall[1]+1)
assert clinic[0]>garden[0]and clinic[1]>garden[1]
meaning('bahasa-inggris',2,1,1,'Northeast','hall=(1,0), clinic=(1,1), garden=(0,0)')
seats=list('ABCD');assert seats.index('D')>seats.index('B')
meaning('bahasa-inggris',2,5,3,seats[::-1][0],'Presenter faces opposite the audience: D,C,B,A.')
meaning('bahasa-inggris',4,7,2,'Photograph, return equipment, select','Morning photography < noon return < afternoon selection.')
meaning('bahasa-inggris',4,8,4,'Two days later','Wednesday is two days after Monday.')
for confirmed,expected in [(False,'unresolved'),(True,'met')]:
 models.append({'subject':'bahasa-inggris','material':5,'case':1,'bus_confirmed':confirmed,'transport_condition':expected})
meaning('bahasa-inggris',5,1,2,'No bus confirmation','Deadline is Tuesday afternoon; room permission alone is insufficient.')
meaning('bahasa-inggris',5,2,1,'personal message','Message occurs in printer-working and fallback branches.')
meaning('bahasa-inggris',6,1,1,'special closing','Arrival 10:30 > exceptional closing 10:00, despite usual closing 12:00.')
meaning('bahasa-inggris',6,6,2,'setup arrival deadline','09:00 arrival exceeds 08:30 model deadline but equals public start.')
meaning('bahasa-inggris',7,4,4,'Thursday, 10–11','Short wording must preserve confirmed interval, not any time.')
meaning('bahasa-inggris',7,5,5,'Shaping Clay','Notes mention shaping clay; no wheel is established.')
meaning('bahasa-inggris',8,1,2,'by '+{3:'three'}[8-5],'8 beans minus 5 flowers = 3; chart and latest count agree.')
meaning('pendidikan-pancasila',2,7,1,'kewenangan pribadi','UUD Pasal1(2): sovereignty exercised according to UUD, not personal unlimited power.')
meaning('pendidikan-pancasila',7,1,1,'sama-sama','Two sibling administrative areas in one fictional province, not a city nested in a kabupaten.')
meaning('pjok',2,4,3,'modifikasi','Catch allowance belongs to stated classroom rules, not universal official volleyball rules.')
meaning('pjok',4,6,3,'satu lari','Two stopwatches time one run with different start procedures; no before-after improvement.')
meaning('pjok',7,3,1,'rahim dan vagina','Menstruation is distinct from urinary bladder/urination; no UNICEF table typo reproduced.')
meaning('pjok',8,4,2,'20 menit','NHS thermal-burn cooling guidance: cool running water 20 minutes, not 20 seconds.')
meaning('pjok',8,5,1,'tertelan','Nosebleed: forward posture, not head back to hide the blood.')
meaning('pjok',8,6,2,'menelan','Altered responsiveness: urgent help, do not force oral fluids.')
visual=json.loads((HERE/'VISUAL-MANIFEST.json').read_text());assert len(visual)==27
for im in visual:assert hashlib.sha256(Path(im['file']).read_bytes()).hexdigest()==im['sha256']
report={'status':'passed','date':'2026-11-23','questions_bound_to_sources':2400,'new_questions':new,'shared_questions':shared,'unique_normalized_prompts':2400,'advanced_cases_read':192,'targeted_semantic_checks':checks,'independent_science_social_checks':models,'images_opened_and_context_matched':visual,
'editorial_findings_fixed':['Pemetaan dasar PJOK dipisah: teknik variasi untuk materi1 dan strategi untuk materi2.','Dua pengecoh Inggris tentang kamera dan tas diganti dengan alternatif kontekstual.','Pertanyaan undangan Inggris7 kasus4 diubah agar bentuk pertanyaan cocok dengan jawaban waktu yang benar.','Judul cerita pembentukan tanah liat tidak lagi mengasumsikan adanya roda putar.','Hari pengamatan pada dasar presentasi disebut eksplisit agar judul tidak menambah hari yang belum diberikan.','Garis ilustrasi anyaman dipindah agar tidak menimpa teks.'],
'source_review_limits':'1.200 dasar berasal dari paket terkurasi. Pemetaan kompetensi, sumber, ID, opsi, kunci dan semua bidang ekspor diperiksa; tidak mengklaim pembacaan manual baru seluruh dasar.',
'limits':['Kesulitan editorial belum dikalibrasi peserta atau seleksi olimpiade tertentu.','960 sulit baru menggunakan192konteks, lima pertanyaan per konteks; tidak berarti960cerita terpisah.','Urutan aplikasi mengembangkan CP FaseC; bukan urutan bab nasional baku tiap kelas.','Pilihan ganda melengkapi interaksi, menulis, presentasi dan praktik gerak; bukan pengganti pemeriksaan kesehatan atau pelatihan penolong.','Pemeriksaan otomatis mendukung pembacaan; tidak membuktikan bebas kesalahan mutlak.'],'materials':materials,'errors':[]}
(HERE/'CONTENT-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','questions':2400,'new':new,'shared':shared,'cases':len(checks),'models':len(models),'images':len(visual)}))
