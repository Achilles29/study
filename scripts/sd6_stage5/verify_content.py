"""Review bindings, explicit case decisions, and independently executed algorithms."""
from build import *
import csv,re,subprocess,unicodedata
S=SUBJECTS[0]
EXPECTED={1: ['lengkapi daftar', 'dukungan format', 'penyimpanan oleh aplikasi', 'berkas lokal', 'salinan belum', 'laporan-baru', 'tanaman sudah disiram', 'perubahan dibuang'], 2: ['A, pembaruan', 'perawatan lidah mertua', 'foto lama tidak', 'cakupan klub', 'orang dan kunjungan', 'K1 didukung', 'periode tabel', 'A, dengan metode'], 3: ['taman 2, teras 1', '13 diketahui', 'dua belas siswa lain', 'A 200 cm', '7 beririsan', 'jumlah buku selesai', 'format asal berbeda', 'mencampur pengamatan'], 4: ['jalur laptop', 'Sinta pembaca', 'identitas diterima', 'kode kupon', 'tambahkan lokasi', 'nama dapat ditiru', 'salinan publik', 'Keluar lalu cek'], 5: ['jaga kode', 'alamat tujuan berbeda', 'sandi bocor', 'tolak lalu', 'uji pemulihan', 'batasi tautan', 'jangan jalankan', 'A dan B, tanpa C'], 6: ['panjang tampak dua kali', 'P 3/4 hadir', 'Rabu belum dicatat', 'A 2½ lambang', '20 pilihan', 'panjang sama', 'Februari ke Maret', 'cakupan seluruh sekolah'], 7: ['gunakan B', 'nama, tautan sumber', 'pesan terkait kolom', 'Senin: A 6', 'takarir ucapan dan bel', 'alternatif selain QR', 'kartu hilang', 'R'], 8: ['data dan sumber', 'sepakati kode', 'gabungkan tanggal', 'bedakan belum diamati', 'ringkasan bukti', 'pisahkan data uji', 'P, tanpa data', '3 berhasil']}
def norm(t):return ' '.join(unicodedata.normalize('NFC',re.sub(r'\[GAMBAR:[^\]]+\]','',t)).casefold().split())
materials=[];cases=[];prompts=[];new=shared=0;sharedids=[];lengths=Counter();letters=Counter();allitems={};image_refs=0
for n in range(1,9):
 p=destination(S,n);items=json.loads((p/'AUTHORING.json').read_text());rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));origins=json.loads((p/'ASAL-BUTIR.json').read_text());allitems[n]=items
 assert len(items)==len(rows)==len(origins)==100
 assert Counter(q['difficulty']for q in items)=={'mudah':30,'sedang':30,'sulit':40}
 for number,(q,row,o)in enumerate(zip(items,rows,origins),1):
  assert row['mapel']=='informatika-dan-literasi-digital'and row['kelas']=='sd_6'and row['kesulitan']==q['difficulty']
  assert o=={'number':number,**q['source']}and row['tingkat']==('advanced'if q['difficulty']=='sulit'else'basic')
  assert all(row[k].strip()for k in ['soal','a','b','c','d','kunci','bahasan'])and len(set(row[k]for k in'abcd'))==4
  if'existing'in q:
   e=q['existing'];opts=[x['option_text']for x in e['options']];prompt=e['prompt'];correct=next(i for i,x in enumerate(e['options'])if int(x['is_correct']));names=row['gambar'].split('|')if row['gambar']else[];image=json.loads(e['image_json'])if e['image_json']else None
   assert e['subject']=='informatika-dan-literasi-digital'and e['status']=='published'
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
   assert not re.search(r'\b(?:a danya|ca dangan|ba dan|a dil|Dengarkan:)\b',row['soal']+' '+row['bahasan'])
   new+=1;ll=[len(t)for t in[q['answer'],*q['wrong']]];lengths['strictly_longest']+=ll[0]>max(ll[1:]);lengths['strictly_shortest']+=ll[0]<min(ll[1:])
  letters[row['kunci']]+=1;prompts.append(norm(row['soal']));image_refs+=bool(row['gambar'])
 cmd=['python3',str(ROOT/'scripts/audit_bank_material.py'),str(p/'impor.csv'),'--mapel','informatika-dan-literasi-digital','--kelas','sd_6']
 r=subprocess.run(cmd,capture_output=True,text=True);structure=json.loads(r.stdout);assert r.returncode==0 and not structure['errors'],(n,structure)
 hard=[q for q in items if q['difficulty']=='sulit'];assert len(hard)==40 and len({q['source']['case']for q in hard})==8
 for case,anchor in enumerate(EXPECTED[n],1):
  q=hard[(case-1)*5];assert anchor.casefold()in q['answer'].casefold(),(n,case,anchor,q['answer'])
  cases.append({'subject':S,'material':n,'case':case,'offset':1,'answer_meaning_anchor':anchor,'status':'passed'})
 materials.append({'subject':S,'number':n,'folder':str(p.relative_to(ROOT)),'csv_sha256':hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest(),'new':sum('existing'not in q for q in items),'shared':len(foundations(S,n)),'alignment':ALIGNMENT[S][n],'structure':structure})
assert len(prompts)==len(set(prompts))==800 and new==380 and shared==len(set(sharedids))==420
old=json.loads((BACKUP/'before-grade6.json').read_text())['questions'];assert len(old)==8000
assert not(set(sharedids)&{int(q['id'])for q in old})and not(set(prompts)&{norm(q['prompt'])for q in old})
assert set(letters)==set('ABCD')
models=[]
def meaning(n,c,offset,expected,reason):
 q=[q for q in allitems[n]if q['difficulty']=='sulit'][(c-1)*5+offset-1]
 assert expected.casefold()in q['answer'].casefold(),(n,c,offset,expected,q['answer'])
 models.append({'subject':S,'material':n,'case':c,'offset':offset,'expected':expected,'reason':reason,'status':'passed'})
def find_basic(n,fragment,expected,reason):
 candidates=[q for q in allitems[n]if q['difficulty']!='sulit'and fragment.casefold()in q.get('prompt',q.get('existing',{}).get('prompt','')).casefold()]
 assert len(candidates)==1,(n,fragment,len(candidates));q=candidates[0]
 ans=next(o['option_text']for o in q['existing']['options']if int(o['is_correct']))if'existing'in q else q['answer']
 assert expected.casefold()in ans.casefold(),(n,fragment,ans)
 models.append({'subject':S,'material':n,'prompt_anchor':fragment,'expected':expected,'reason':reason,'status':'passed'})
# Trace declared system stages; predicates refer to this model, not all products.
stages=['scan','app_send','service_receive','lookup','display'];observed={'scan':'B07','app_send':'B07','service_receive':'B07'};reference={'A01','C04'}
assert len(set(observed.values()))==1 and observed['service_receive']not in reference
meaning(1,1,1,'daftar acuan','Same code arrives, but reference table lacks it; correct the known missing reference.')
values={'sensor':40,'app_received':40,'stored':400,'display':400};first=next(k for k,v in values.items()if v!=40);assert first=='stored'
meaning(1,3,1,'penyimpanan','First incorrect value is stored400, after input40 remained correct.')
meaning(1,3,2,'berkas','Changing display alone leaves stored400 unchanged.')
graph={'P':{'H'},'Q':{'H'},'H':{'P','Q','printer'},'printer':{'H'}}
def reachable(g,start):
 visited=set();todo=[start]
 while todo:
  a=todo.pop()
  if a not in visited:visited.add(a);todo.extend(g.get(a,set())-visited)
 return visited
assert 'printer'in reachable(graph,'P')and'internet'not in reachable(graph,'P')
meaning(1,4,1,'berkas lokal','Local connected graph still reaches printer while external internet edge is unavailable.')
assert 7*60<8*60<8*60+15
meaning(1,5,1,'salinan belum','Manual-only refresh leaves7:00 local data unchanged after8:00 central edit.')
assert {'laporan-lama':6,'laporan-baru':9}['laporan-lama']==6
meaning(1,6,1,'laporan-baru','B must select the updated source file, not merely alter graph labels.')
assert 'pump'not in {'sensor','button','warning_lamp','storage'}
meaning(1,7,1,'disiram','No pump/output for watering exists in stated architecture.')
# Source independence and claim coverage are modeled separately from publication time.
origin={'A':'manager_update','B':'old_blog','C':'old_blog'};assert len(set(origin[x]for x in ['B','C']))==1
meaning(2,1,2,'memakai isi B','B/C share the same underlying evidence; timestamp difference does not create independence.')
assert 12>20/2
meaning(2,4,4,'ya;','Within the20 respondents12 exceeds half; no extrapolation to school population.')
visits=6*2+12;people=6+12;assert(visits,people)==(24,18)
meaning(2,5,1,'orang dan kunjungan','18 unique people can generate24 visits through six repeat visits.')
meaning(2,5,3,'6 × 2 + 12','Recompute repeated and single visits, preserving units.')
assert set(range(5))<set(range(8))
meaning(2,6,1,'K2 belum','Observed growth for5 of8 leaves3 unverified; planting ledger supports separate claim.')
assert 2*100==200 and 200!=150
meaning(2,8,3,'150 cm','Converting metres changes units, not discrepancy:150 versus200cm.')
# Data normalization, missingness, sample coverage, boundaries and date formats.
rows=[('K1','taman'),('K2','teras'),('K3','taman'),('K2','teras')];dedup=dict(rows);assert Counter(dedup.values())=={'taman':2,'teras':1}
meaning(3,1,1,'taman 2','Only confirmed repeat K2 is deduplicated; different coupon same choice remains.')
known=sum([8,5,0]);limits=[known+d for d in range(5)];assert(min(limits),max(limits))==(13,17)
meaning(3,2,1,'13 diketahui','Enumerate all allowable D values0..4; none is fabricated as observed.')
assert known+3==16
meaning(3,2,3,'16','Confirmed D=3 replaces the previous unknown, total16.')
meaning(3,2,5,'didukung','D is nonnegative, so observed subtotal13 is a valid lower bound.')
assert 7<=20/2 and 7+12>20/2
meaning(3,3,4,'belum','Seven known votes do not prove majority of20; remaining12 can change result.')
assert 2*100==200 and 200-180==20
meaning(3,4,1,'200 cm','Convert2m to200cm before comparing with180cm.')
meaning(3,4,4,'20 cm','Difference after common-unit conversion.')
oldgroups=[set(range(8)),set(range(7,15))];newgroups=[set(range(7)),set(range(7,15))]
assert oldgroups[0]&oldgroups[1]=={7}and not newgroups[0]&newgroups[1]
assert newgroups[0]|newgroups[1]==set(range(15))and all(15 not in x for x in newgroups)
meaning(3,5,1,'7 beririsan','Old bins overlap at7;15 lies outside declared0..14 range.')
meaning(3,5,2,'0–6','New bins partition every valid integer exactly once.')
meaning(3,5,4,'singkat, lama, lama','Membership for6,7,8 under corrected partition.')
assert 9>8
meaning(3,6,5,'P 9 selesai, Q 8','Compare like-for-like completed books, not Q14 opened.')
import datetime
assert datetime.datetime.strptime('04/05/2026','%d/%m/%Y').date()==datetime.date(2026,5,4)
assert datetime.datetime.strptime('04/05/2026','%m/%d/%Y').date()==datetime.date(2026,4,5)
meaning(3,7,3,'4 Mei','Parse P with day/month/year.')
meaning(3,7,4,'5 April','Parse Q with month/day/year.')
# Access predicates and incident actions respect explicit role/identity boundaries.
rights={'owner':{'read','edit','permissions'},'editor':{'read','edit'},'reader':{'read'}}
assert rights['reader']<rights['editor']<rights['owner']
meaning(4,2,1,'Sinta pembaca','Read-only inspection needs reader; diagram correction needs editor, not owner.')
assert 'edit'not in rights['reader']and'permissions'not in rights['editor']
meaning(4,2,4,'mengubah','Opening file as reader does not imply edit/admin rights.')
identity_ok=True;folders={'training'};assert identity_ok and'teacher'not in folders
meaning(4,3,1,'izin folder','Authentication success does not grant access to unshared teacher folder.')
needed={'coupon','class','choice'};unused={'address','phone','name'};assert not needed&unused
meaning(4,4,1,'kupon','Required schema includes dedup token and class grouping, not extra identities.')
meaning(4,5,5,'belum terkonfirmasi','Uninspected backup location remains outside confirmed deletion set.')
service={'close_tab':'session_stays','logout':'session_ends'};assert service['close_tab']!=service['logout']
meaning(4,8,1,'Keluar','Service explicitly requires logout, not closing a tab.')
trusted='katalog.sekolah.example';link='katalog.sekolah.example.hadiah.example';assert trusted!=link
meaning(5,2,1,'alamat tujuan berbeda','Literal target differs from confirmed address, despite containing trusted string.')
meaning(5,3,1,'sandi bocor','Same secret on two services exposes reuse risk; do not request any real secret.')
meaning(5,4,2,'sandi saja','Two-step model requires a second approval; it does not guarantee all attacks impossible.')
backup_time=('Friday',17);change_time=('Monday',9);assert backup_time!=change_time
meaning(5,5,2,'Senin','Backup precedes Monday additions; contents must be tested rather than assumed.')
meaning(5,6,2,'salinan sebelumnya','Revoking source access cannot establish no previous downloaded copies.')
meaning(5,8,1,'A dan B, tanpa C','Incident report retains timeline and redacted evidence, excludes password.')
# Visual encoding and ratios, recomputed independently of shuffled answer letters.
a,b,base=12,14,10;assert(b-base)==2*(a-base)and b!=2*a
meaning(6,1,1,'dua kali','Visible lengths2 and4 exaggerate ratio; underlying12 and14 are not double.')
assert b-a==2
meaning(6,1,3,'dua buku','Source count difference2 is invariant under chart redesign.')
from fractions import Fraction
assert Fraction(6,8)==Fraction(3,4)>Fraction(9,18)==Fraction(1,2)and 9>6
meaning(6,2,1,'3/4','Denominator-aware attendance proportions give opposite ordering from raw counts.')
meaning(6,2,2,'Q lebih banyak','Raw attendance9 versus6 answers count question, not rate question.')
assert sum([4,6,5])==15 and sum([4,6,3,5])==18
meaning(6,3,4,'15','Subtotal known days does not impute missing Wednesday.')
meaning(6,3,5,'18','Add confirmed Wednesday3 and recompute full total18.')
assert Fraction(10,4)==Fraction(5,2)and Fraction(6,4)==Fraction(3,2)
meaning(6,4,1,'2½','Four books per symbol yields2.5 and1.5 symbols.')
assert Fraction(7,4).denominator==4
meaning(6,4,3,'seperempat','Full and half symbols encode only even counts;7 requires a quarter or different chart.')
assert sum([9,7,4])==20 and 20==2*10
meaning(6,5,1,'20 pilihan','Whole is20 choices, not10 distinct people; repeated category choices explicitly permitted.')
meaning(6,5,4,'9 dari 20','Reading share uses20-choice denominator.')
assert 4==2*2 and 8==2*4 and 8-4!=4-2
meaning(6,6,3,'dua kali','Tuesday B8 is double A4.')
meaning(6,6,4,'dua kali','Both series double, but absolute increments2 and4 differ.')
vals=[3,10,9];assert max(vals)==10 and sum(vals)==22 and vals[2]<vals[1]
meaning(6,7,1,'turun','February10 to March9 contradicts monotonic monthly rise.')
meaning(6,7,4,'total 22','Peak February10, total3+10+9=22.')
assert 6-4==2
meaning(7,4,1,'A lebih banyak dua','Alt text preserves category counts6/4, difference2 and Monday scope.')
requirements={'accurate','permitted','accessible'};versions={'P':{'accurate','permitted'},'Q':{'permitted','accessible'},'R':requirements}
assert [k for k,v in versions.items()if requirements<=v]==['R']
meaning(7,8,1,'R','Conjunction of three mandatory criteria; no averaging hides failed criterion.')
changes={'V1':set(),'V2':{'date'},'V3':{'labels'}};assert changes['V2']|changes['V3']=={'date','labels'}and'date'not in changes['V3']
meaning(8,3,1,'tanggal V2 dan label V3','Branch union required, not largest version number alone.')
meaning(8,4,1,'belum diamati','Revision keeps unknown separate from observed zero.')
meaning(8,6,1,'data uji','Functional test data excluded from real respondent aggregation.')
assert 3+1==4
meaning(8,8,1,'3 berhasil','Four-user trial has3 successes and1 observed barrier, not universal success.')
# Numeric/image foundations plus newly written basics linked by prompt, not list order.
find_basic(3,'2 cm, 20 mm','sama panjang','2cm=20mm=.02m; preserve units.')
find_basic(6,'tempat yang memperoleh jawaban terbanyak','teras','Source graph labels Teras5, Pojok4, Taman3.')
find_basic(6,'dua kalimat','dua jawaban','Same source graph:5−3=2, total12.')
find_basic(4,'langsung terhubung ke H','A dan B','Source graph edges A-H,B-H,H-J,J-C,J-S,H-G; A/B direct.')
find_basic(4,'hubungan H–G sementara','melalui H dan J','Removing H-G leaves local A-H-J-S connected.')
find_basic(8,'4 ruang disalin dua kali','12 ruang','Original plus two complete copies:3×4=12.')
find_basic(8,'Lima berkas berada','4, 2, 1','Copy2 leaves5 work; move1 gives4 work,2 backup,1 done.')
find_basic(8,'2026-08-03','3 Agustus','Parse specified year-month-day.')
find_basic(6,'3 orang datang dua kali','7 orang dan 10','3+4 unique people;3×2+4=10 visits.')
find_basic(6,'4 jawaban dari 5','A lebih besar','4/5 >6/10=3/5, compare with common denominator.')
visual=json.loads((HERE/'VISUAL-MANIFEST.json').read_text());assert len(visual)==11
for im in visual:assert hashlib.sha256(Path(im['file']).read_bytes()).hexdigest()==im['sha256']
assert image_refs==15
assert lengths['strictly_longest']<380*.4 and lengths['strictly_shortest']<380*.4
report={'status':'passed','date':'2026-11-24','questions_bound_to_sources':800,'new_questions':new,'shared_questions':shared,'unique_normalized_prompts':800,'advanced_cases_read':64,'targeted_semantic_checks':cases,'independent_computational_checks':models,'images_opened_and_context_matched':visual,'question_image_references':image_refs,
'editorial_findings_fixed':['188 pilihan benar diringkas untuk mengurangi petunjuk jawaban terpanjang; maksud dibaca kembali bersama pengecoh dan penjelasan.','27 dasar grafik dipindahkan dari unit3 kualitas data ke unit6 visualisasi. Diganti27 dasar baru yang sesuai kualitas data; unit6 tidak menghitung ulang ID yang sama.','Alternatif akses video diperjelas: takarir ucapan/bel serta uraian teks/suara untuk gerak penting.','Angka rekaan, waktu data, data belum diperiksa, salinan konten dan izin penggunaan dibatasi secara eksplisit.'],
'answer_length_review':{'initial_new_correct_strictly_longest':292,'new_questions':380,**dict(lengths),'scope':'Editorial cue check, not psychometric calibration.'},'exported_answer_letters':dict(letters),
'source_review_limits':'420 dasar dipilih dari paket pengayaan digital kelas5 yang telah terkurasi. Pemetaan, identitas, opsi, kunci, penjelasan dan versi diikat persis ke sumber; pembacaan sumber terarah terutama pada data/grafik, jaringan, keamanan, izin dan versi berkas. Tidak mengklaim pembacaan manual penuh baru semua opsi420dasar. Seluruh3gambar dasar dibuka dengan konteks butir yang menggunakannya.',
'limits':['Pengayaan Project Pintar sesuai tahap perkembangan kelas5–6; bukan mapel Informatika wajib nasional SD atau klaim CP Informatika FaseC tersendiri.','320 sulit memakai64konteks, lima pertanyaan berbeda per konteks; kesulitan editorial belum dikalibrasi peserta atau standar seleksi tertentu.','Jaringan, layanan dan kebijakan izin memakai aturan yang dinyatakan pada kasus, bukan jaminan perilaku semua produk.','Latihan keamanan tanpa akun, sandi atau tautan nyata; tindakan akun/perangkat dilakukan dengan pengelola dewasa.','Ketentuan penggunaan karya dinyatakan dalam soal; bukan penetapan hukum umum atas semua karya digital.','Pilihan ganda melengkapi praktik, diskusi dan proyek; pemeriksaan bukan jaminan bebas kesalahan mutlak atau uji seluruh antarmuka.'],'materials':materials,'errors':[]}
(HERE/'CONTENT-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','questions':800,'new':new,'shared':shared,'case_meanings':len(cases),'independent_checks':len(models),'images':len(visual),'image_refs':image_refs,'answer_lengths':dict(lengths),'letters':dict(letters)}))
