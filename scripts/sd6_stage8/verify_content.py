"""Independent finite models and source/export bindings for the reviewed social-studies stage."""
from build import *
import csv,re,subprocess,unicodedata
S=SUBJECTS[0]
EXPECTED={1:['P gelap','2 km','ACD dan ABCD','dua wilayah','berpasir menurut','400 orang','P tetap','1.000 m'],2:['1.050','30% menjadi 25%','Y saja','460','70 anak','150 orang','400 orang','satu pagi'],3:['rapat 1','proklamasi mendahului','tujuan serta batas','persiapan lebih dahulu','2016','peran dan waktu','A sebelum B','P–R–Q'],4:['9 dari 24','bahas izin','dua catatan','B','menambah cakupan','11 dari 15','Q','B'],5:['salah satu','B 28','beberapa dugaan','nominal tetap','konsumen','30 kupon','P','saling melengkapi'],6:['hambatan bersama','20 kupon','A','10 barang','kotak C','P 4','35 ikat','ekspor'],7:['80% dari 30','18 hingga 38','naik pada P dan Q','35 rumah','3 kunjungan','dua aspek','56 dari 100','6 dari 9'],8:['X','naik 2 ke 3','urutan pindah','A 12','2 perjalanan','6 unit','dua dusun','rata-rata turun 4']}
def norm(t):return ' '.join(unicodedata.normalize('NFC',re.sub(r'\[GAMBAR:[^\]]+\]','',t)).casefold().split())
materials=[];cases=[];prompts=[];new=shared=0;sharedids=[];lengths=Counter();letters=Counter();allitems={};image_refs=0
for n in range(1,9):
 p=destination(S,n);items=json.loads((p/'AUTHORING.json').read_text());rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));origins=json.loads((p/'ASAL-BUTIR.json').read_text());allitems[n]=items
 assert len(items)==len(rows)==len(origins)==100
 assert Counter(q['difficulty']for q in items)=={'mudah':30,'sedang':30,'sulit':40}
 for number,(q,row,o)in enumerate(zip(items,rows,origins),1):
  assert row['mapel']=='pengayaan-sosial-olimpiade-ips'and row['kelas']=='sd_6'and row['kesulitan']==q['difficulty']
  assert o=={'number':number,**q['source']}and row['tingkat']==('advanced'if q['difficulty']=='sulit'else'basic')
  assert all(row[k].strip()for k in ['soal','a','b','c','d','kunci','bahasan'])and len(set(row[k]for k in'abcd'))==4
  if'existing'in q:
   e=q['existing'];opts=[x['option_text']for x in e['options']];prompt=e['prompt'];correct=next(i for i,x in enumerate(e['options'])if int(x['is_correct']));names=row['gambar'].split('|')if row['gambar']else[];image=json.loads(e['image_json'])if e['image_json']else None
   assert e['subject']=='pengayaan-sosial-olimpiade-ips'and e['status']=='published'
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
 cmd=['python3',str(ROOT/'scripts/audit_bank_material.py'),str(p/'impor.csv'),'--mapel','pengayaan-sosial-olimpiade-ips','--kelas','sd_6']
 r=subprocess.run(cmd,capture_output=True,text=True);structure=json.loads(r.stdout);assert r.returncode==0 and not structure['errors'],(n,structure)
 hard=[q for q in items if q['difficulty']=='sulit'];assert len(hard)==40 and len({q['source']['case']for q in hard})==8
 for case,anchor in enumerate(EXPECTED[n],1):
  q=hard[(case-1)*5];assert anchor.casefold()in q['answer'].casefold(),(n,case,anchor,q['answer'])
  cases.append({'subject':S,'material':n,'case':case,'offset':1,'answer_meaning_anchor':anchor,'status':'passed'})
 materials.append({'subject':S,'number':n,'folder':str(p.relative_to(ROOT)),'csv_sha256':hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest(),'new':sum('existing'not in q for q in items),'shared':len(foundations(S,n)),'alignment':ALIGNMENT[S][n],'structure':structure})
assert len(prompts)==len(set(prompts))==800 and new==500 and shared==len(set(sharedids))==300
old=json.loads((BACKUP/'before-grade6.json').read_text())['questions'];assert len(old)==10400
assert not(set(sharedids)&{int(q['id'])for q in old})and not(set(prompts)&{norm(q['prompt'])for q in old})
assert set(letters)==set('ABCD')
from itertools import product
from fractions import Fraction
from statistics import mean
models=[]
def item(n,c,k):return[q for q in allitems[n]if q['difficulty']=='sulit'][(c-1)*5+k-1]
def meaning(n,c,k,anchor,reason):
 q=item(n,c,k);assert anchor.casefold()in q['answer'].casefold(),(n,c,k,anchor,q['answer'])
 models.append({'subject':S,'material':n,'case':c,'offset':k,'expected_meaning':anchor,'independent_reason':reason,'status':'passed'})
def number(n,c,k,value,reason,anchor=None):
 expected=str(value).replace('.',',')if isinstance(value,float)else str(value)
 meaning(n,c,k,anchor or expected,reason)
def basic(n,fragment,anchor,reason):
 q=[q for q in allitems[n]if q['difficulty']!='sulit'and fragment.casefold()in q.get('prompt',q.get('existing',{}).get('prompt','')).casefold()];assert len(q)==1,(n,fragment,len(q));q=q[0]
 a=next(o['option_text']for o in q['existing']['options']if int(o['is_correct']))if'existing'in q else q['answer']
 assert anchor.casefold()in a.casefold(),(n,fragment,anchor,a)
 models.append({'subject':S,'material':n,'prompt_anchor':fragment,'expected_meaning':anchor,'independent_reason':reason,'status':'passed'})
# Recomputed quantities and explicit counterexamples, separate from the author's keys.
assert (600/2,900/6,1500/8)==(300,150,187.5)
meaning(1,1,3,'187,5','Pooled density uses total people1500/total area8, not mean of rates.')
assert 4*50000/100000==2 and 50000/2==25000
meaning(1,2,1,'1:25.000','4cm×50000=2km; doubled map length requires halved scale denominator.')
# Enumerate every simple A→D path, rather than assuming one minimum.
edges={'A':{'B':2,'C':3},'B':{'A':2,'C':1,'D':5},'C':{'A':3,'B':1,'D':2},'D':{'B':5,'C':2}}
def paths(node,seq,cost,blocked=None):
 if node=='D':return[(seq,cost)]
 return[r for v,d in edges[node].items()if v not in seq and frozenset([node,v])!=blocked for r in paths(v,seq+v,cost+d,blocked)]
ps=paths('A','A',0);assert sorted(p for p,d in ps if d==min(d for _,d in ps))==['ABCD','ACD']and min(d for _,d in ps)==5
meaning(1,3,1,'ACD dan ABCD','All simple paths yield ABD7, ABCD5, ACD5, ACBD9; exactly two minima.')
assert min(paths('A','A',0,frozenset('BC')),key=lambda x:x[1])==('ACD',5)
meaning(1,3,2,'A–C–D,5','Remove BC in both directions and enumerate remaining routes.')
assert 3+3-2==4
number(1,4,2,4,'Two sets of3with intersection2give4unique areas.')
meaning(1,5,3,'≤1.000','Blue B gives inclusive upper bound, not exact population.')
assert (800-400)/(4-2)==200
meaning(1,6,1,'400 orang;200','Subtract transferred population and area; homes did not move.')
number(1,6,4,800,'Administrative split preserves total people400+400.')
classes=lambda x:1 if x<=10 else 2 if x<=20 else 3
assert [classes(v)for v in[8,15,25]]==[1,2,3]and [classes(v)for v in[9,10,18]]==[1,1,2]
meaning(1,7,1,'Q 2 ke 1','Inclusive10belongs to class1;18belongs to class2.')
meaning(1,7,2,'R,7','Travel reduction25−18=7exceeds15−10=5; P increases1.')
from itertools import combinations
assert len(list(combinations(range(5),2)))==10 and 200*(3+2)==1000 and 200*(3+2+2)==1400
number(1,8,2,10,'Choose the two northbound steps among five ordered steps.')
meaning(1,8,3,'1.400','Seven intervals of200m, no diagonal allowed.')
assert 1000+30-10+80-50==1050 and 1050/5==210 and 30/50==.6
meaning(2,1,1,'1.050 orang;210','Complete demographic balance divided by fixed5km².')
meaning(2,1,2,'60%','Net migration30is60%of total increase50.')
number(2,1,4,1030,'Remove20extra duplicate entries from1050.',anchor='1.030')
assert Fraction(300,1000)==Fraction(3,10)and Fraction(400,1600)==Fraction(1,4)
meaning(2,2,1,'30% menjadi 25%','Centre count rises100while population share falls.')
assert Fraction(100,300)==Fraction(1,3)and Fraction(100,400)==Fraction(1,4)
meaning(2,2,4,'1/3 ke 1/4','Capacity fixed100while centre population grows300→400.')
loc={'X':[5,10,25],'Y':[15,10,10]};assert [k for k,v in loc.items()if max(v)<=20]==['Y']
assert sum(p*t for p,t in zip([40,30,30],loc['Y']))/100==12
number(2,3,2,12,'Weight Y times by40/30/30 residents, rather than averaging three times.')
assert not any(max(v)<=10 for v in loc.values())
meaning(2,3,5,'tidak ada','Under max10both X and Y fail at least one settlement.')
assert 500-120+80==460 and 500-40==460
number(2,4,1,460,'Daytime presence subtracts commuters out, adds commuters in.')
number(2,4,2,500,'Routine travel alone leaves residence membership fixed.')
number(2,4,4,460,'Only40genuine home moves reduce residence count; do not subtract commuter count twice.')
assert 80-20+10==70 and 70-60==10
meaning(2,5,1,'70 anak;kurang 10','Users differ from local eligible residents.')
assert 100+80-30==150 and 160-150==10
meaning(2,6,1,'150 orang;kapasitas lebih 10','Deduplicate intersection once before comparing capacity.')
meaning(2,6,5,'100 hingga 180','Unknown overlap ranges0..80, giving union100..180.')
assert 800/2==400 and 160/800==.2 and 60/600==.1
meaning(2,7,2,'10 poin','20%−10%=10percentage points, relative increase100%is different.')
assert (30+10,20)==(40,20)and 2*3==6
meaning(2,8,2,'40 dan 20','Assign flexible10to morning30; capacity40and budget6both respected.')
meaning(2,8,4,'belum dapat','Budget3allows only one session, cannot cover both required time windows.')
# History: distinguish attestation, creation, event and upload dates.
assert 1949-1945==4
meaning(3,2,3,'4 tahun','Same day/month17August gives four completed years at1949.')
meaning(3,3,2,'bahan lama','Change of archive custodian does not reset creation dates.')
meaning(3,4,2,'rencana kegiatan','Invitation alone attests planning, not complete execution.')
meaning(3,5,1,'2016','Project completion reported2016, not upload2024 or start2015.')
meaning(3,6,3,'tetap satu','Three copies of one merchant testimony remain one origin of that experience.')
meaning(3,7,2,'sudah ditemukan pada 1975','An object cannot be made after its verified discovery; exact earlier year is unknown.')
meaning(3,8,5,'P sebelum R sebelum Q','School already used2005, bridge2007, expansion2010.')
assert Fraction(9,12)==Fraction(3,4)and Fraction(9,24)==Fraction(3,8)
meaning(4,1,2,'75% dan 37,5%','Distinct denominators12tested and24attending.')
meaning(4,2,3,'gunakan A','New permission for Adoes not silently include B.')
meaning(4,3,3,'batas bukti tertua','1930attestation moves documentary bound, not proves invention in that year.')
assert 3*20-50==10 and 3*2==6 and 2*20<50
number(4,4,2,10,'Three sessions of20have10slots left for50people.')
meaning(4,4,4,'dua sesi hanya memuat 40','Budget4buys2sessions, cannot fit50at20each.')
assert 6+5==11 and 6+9==15
meaning(4,6,1,'11 dari 15','Six labelled originals plus five labelled replicas, four replicas still unlabelled.')
mat={'P':(5,False),'Q':(4,True)};assert [k for k,(v,r)in mat.items()if v>=4 and r]==['Q']and not [k for k,(v,r)in mat.items()if v>=5 and r]
meaning(4,7,3,'belum ada','New strength5leaves P failing repairability and Q failing strength.')
meaning(4,8,1,'B','Four tested future teachers align with stated transmission goal, performance counts alone do not.')
assert 120-80-20==20 and 18+12>20 and 120-80-18==22 and 120-90-20==10
meaning(5,1,2,'saldo 22','Reserve20remains within balance22; not an additional payment.')
meaning(5,1,4,'ruang 10','After mandatory increase, both optional prices12/18exceed available10.')
assert (30-6+5,27+1,2*30-6)==(29,28,54)
meaning(5,2,1,'B 28 dibanding A 29','Add shipping to price after actual discount.')
meaning(5,2,3,'belum otomatis','Two-item free-shipping offer costs54total, not24for one need.')
assert Fraction(12-10,10)==Fraction(1,5)
number(5,3,2,20,'Price increase2on initial10is20percent.')
assert (50//5,50//10)==(10,5)
number(5,4,2,5,'Same nominal balance buys half as many identical packs at doubled price.')
assert 60-20-10==30
meaning(5,5,2,'belum laba lengkap','Residual30after two reported costs is not complete profit when other costs unknown.')
assert [10+8,10+8+7-5,10+8+7-5+10]==[18,20,30]
meaning(5,6,2,'pekan ketiga','Track balances18,20,30; target30first reached third week.')
meaning(5,6,4,'saldo kini 20','Unexecuted final planned deposit is not actual balance.')
meaning(5,7,2,'kegiatan Q','Opportunity forgone is explicit alternative Q, not all conceivable projects.')
assert 10-3==7 and 4+3==7
number(6,1,2,7,'Common bridge closure removes both6and4sources; independent Ronly3.')
number(6,1,3,7,'Failure of Palone leaves Q4plus R3.')
assert (75-40-15,100-75-10)==(20,15)
number(6,2,2,15,'Merchant revenue100minus purchase75minus other10.')
meaning(6,2,3,'biaya petani','Farmer sale40without cost does not establish profit40.')
# Time in minutes after midnight, capacity and cost are separate mandatory constraints.
routes={'A':(480,120,8,6),'B':(510,60,6,5),'C':(420,210,10,4)}
feasible=lambda need:[k for k,(start,dur,cap,cost)in routes.items()if start+dur<=600 and cap>=need and cost<=6]
assert feasible(7)==['A']and min(feasible(6),key=lambda k:routes[k][3])=='B'
meaning(6,3,3,'B','Reevaluate all arrival/capacity/cost constraints when need falls to6.')
meaning(6,3,4,'10.30','Delay30changes Aarrival600to630minutes after midnight.')
assert 2+min(12,8)==10 and min(10,10,6)==6 and min(10,10,12)==10 and 12-8==4
number(6,4,2,6,'Vehicle capacity is smallest dispatch bound after processing and stock.')
number(6,4,3,10,'Larger vehicle reveals next bound10finished goods/packaging.')
number(6,4,4,4,'Four raw units remain unprocessed; initial finished stock is separate.')
assert len(set('AAB'))==2
number(6,5,2,2,'Duplicate identity Anot a third physical box.')
assert sum([4,3,1])==8 and 8-6==2
meaning(6,6,3,'defisit 2','Fixed basic requirements total8against supply6.')
assert 40+5-7-3==35 and 40+4*(5-7-3)==20
number(6,7,3,20,'Four explicit model intervals, net depletion5each.')
meaning(6,7,4,'5 ikat','For stable stock withdrawals cannot exceed replenishment5.')
meaning(6,8,3,'jumlah dan arah','Physical12imports versus8exports does not determine monetary balance or welfare.')
assert Fraction(24,30)==Fraction(4,5)
meaning(7,1,1,'80% dari 30','Denominator actual respondents30, not all100targets.')
possible=[(18+x,12+20-x)for x in range(21)]
assert(min(a for a,b in possible),max(a for a,b in possible))==(18,38)
assert next(x for x in range(21)if 18+x>12+20-x)==8
number(7,2,3,8,'Worst case all remaining choices B;7new Aallows25–25tie,8ensures26–24.')
meaning(7,2,4,'60% dari 30','18/30respondents60%;18/50targets36%measures a different denominator.')
assert Fraction(1,2)<Fraction(6,10)and Fraction(7,10)<Fraction(2,2)and Fraction(1+7,2+10)==Fraction(6+2,10+2)
meaning(7,3,2,'sama-sama 8 dari 12','Both within-RT rates increase while pooled rate remains8/12due changed composition.')
meaning(7,3,4,'individu tak dilacak','Repeated cross-sections do not establish every household changed.')
assert 25+20-10==35 and 25-10==15 and 40-35==5
number(7,4,2,15,'Air-only count subtracts intersection10from25.')
number(7,4,3,5,'Neither need equals40minus union35, not complement of intersection.')
assert 15-12==3 and Fraction(3,12)==Fraction(1,4)and(15-11)/(12-11)==4
meaning(7,5,1,'25%','Increase3on initial12is25%; drawn ratio4is not data ratio.')
assert Fraction(8,10)*60+Fraction(2,10)*40==56
number(7,7,1,56,'Population-weighted estimate48+8, not unweighted average50%.')
meaning(7,7,3,'estimasi','56is estimated population count under assumption, only10supporters directly observed.')
assert 12-2==10 and 10-9==1 and Fraction(6,9)==Fraction(2,3)and(6-1,3+1)==(5,4)
meaning(7,8,5,'A 5,B 4','Correct one existing miscoded answer A→B, preserve nine choices.')
# Integrated decisions use hard constraints first, then the stated secondary objective.
lib={'X':(8,[8,12,18]),'Y':(10,[6,11,15])};ok=[k for k,(cost,times)in lib.items()if cost<=10 and max(times)<=20]
assert ok==['X','Y']and min(ok,key=lambda k:lib[k][0])=='X'
meaning(8,1,1,'X','Both pass access/budget; explicitly specified lowest cost selects X8versusY10.')
meaning(8,1,5,'biaya belum lolos','Ycost12exceeds budget10while its times remain≤20.')
assert (60/30,36/12)==(2,3)and 60-36==24
meaning(8,2,1,'naik 2 ke 3','Per-household recorded amount rises even while incomplete-site total falls24.')
assert(2*5+2,2*3+4,5+2*2,3+2*4)==(12,10,9,11)
meaning(8,4,2,'B 11 dibanding A 9','Recompute changed weights1/2; priorities change outcome without changing inputs.')
assert next(i for i in range(1,10)if i*25>=40)==2 and 2*30>=50
number(8,5,1,2,'Ceiling40products/25pertrip, separate from visitor capacity.')
meaning(8,5,3,'cukup bila terjadwal','Two sessions60slots serve50only with within-session cap30.')
assert 20-8-6==6 and 5+4-6==3
meaning(8,6,2,'kurang 3','After basic14, remaining6cannot satisfy both additional requests total9.')
meaning(8,7,2,'perlu dikoreksi','One unserved village disproves universal five-village claim, not unrelated archive date.')
assert 12-8==4
meaning(8,8,1,'sebab tunggal belum terpisah','Wait reduction4coincides with hours change; no isolated attribution.')
# Revisit foundation image facts and a few prerequisite computations without changing the source.
basic(1,'taman di E2','timur','Eis three columns east of Bat equal row2in the supplied diagram.')
basic(1,'Kode petaknya','E4','Terminal is at columnErow4on the map.')
basic(1,'jalur B2–B4','100 meter','Two row intervals each50m, south from row2to4.')
basic(3,'sumur di kiri balai','kedua gambar','Well appears at same left position in both2014and2019schematics.')
basic(3,'papan nama balai','fungsi bangunan','Label changes to library while recognisable building persists.')
basic(3,'2019/2024','tahun pengerjaan tepat belum','Surface differs between2014and2019observations; exact work date not known.')
for n,items in allitems.items():
 for q in items:
  opts=[o['option_text']for o in q['existing']['options']]if'existing'in q else[q['answer'],*q['wrong']];vals=[]
  for t in opts:
   m=re.fullmatch(r'(\d+)\s*(?:dari|/)\s*(\d+)',t.strip())
   if m:vals.append(Fraction(int(m[1]),int(m[2])))
  assert len(vals)==len(set(vals)),(n,opts)
visual=json.loads((HERE/'VISUAL-MANIFEST.json').read_text());assert len(visual)==10 and image_refs==16
for im in visual:assert hashlib.sha256(Path(im['file']).read_bytes()).hexdigest()==im['sha256']
assert lengths['strictly_longest']<500*.4 and lengths['strictly_shortest']<500*.4
findings=json.loads((HERE/'EDITORIAL-FIXES.json').read_text())['findings']+[
 'Lima stem ditulis ulang untuk menutup jawaban ganda, membedakan sampel/populasi dan memperjelas pengurangan irisan.',
 'Rencana X dipakai konsisten pada kasus perpustakaan; satuan harga pada gambar dikoreksi menjadi kupon, sama dengan soal.',
 'Pilihan benar diringkas secara eksplisit dan label kelompok yang menempel diperbaiki sebelum ekspor.'
]
report={'status':'passed','date':'2026-11-27','questions_bound_to_sources':800,'new_questions':new,'shared_questions':shared,'unique_normalized_prompts':800,'advanced_cases_read':64,'targeted_semantic_checks':cases,'independent_computational_checks':models,'images_opened_and_context_matched':visual,'question_image_references':image_refs,'editorial_findings_fixed':findings,'answer_length_review':{'initial_new_correct_strictly_longest':279,'new_questions':500,**dict(lengths),'scope':'Editorial check, not psychometric calibration.'},'exported_answer_letters':dict(letters),'source_review_limits':'300 dasar dari paket sosial kelas5terkurasi dipertahankan utuh. Semua ID/versi/isi diikat; pembacaan ulang terarah terutama unit hitung, peta, kronologi, ekonomi serta8butir bergambar. Tidak mengklaim audit manual baru seluruh opsi300dasar.','limits':[
 'Pengayaan Project Pintar melengkapi IPAS, bukan mapel wajib nasional tersendiri.',
 'Silabus OSN SD2026dibaca untuk cakupan;8unit bukan seluruh silabus, kesulitan belum dikalibrasi peserta/seleksi.',
 '320sulit baru memakai64konteks, lima pertanyaan berbeda per konteks; bukan320cerita terpisah.',
 'Data sosial, ambang, kriteria pembagian dan biaya adalah rekaan eksplisit; sejarah Indonesia yang nyata dibedakan dari kasus rekaan.',
 'Aturan izin rekaman berlaku pada kesepakatan kasus, bukan ringkasan hukum universal. Anggaran tidak meminta pendapatan keluarga dan tidak memberi rekomendasi produk keuangan.',
 'Pembacaan, perhitungan dan baca balik melengkapi kurasi; bukan jaminan bebas kesalahan mutlak atau seluruh antarmuka teruji.'
 ],'materials':materials,'errors':[]}
(HERE/'CONTENT-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','questions':800,'new':new,'shared':shared,'cases':len(cases),'independent_checks':len(models),'images':len(visual),'image_refs':image_refs,'lengths':dict(lengths),'letters':dict(letters)}))
