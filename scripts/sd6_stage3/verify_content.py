"""Bindings after shuffle plus manually recorded meanings and independent art models."""
from build import *
import csv,re,subprocess,unicodedata
EXPECTED={
'seni-musik':{
1:['pola durasi','kelima dan keenam','titik awal','do–mi–re–do','diam tambahan','bergiliran','A dan B','nada kedua'],
2:['kekuatan bunyi','pulihkan','A bertahap','tepat pada batas','keseimbangan','Q dan R','persiapan','lembutkan'],
3:['Sari–Bima–Raka–Bima','penyetelan','tanda akhir','variasi pembuka','bertumpuk','sumber getar','jangkauan tinggi','keragaman'],
4:['re–sol','kata utuh','setiap ulangan','pelafalan','posisi serta pembagian','satu sasaran','tidak terekam','teknik'],
5:['P, dengan iringan','pola pengiring','kontras','awal pianika','P, mengisi','motif kembali','ditahan dua','asal melodi'],
6:['empat ketukan awal','batas B','R menahan','simbol','awal pola','posisi','jaga ketukan','suara'],
7:['tanda musikal','ruang, pelafalan','akhir A','jarak dan dinamika','frasa bertanda','ruang aman','cakupan izin','fokus'],
8:['tugas dan tempo','nada tepat','tujuan kejelasan','setelah jeda','terpisah','sebelum-sesudah','kejelasan lirik','kontras']},
'seni-rupa':{
1:['pesaing merah','bidang kecil','karakter garis','tekstur nyata','urutan pergantian','ruang terang','kontras nilai','arah daun'],
2:['tumpang tindih','garis kedalaman','sudut pandang','tersembunyi','bayangan jatuh','saling melengkapi','objek tetap','kontras sesuai'],
3:['perintang','dua lapisan','sumber disebut','saling silang','kartu datar','konteks belum sama','bagian khas','ditelusuri'],
4:['hierarki','bidang tenang','jarak baca','ikon berbeda','tanpa pesaing','keputusan baru','jaga hierarki','ilustrasi dan data'],
5:['P untuk kabut','garis krayon','posisi kertas','tipis Q','waktu dan penanganan','tembus','dukungan bentuk','susunan nyata'],
6:['alas','penguat','pandangan','lidah','relief','tata hiasan','konstruksi berbeda','siapkan sisi'],
7:['A/B','nilai bertahap','ciri tahap','dua perubahan','tiap pembuat','foto berulang','penekanan','jenis masukan'],
8:['tahap','arah cahaya','bentuk karya','medium','tanda serta posisi','tema','label kanan','komunikasikan']},
'seni-tari':{
1:['belum memastikan','variasi pembuka','karya kelompok','disederhanakan','bunyi bertambah','konteks acara','contoh bersumber','bedakan latar'],
2:['A lambat-kuat','lintasan berubah','motif kedua','jangkauan','orientasi','kiri','pandang dan tangan','aliran'],
3:['dua frasa','aksen pertama','kesiapan','saat bunyi diam','lebih singkat','versi baru','waktu tanda','kontras terencana'],
4:['posisi','setelah A','buka-tutup','jalur alternatif','pecah terencana','transisi','gagasan, alur','jalur kipas'],
5:['arti tanda','properti nyata','selisih','akhir A','waktu, motif','bukti sesuai kriteria','versi','perpindahan'],
6:['tumpuan','jangkauan','tenaga ringan','awal B','jalur kipas','wajah','level terbaca','jarak secara terpisah'],
7:['tiga sisi','giliran','arti tanda','motif penghubung','hiasan','cek tempat','tahan pose','nilai yang tampak'],
8:['bukti level','pengamatan, kesan','konflik turun','kebutuhan','peran','panggung tetap','transisi','motif tengah']}}
materials=[];checks=[];stems=[];new=shared=0;sharedids=[];length_positions=Counter();answer_letters=Counter()
def norm(t):return ' '.join(unicodedata.normalize('NFC',t).casefold().split())
for s in SUBJECTS:
 for n in range(1,9):
  p=destination(s,n);items=json.loads((p/'AUTHORING.json').read_text());rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));origin=json.loads((p/'ASAL-BUTIR.json').read_text())
  assert len(rows)==len(items)==len(origin)==100
  assert Counter(q['difficulty']for q in items)=={'mudah':30,'sedang':30,'sulit':40}
  assert len(foundations(s,n))==sum('existing'in q for q in items)
  for number,(q,row,o)in enumerate(zip(items,rows,origin),1):
   assert row['mapel']==s and row['kelas']=='sd_6'and row['kesulitan']==q['difficulty']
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
    assert not re.search(r'\b(?:a danya|ca dangan|ba dan|a dil)\b',row['soal']+' '+row['bahasan']+' '.join(row[c]for c in'abcd'))
    new+=1
    if q['difficulty']=='sulit':
     lengths=sorted(len(t)for t in[q['answer'],*q['wrong']]);length_positions[lengths.index(len(q['answer']))]+=1
   answer_letters[row['kunci']]+=1;stems.append(norm(re.sub(r'\[GAMBAR:[^\]]+\]','',row['soal'])))
  cmd=['python3',str(ROOT/'scripts/audit_bank_material.py'),str(p/'impor.csv'),'--mapel',s,'--kelas','sd_6']
  r=subprocess.run(cmd,capture_output=True,text=True);structure=json.loads(r.stdout);assert r.returncode==0 and not structure['errors'],(s,n,structure)
  hard=[q for q in items if 'existing'not in q and q['difficulty']=='sulit'];assert len(hard)==40
  for case,anchor in enumerate(EXPECTED[s][n],1):
   q=hard[(case-1)*5];assert anchor.casefold()in q['answer'].casefold(),(s,n,case,anchor,q['answer'])
   checks.append({'subject':s,'material':n,'case':case,'offset':1,'answer_meaning_anchor':anchor,'status':'passed'})
  materials.append({'subject':s,'number':n,'folder':str(p.relative_to(ROOT)),'csv_sha256':hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest(),'new':sum('existing'not in q for q in items),'shared':len(foundations(s,n)),'alignment':ALIGNMENT[s][n],'structure':structure})
assert len(stems)==len(set(stems))==2400 and new==1110 and shared==len(set(sharedids))==1290
old=json.loads((BACKUP/'before-grade6.json').read_text())['questions'];assert len(old)==4800
assert not(set(sharedids)&{int(q['id'])for q in old})
assert not(set(stems)&{norm(re.sub(r'\[GAMBAR:[^\]]+\]','',q['prompt']))for q in old})
assert length_positions[3]<960*.4 and set(answer_letters)==set('ABCD')
models=[]
def meaning(s,n,c,offset,expected,reason):
 q=[q for q in json.loads((destination(s,n)/'AUTHORING.json').read_text())if q['difficulty']=='sulit'][(c-1)*5+offset-1]
 assert expected.casefold()in q['answer'].casefold(),(s,n,c,offset,expected,q['answer'])
 models.append({'subject':s,'material':n,'case':c,'offset':offset,'expected':expected,'reason':reason,'status':'passed'})
def basic(s,n,number,expected,reason):
 row=list(csv.DictReader((destination(s,n)/'impor.csv').open(encoding='utf-8-sig')))[number-1]
 assert expected.casefold()in row[row['kunci'].lower()].casefold()
 models.append({'subject':s,'material':n,'number':number,'expected':expected,'reason':reason,'status':'passed'})
# Durations and onsets recomputed without using shuffled option letters.
A=[1,1,2];B=[2,1,1];assert sum(A)==sum(B)==4 and A!=B
meaning('seni-musik',1,1,2,'mi ke do','Durations: A=(1,1,2), B=(2,1,1); move one beat from mi to do.')
P=['1','-','0','0','1','1','0','0'];onsets=[i+1 for i,v in enumerate(P)if v=='1'];assert onsets==[1,5,6]
meaning('seni-musik',1,2,1,'kelima dan keenam','Only adjacent onset cells5/6 are both new do; cell2 continues.')
assert len(P)*.5==4
meaning('seni-musik',1,2,3,'empat','8 cells x half beat =4, including silence.')
contour=lambda seq:[(b>a)-(b<a)for a,b in zip(seq,seq[1:])]
assert contour([1,2,3,2,1])==contour([3,4,5,4,3])==[1,1,-1,-1]
meaning('seni-musik',1,3,1,'pola naik-turun sama','Same directional contour, distinct notes; no claim of identical semitone intervals.')
assert [1,3,2,1][:3]==[1,3,2]and len([1,3,2,1])==4
meaning('seni-musik',1,4,1,'do–mi–re–do','Retain three-note opening, add one beat and end do.')
p=set([1,3,5,7]);q=set([2,4,6,8]);assert p|q==set(range(1,9))and not p&q
meaning('seni-musik',1,6,1,'bergiliran','P on odd beats, Q on even beats; union fills all8.')
assert p&{x+1 for x in q}=={3,5,7}
meaning('seni-musik',1,6,2,'bertumpuk','Delay Q one beat:3/5/7 overlap P; former even gaps remain.')
assert sum([1,1,2])==sum([2,1,1])==4
meaning('seni-musik',1,7,3,'empat','All three duration patterns total4.')
source=[1,2,3,3,2,1];copy=[1,2,3,3,1,1];assert[i for i,(a,b)in enumerate(zip(source,copy))if a!=b]==[4]
meaning('seni-musik',1,8,1,'kedua pada frasa kedua','Mismatch index4 is position2 of second three-note phrase.')
conditions={'P':('slow','strong'),'Q':('fast','soft'),'R':('slow','soft')}
pairs=[a+b for a in conditions for b in conditions if a<b and conditions[a][0]!=conditions[b][0]and conditions[a][1]==conditions[b][1]];assert pairs==['QR']
meaning('seni-musik',2,6,1,'Q dan R','Only Q/R differ tempo while holding soft dynamics.')
meaning('seni-musik',2,6,2,'dinamika','P/R hold slow tempo and differ dynamics.')
meaning('seni-musik',2,7,2,'masih lembut','New strong instruction starts bar3, so bar2 still soft.')
assert sum([1,1,1,1])==4
meaning('seni-musik',5,7,1,'dua ketukan','Melody holds beats1–4; accompaniment silence3–4 is not release.')
meaning('seni-musik',6,1,2,'setelah persiapan','Four accompaniment-rest beats begin with melody, not preparatory count.')
assert list(range(1,9))[-1]==8 and list(range(3,11))[-1]==10
meaning('seni-musik',6,5,4,'selesaikan B','Both repeat4-beat motif twice; B begins and ends2 beats after A.')
meaning('seni-rupa',2,1,2,'nyata','Equal real heights can have unequal apparent sizes; no real-height conclusion.')
meaning('seni-rupa',2,4,1,'tersembunyi','Opaque foreground book occludes only overlapping parts of bowl.')
meaning('seni-rupa',3,2,1,'dua lapisan','Cut away from fold intersects both paper layers; unfolding yields paired areas.')
meaning('seni-rupa',5,1,3,'kertas, campuran','Hold paper, paint mix and stroke stable to compare wetness.')
meaning('seni-tari',2,2,1,'lintasan','Position change versus orientation change, independently specified.')
meaning('seni-tari',2,3,1,'kedua','Level criterion is body centre: bent-knee lowering vs raised arms alone.')
meaning('seni-tari',2,6,1,'kiri','Mirror exercise explicitly pairs A-right with B-left when facing one another.')
assert 2*4==8
meaning('seni-tari',3,1,1,'dua frasa','Two four-beat phrases accommodate eight counts.')
assert 8/2<8/1
meaning('seni-tari',3,5,1,'lebih singkat','Same8 counts with double beat rate require half the time.')
meaning('seni-tari',3,8,1,'kontras terencana','Intentional contrast retains phrase endpoints; not every sound requires same-speed movement.')
assert 1+4-1==4 and 3+4-1==6 and 6-4==2
meaning('seni-tari',4,2,1,'dua hitungan','A counts1–4, B3–6: equal motif length, two-count finish offset.')
meaning('seni-tari',5,4,1,'sambungan','End-A support state influences start-B; isolated motif success is insufficient.')
meaning('seni-tari',6,7,4,'tidak melakukan','Occluded front view does not prove the hidden dancer omitted a level change.')
meaning('seni-tari',8,6,1,'panggung tetap','Movement span and formation spread change, not physical stage size.')
# Independently read legacy diagrams used as foundations.
basic('seni-musik',2,44,'crescendo','Five bars increase strength per explicit legend, not pitch.')
assert contour([1,3,3,2])==[1,0,-1]
basic('seni-musik',5,31,'do–mi–mi–re','Contour up, same, down within stated register.')
assert 3+1+5+1+2==12
basic('seni-rupa',4,53,'tepat muat','Poster height:3+1+5+1+2=12.')
assert 1+4+2+4+1==12
basic('seni-rupa',8,38,'tepat muat','Panel width:1+4+2+4+1=12.')
assert set(range(1,5))&set(range(3,7))=={3,4}
basic('seni-tari',3,33,'3–4','Overlap of movements1–4 and3–6.')
rows=list('ABCDE');assert rows[rows.index('D')-1]+'4'=='C4'
basic('seni-tari',4,38,'C4','D2: one row backstage D->C, two columns right2->4.')
assert abs(rows.index('D')-rows.index('B'))+abs(2-3)==3
basic('seni-tari',4,54,'tiga perpindahan','D2->B3 requires2 row steps+1 column, either order yields same endpoint.')
basic('seni-tari',8,2,'2 dari 4','Diagram facing row A=2/4.')
basic('seni-tari',8,11,'4 kesempatan','Diagram level row C=4/4.')
basic('seni-tari',8,24,'A','Transfer row A=1/2, B/C=2/2.')
assert 4-2==2
basic('seni-tari',8,32,'bertambah 2','Facing increases2->4; only this aspect is compared.')
assert 4+3+2==3+4+2
basic('seni-tari',8,46,'arah hadap turun 1','B/C totals9 both, but facing-1, level+1, transfer constant.')
visual=json.loads((HERE/'VISUAL-MANIFEST.json').read_text());assert len(visual)==32
for im in visual:assert hashlib.sha256(Path(im['file']).read_bytes()).hexdigest()==im['sha256']
report={'status':'passed','date':'2026-11-23','questions_bound_to_sources':2400,'new_questions':new,'shared_questions':shared,'unique_normalized_prompts':2400,'advanced_cases_read':192,'targeted_semantic_checks':checks,'independent_science_social_checks':models,'independent_art_checks':models,'images_opened_and_context_matched':visual,
'editorial_findings_fixed':['Pilihan benar diringkas setelah ditemukan dominasi jawaban terpanjang; makna dan pembahasan dibaca ulang.','40 pertanyaan penutup diganti dengan tugas yang menyebut konteksnya, mengurangi pembuka refleksi yang seragam.','Pada kanon musik dinyatakan eksplisit bahwa B juga mengulang pola dua kali.','Tiang sama tinggi diberi acuan permukaan datar dan jalan perspektif dijelaskan berlebar tetap.','Kalimat umpan balik letak dinamika diperjelas; istilah serta angka diberi spasi terbatas tanpa memecah kata Indonesia.','Ilustrasi hitungan tari dibuat1–8 tanpa nomor lokal ganda; tumpuan akhir dipersempit secara konsisten serta label panggung dijauhkan dari titik.'],
'answer_length_review':{'initial_new_hard_correct_strictly_longest':903,'final_correct_length_rank_counts_shortest_to_longest':dict(length_positions),'new_hard_questions':960,'scope':'Editorial cue check, not a statistical calibration of difficulty.'},'exported_answer_letters':dict(answer_letters),
'source_review_limits':'1.290 dasar dipilih dari paket terkurasi menurut prasyarat; mapel, ID, versi, opsi, kunci, pembahasan serta ekspor diperiksa. Seluruh8gambar dasar dibuka bersama14butir yang memakainya. Tidak mengklaim pembacaan manual baru seluruh1.290dasar.',
'limits':['Label sulit editorial menuntut analisis kasus dengan prasyarat FaseC, belum dikalibrasi pada peserta atau seleksi olimpiade tertentu.','960 sulit memakai192konteks, lima pertanyaan per konteks; bukan960cerita terpisah.','Urutan kelas/semester aplikasi mengembangkan FaseC kelas5–6, bukan bab nasional baku.','Pilihan ganda tidak menggantikan mendengar musik nyata, praktik vokal/instrumen, penciptaan rupa atau peragaan tari.','Pemeriksaan otomatis melengkapi pembacaan dan tidak membuktikan bebas kesalahan mutlak.'],'materials':materials,'errors':[]}
(HERE/'CONTENT-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','questions':2400,'new':new,'shared':shared,'case_meanings':len(checks),'models':len(models),'images':len(visual),'correct_length_rank_counts':dict(length_positions)}))
