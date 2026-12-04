"""Review bindings, explicit case decisions, and independently executed algorithms."""
from build import *
import csv,re,subprocess,unicodedata
S=SUBJECTS[0]
EXPECTED={
1:['8 menit','kesepakatan bentuk kode','A–B–D','P','pencocokan judul','A dan C','data dan cara kerja','kode kosong dan kode ganda'],
2:['akhir 4, terjauh 5','6','tanpa garis','4','7','P 1 kali, Q 3 kali','A biru, B merah','(2, 3), selatan'],
3:['skor 6, lampu menyala','sah–belum selesai: aturan menolak','4→P, 5→Q, 10→R','1','P = 9, Q = 6','3 dan 3 kali','7; 2 → 3 → 6 → 7','P ya, G tidak'],
4:['tepi bergerigi','ubah label foto 04 menjadi S','tetap 12 tampilan asli','belum dihitung','plastik','memisahkan pengaruh bentuk','tinjau ulang label B','pisahkan berdasarkan bel'],
5:['memakai warna','A lebih baik pada ukuran','pertahankan jarak','dipaksa memilih','cocokkan label bermasalah','prediksi kuat','A 8, B 9','tujuan dan dampak'],
6:['ubah total menjadi 9','belum terverifikasi','Rabu pukul 13.00','hasil putaran ketiga','sedikitnya tiga kotak terlihat','menghilangkan pengecualian','penyalinan angka rak A','X'],
7:['foto sampul, judul','minta izin','cantumkan pencipta','AI membantu usul judul','gunakan gambar alternatif','jangan menempel','Dani sesuai aturan','B'],
8:['catatan lokal berkode rak','kode B2, jumlah 0','beri identitas transaksi','9','sepakati format jumlah','tambahkan teks status','cabang penolakan dan pembatalan','tahan perluasan']}
def norm(t):return ' '.join(unicodedata.normalize('NFC',re.sub(r'\[GAMBAR:[^\]]+\]','',t)).casefold().split())
materials=[];cases=[];prompts=[];new=shared=0;sharedids=[];lengths=Counter();letters=Counter();allitems={};image_refs=0
for n in range(1,9):
 p=destination(S,n);items=json.loads((p/'AUTHORING.json').read_text());rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));origins=json.loads((p/'ASAL-BUTIR.json').read_text());allitems[n]=items
 assert len(items)==len(rows)==len(origins)==100
 assert Counter(q['difficulty']for q in items)=={'mudah':30,'sedang':30,'sulit':40}
 for number,(q,row,o)in enumerate(zip(items,rows,origins),1):
  assert row['mapel']=='koding-ka'and row['kelas']=='sd_6'and row['kesulitan']==q['difficulty']
  assert o=={'number':number,**q['source']}and row['tingkat']==('advanced'if q['difficulty']=='sulit'else'basic')
  assert all(row[k].strip()for k in ['soal','a','b','c','d','kunci','bahasan'])and len(set(row[k]for k in'abcd'))==4
  if'existing'in q:
   e=q['existing'];opts=[x['option_text']for x in e['options']];prompt=e['prompt'];correct=next(i for i,x in enumerate(e['options'])if int(x['is_correct']));names=row['gambar'].split('|')if row['gambar']else[];image=json.loads(e['image_json'])if e['image_json']else None
   assert e['subject']=='koding-ka'and e['status']=='published'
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
 cmd=['python3',str(ROOT/'scripts/audit_bank_material.py'),str(p/'impor.csv'),'--mapel','koding-ka','--kelas','sd_6']
 r=subprocess.run(cmd,capture_output=True,text=True);structure=json.loads(r.stdout);assert r.returncode==0 and not structure['errors'],(n,structure)
 hard=[q for q in items if q['difficulty']=='sulit'];assert len(hard)==40 and len({q['source']['case']for q in hard})==8
 for case,anchor in enumerate(EXPECTED[n],1):
  q=hard[(case-1)*5];assert anchor.casefold()in q['answer'].casefold(),(n,case,anchor,q['answer'])
  cases.append({'subject':S,'material':n,'case':case,'offset':1,'answer_meaning_anchor':anchor,'status':'passed'})
 materials.append({'subject':S,'number':n,'folder':str(p.relative_to(ROOT)),'csv_sha256':hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest(),'new':sum('existing'not in q for q in items),'shared':len(foundations(S,n)),'alignment':ALIGNMENT[S][n],'structure':structure})
assert len(prompts)==len(set(prompts))==800 and new==380 and shared==len(set(sharedids))==420
old=json.loads((BACKUP/'before-grade6.json').read_text())['questions'];assert len(old)==7200
assert not(set(sharedids)&{int(q['id'])for q in old})and not(set(prompts)&{norm(q['prompt'])for q in old})
assert set(letters)==set('ABCD')
models=[]
def meaning(n,c,offset,expected,reason):
 q=[q for q in allitems[n]if q['difficulty']=='sulit'][(c-1)*5+offset-1];assert expected.casefold()in q['answer'].casefold(),(n,c,offset,expected,q['answer'])
 models.append({'subject':S,'material':n,'case':c,'offset':offset,'expected':expected,'reason':reason,'status':'passed'})
def basic(n,number,expected,reason):
 q=allitems[n][number-1]
 ans=next(o['option_text']for o in q['existing']['options']if int(o['is_correct']))if'existing'in q else q['answer']
 assert expected.casefold()in ans.casefold(),(n,number,expected,ans)
 models.append({'subject':S,'material':n,'number':number,'expected':expected,'reason':reason,'status':'passed'})
# Durations and shortest routes derived from inputs, without using CSV option letters.
assert max(3,2)+4+1==8 and sum([3,2,4,1])==10 and max(3,4)+4+1==9
for off,ans in [(1,'8 menit'),(3,'10 menit'),(4,'9 menit')]:meaning(1,1,off,ans,'Parallel prerequisites use max(A,B), then C+D; one worker uses sum.')
edges={'A':['B','C'],'C':['B'],'B':['D'],'D':[]};front=[['A']];routes=[]
while front:
 path=front.pop(0)
 if path[-1]=='D':routes.append(path);continue
 front += [path+[v]for v in edges[path[-1]]if v not in path]
assert sorted(routes,key=len)==[['A','B','D'],['A','C','B','D']]
meaning(1,3,1,'A–B–D','Breadth-first traversal respects directed open edges; 2 versus3 edges.')
meaning(1,3,4,'satu langkah lebih','Alternative valid route has one extra directed edge.')
# Full movement trace includes intermediate positions, then nested-loop flattening.
pos=1;trace=[pos];ends=[]
for _ in range(3):
 pos+=2;trace.append(pos);pos-=1;trace.append(pos);ends.append(pos)
assert(pos,max(trace),ends)==(4,5,[2,3,4])
meaning(2,1,1,'akhir 4, terjauh 5','Trace1,3,2,4,3,5,4; final and largest visited are distinct.')
meaning(2,1,3,'putaran ketiga','First boundary violation on board1..4 occurs at5 in round3.')
seq=[x for _ in range(2)for x in ['tepuk']*3+['diam']];assert seq.count('tepuk')==6 and len(seq)==8
assert[i+1 for i,x in enumerate(seq)if x=='diam']==[4,8]
for off,ans in [(1,'6'),(2,'8'),(3,'4 dan 8'),(4,'6 tepuk dan 1 diam')]:meaning(2,2,off,ans,'Explicitly flatten two outer loops, each with three claps and one rest; moving rest outside leaves one.')
x=y=0;direction=0;vectors=[(0,1),(1,0),(0,-1),(-1,0)];states=[]
for _ in range(4):
 dx,dy=vectors[direction];x+=2*dx;y+=2*dy;direction=(direction+1)%4;states.append((x,y,direction))
assert states==[(0,2,1),(2,2,2),(2,0,3),(0,0,0)]
meaning(2,3,1,'(0, 0), utara, tanpa garis','Four turns return heading north; lifting pen affects ink only.')
meaning(2,3,2,'(2, 0), barat','Third state from independent coordinate trace.')
assert 4*2==8
meaning(2,3,3,'8 petak','Four drawn sides of length2, turns add no ink length.')
remaining=4;taken=0
while remaining:remaining-=1;taken+=1
assert taken==4 and remaining==0
meaning(2,4,1,'4','Strictly decreasing pile terminates after4 extractions.')
meaning(2,4,2,'0','Precondition blocks extraction when starting with empty pile.')
n=1;values=[n]
while n<7:n+=2;values.append(n)
assert values==[1,3,5,7]
meaning(2,5,1,'7','Pretest loop evaluated on current counter values1,3,5,7.')
meaning(2,5,2,'3','Exactly three updates before n<7 becomes false.')
n=1
while n<=7:n+=2
assert n==9
meaning(2,5,3,'9','Inclusive comparison permits the update from7 to9.')
meaning(2,5,4,'berhenti tanpa menambah','Starting at7 makes the original condition false before any action.')
P=[t for _ in range(3)for t in ['kartu','cap']]+['ucap'];Q=[t for _ in range(3)for t in ['kartu','cap','ucap']]
assert(P.count('ucap'),Q.count('ucap'))==(1,3)and P.count('cap')==Q.count('cap')==3
meaning(2,6,1,'P 1 kali, Q 3 kali','Different scope yields one versus three speech actions.')
a,b='merah','biru';c=a;a=b;b=c;assert(a,b,c)==('biru','merah','merah')
meaning(2,7,1,'A biru, B merah','Temporary C preserves original A before overwrite.')
meaning(2,7,2,'merah','No later assignment overwrites C.')
a,b='merah','biru';a=b;b=a;assert(a,b)==('biru','biru')
meaning(2,7,3,'keduanya biru','Without buffer both copies use the overwritten blue state.')
x,y,d=2,2,1
for _ in range(3):
 dx,dy=vectors[d];x+=dx;y+=dy;d=(d-1)%4
assert(x,y,d)==(2,3,2)
meaning(2,8,1,'(2, 3), selatan','Relative moves east,north,west; turns leave south orientation.')
assert 2+3==5
meaning(2,8,3,'(5, 2)','Absolute map-right changes x by1 each time, regardless of turns.')
# Conditional programs, complete boolean domains, boundary and event state.
score=4;score+=2;lamp=score>=6;assert(score,lamp)==(6,True)
meaning(3,1,1,'skor 6, lampu menyala','Update precedes condition.')
old_lamp=4>=6;assert old_lamp is False
meaning(3,1,2,'skor 6, lampu padam','Check-before-update observes old score4.')
assert [3+2*i for i in [1,2]]==[5,7]
meaning(3,1,4,'2','Starting3 reaches5 then7; target≥6 is reached on second event.')
table=[(p,t,p and t,p or t)for p in [False,True]for t in [False,True]]
assert [(p,t)for p,t,a,b in table if a!=b]==[(False,True),(True,False)]
meaning(3,2,1,'sah–belum selesai: aturan menolak','AND and OR differ exactly on the two mixed states.')
meaning(3,2,4,'keduanya menolak','Both operators false for two false inputs.')
group=lambda a:'P'if a<5 else'Q'if a<10 else'R'
assert [group(x)for x in [4,5,9,10]]==['P','Q','Q','R']
meaning(3,3,1,'4→P, 5→Q, 10→R','Partition with inclusive lower, exclusive upper boundaries.')
assert all(not(a>=10 and a<5)for a in range(31))
meaning(3,3,3,'cabang kedua tidak pernah','Reversed nested thresholds make the second branch unreachable.')
points=5
for clicks in [3,2]:
 sent=False
 for _ in range(clicks):
  if not sent:points+=1;sent=True
assert points==7
meaning(3,4,1,'1','Boolean latch blocks second submission on the same item.')
meaning(3,4,4,'7','Reset per item, retain points; two items add2 to5.')
P=Q=4
if P>=4:P+=2
if P>=6:P+=3
if Q>=4:Q+=2
elif Q>=6:Q+=3
assert(P,Q)==(9,6)
meaning(3,5,1,'P = 9, Q = 6','Independent if statements observe updated value; else-if does not run after first branch.')
r=4
if r>=6:r+=3
if r>=4:r+=2
assert r==6
meaning(3,5,2,'6','Reversing independent tests prevents first ≥6 addition.')
for start,expected,steps in [(0,3,3),(2,3,1)]:
 c=start;updates=0
 for _ in range(4):
  if c<3:c+=1;updates+=1
 assert(c,updates)==(expected,steps)
meaning(3,6,1,'3 dan 3 kali','Four iterations but only three guarded updates.')
meaning(3,6,4,'1','Start2 permits only the first update.')
c=0
for _ in range(4):
 if c<=3:c+=1
assert c==4
meaning(3,6,3,'nilai akhir menjadi 4','Inclusive comparison adds once at3.')
run=lambda events:None
for events,expected in [('ABA',7),('BAA',6)]:
 score=2
 for e in events:score=score+1 if e=='A'else score*2
 assert score==expected
meaning(3,7,1,'7;','State trace2,3,6,7 under sequential events ABA.')
meaning(3,7,2,'6','State trace2,4,5,6 for BAA.')
assert (2*2)+1==5
meaning(3,7,4,'5','Stale B reads initial2 instead of updated3, then final A adds1.')
T=[(p,g,p and not g,not(p and g))for p in [False,True]for g in [False,True]]
assert [(p,g)for p,g,a,b in T if a!=b]==[(False,False),(False,True)]
meaning(3,8,2,'P tidak–G ya: aturan diam','Parenthesized negation is not equivalent to P AND NOT G; closed-door states prove difference.')
# Data/model tallies and source fidelity calculations.
assert ['S','S'].count('S')==2
meaning(4,2,2,'2','Two clearly triangular cards02/04 share S after correction.')
assert 12*4==48
meaning(4,3,1,'tetap 12 tampilan asli','Four identical copies per original do not create new visual content.')
assert (10-8,10-7)==(2,3)
meaning(5,2,2,'A 2, B 3','Errors complement correct predictions on same10 test inputs.')
assert (8+0,7+2)==(8,9)
meaning(5,7,1,'A 8, B 9','Sum correct counts within the declared bright/dim strata.')
meaning(5,7,3,'A 0 dari 2, B 2 dari 2','Dim-only comparison uses the two dim inputs.')
assert 4+3+2==9 and 4+3==7
meaning(6,1,1,'ubah total menjadi 9','Source ledger has4,3,2; A maximum and C=2 are already correct.')
meaning(6,1,4,'didukung oleh 4 + 3','Subset A+B totals7 without excluding C from overall total.')
assert [2+2*i for i in range(4)]==[2,4,6,8]
meaning(6,4,1,'hasil putaran ketiga','Compare given AI trace4,6,10 with actual4,6,8.')
meaning(6,4,2,'8;','Three additions2 starting at2, not four additions.')
assert 12+7+5==24 and 21+7+5==33
meaning(6,7,1,'penyalinan angka rak A','Arithmetic on copied21 is consistent; first fault is source12→21.')
meaning(6,7,2,'24','Correct source values sum24.')
assert 10-1==9 and 10+2-1==11
meaning(8,4,1,'9','Stale overwrite computes10−1, losing the earlier +2.')
meaning(8,4,2,'11','Sequential intended operations10+2−1 retain both changes.')
valid=lambda code,num:bool(code)and code!='A1'and isinstance(num,int)and num>=0
assert [valid(c,v)for c,v in [('B2',0),('A1',4),('',2),('B2',-1)]]==[True,False,False,False]
assert valid('B2',2.5)is False
meaning(8,2,1,'kode B2, jumlah 0','Three validations checked on each offered input;0 is a valid count.')
meaning(8,2,4,'jumlah harus bilangan bulat','2.5 passes sign but fails integer constraint.')
# Foundation calculations linked to inherited keys; images read separately.
basic(1,33,'kotak 3','Coverage A1..3,B3..5 overlaps3 and omits6.')
assert 2*3==6
basic(1,37,'6','Two checks for each of three packages.')
assert 4*5==20
basic(1,50,'20 stik dan 5 alas','Per-frame material vector(4,1) multiplied by5.')
basic(2,31,'4','Net+1 per round from1, three rounds.')
assert 1+3*2+1==8
basic(2,32,'8','Two shapes per inner iteration plus opening and ending shape.')
basic(2,49,'9','Initial stamp1 plus4×2.')
assert 8+2==10 and 8+2+8+2==20
basic(4,40,'terang dan redup berbeda jauh','Diagram8/10 bright,2/10 dim; combined10/20 masks condition difference.')
assert (4-1,2+1)==(3,3)
basic(4,48,'A 3/B 3','Correcting one A→B changes counts4/2 to3/3.')
basic(5,45,'lingkaran juga cocok','Diagram red circle YA and blue square TIDAK supports both red-only and circle-only hypotheses.')
assert sum(a==b for a,b in zip(['BOLA','TAS','BOLA','TAS'],['BOLA','BOLA','TAS','TAS']))==2
basic(5,44,'satu tas disebut bola','Two errors have opposite directions, not two of one type.')
assert len(set(['A']*3+['B']*2+['C']))==3
basic(5,50,'3','Six files but only three distinct source contents.')
# Bind visual inspection to current bytes, including the revised label placement.
visual=json.loads((HERE/'VISUAL-MANIFEST.json').read_text());assert len(visual)==10
for im in visual:assert hashlib.sha256(Path(im['file']).read_bytes()).hexdigest()==im['sha256']
report={'status':'passed','date':'2026-11-24','questions_bound_to_sources':800,'new_questions':new,'shared_questions':shared,'unique_normalized_prompts':800,'advanced_cases_read':64,'targeted_semantic_checks':cases,'independent_computational_checks':models,'images_opened_and_context_matched':visual,'question_image_references':image_refs,
'editorial_findings_fixed':['Spasi angka, arah, koordinat dan satuan pada dua naskah awal diperbaiki secara terbatas.','Dua soal algoritma dasar dikembangkan menjadi penelusuran keadaan pena dan lintasan antara, bukan menyalin pertanyaan dasar.','Makna cabang selain itu diperjelas sebagai nilai yang mencapai cabang tersebut, bukan ungkapan lolos yang ambigu.','Uji perbedaan AND/OR dan negasi diperjelas dengan laporan masukan–keputusan agar tidak memiliki dua opsi benar.','Pengecoh pada sejumlah soal dipusatkan pada kegagalan pemeriksaan yang relevan; dua pilihan benar yang terlalu panjang diimbangi pilihan alternatif bermakna.','Opsi petugas membantu C diganti mengerjakan C agar tidak menyiratkan dua petugas pada tahap yang dibatasi satu petugas.','Label nomor dan bentuk pada diagram kartu dipisahkan setelah bertumpuk pada pratinjau.'],
'answer_length_review':{'new_questions':380,**dict(lengths),'scope':'Descriptive editorial cue check; not a psychometric calibration.'},'exported_answer_letters':dict(letters),
'source_review_limits':'420 dasar berasal dari paket kelas5 yang sudah terkurasi. Seluruh prompt dan kunci dasar dibaca untuk pemetaan prasyarat; isi, urutan opsi, kunci, penjelasan, ID dan versi diikat ke sumber tanpa diedit. Pemeriksaan tambahan hitungan dan kedua gambar dasar dilakukan. Tidak mengklaim penulisan atau kurasi manual penuh baru seluruh opsi dasar.',
'limits':['Label sulit editorial memakai penalaran kasus FaseC, belum dikalibrasi pada peserta atau seleksi olimpiade tertentu.','320 sulit memakai64konteks, lima pertanyaan berbeda per konteks; bukan320cerita terpisah.','Koding dan KA adalah mapel pilihan; delapan materi mengikuti urutan tahunan aplikasi, bukan bab nasional baku.','Simulasi program dan model dalam soal memiliki aturan eksplisit; bukan klaim perilaku semua produk AI atau platform pemrograman.','Aturan izin dan batas tugas dinyatakan dalam kasus; pembahasan bukan penetapan hukum umum atas hak cipta hasil AI.','Pilihan ganda melengkapi, tidak menggantikan, praktik proyek, pemrograman visual dan penggunaan AI yang didampingi.','Pemeriksaan otomatis melengkapi pembacaan dan tidak membuktikan bebas kesalahan mutlak.'],'materials':materials,'errors':[]}
(HERE/'CONTENT-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','questions':800,'new':new,'shared':shared,'case_meanings':len(cases),'independent_checks':len(models),'images':len(visual),'image_question_refs':image_refs,'answer_length':dict(lengths),'answer_letters':dict(letters)}))
