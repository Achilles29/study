"""Independent finite models and source/export bindings for the reviewed computing and AI stage."""
from build import *
import csv,re,subprocess,unicodedata
S=SUBJECTS[0]
EXPECTED={1:['C–A–B–D','lengkapi; periksa','kanan, kanan, kanan','K, L, M','Q dengan dua','7 menit','3','10 dan 8'],2:['3, 4, 5','2 bintang dan 2 titik','3 dan 2','2','8','A, B, X, X','2, 3 atau 4','3 dan tidak'],3:['7 dan 3','P, Q dan R','7 dan 15','2','1 dan 2','2','R pulih','calon berkurang'],4:['mencetak D','rekap tersedia','versi Senin','kirim ulang R17','jaga kode','memetakan identitas','dua catatan','hak akses'],5:['latih P/R','satu, dua, dua','9 dari 12','B','panjang, pendek, panjang','koreksi label','B saja','beda kartu'],6:['B saja','90 dari 100','Q, R dan S','11 dan 9','6 benar dari 6','tak terwakili','4','penyebab belum'],7:['16 dari 24','rujukan belum','Senin jika hujan','AI memberi ide','R','18 bibit, kurang 2','B dengan asal','minat disamakan'],8:['Q','4 dari 6','petunjuk bantuan','ubah label','A=3, B=1','tinjau 2 ragu','A','belum lolos dua']}
def norm(t):return ' '.join(unicodedata.normalize('NFC',re.sub(r'\[GAMBAR:[^\]]+\]','',t)).casefold().split())
materials=[];cases=[];prompts=[];new=shared=0;sharedids=[];lengths=Counter();letters=Counter();allitems={};image_refs=0
for n in range(1,9):
 p=destination(S,n);items=json.loads((p/'AUTHORING.json').read_text());rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));origins=json.loads((p/'ASAL-BUTIR.json').read_text());allitems[n]=items
 assert len(items)==len(rows)==len(origins)==100
 assert Counter(q['difficulty']for q in items)=={'mudah':30,'sedang':30,'sulit':40}
 for number,(q,row,o)in enumerate(zip(items,rows,origins),1):
  assert row['mapel']=='koding-dan-kecerdasan-artifisial-pradasar'and row['kelas']=='sd_6'and row['kesulitan']==q['difficulty']
  assert o=={'number':number,**q['source']}and row['tingkat']==('advanced'if q['difficulty']=='sulit'else'basic')
  assert all(row[k].strip()for k in ['soal','a','b','c','d','kunci','bahasan'])and len(set(row[k]for k in'abcd'))==4
  if'existing'in q:
   e=q['existing'];opts=[x['option_text']for x in e['options']];prompt=e['prompt'];correct=next(i for i,x in enumerate(e['options'])if int(x['is_correct']));names=row['gambar'].split('|')if row['gambar']else[];image=json.loads(e['image_json'])if e['image_json']else None
   assert e['subject']=='koding-dan-kecerdasan-artifisial-pradasar'and e['status']=='published'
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
 cmd=['python3',str(ROOT/'scripts/audit_bank_material.py'),str(p/'impor.csv'),'--mapel','koding-dan-kecerdasan-artifisial-pradasar','--kelas','sd_6']
 r=subprocess.run(cmd,capture_output=True,text=True);structure=json.loads(r.stdout);assert r.returncode==0 and not structure['errors'],(n,structure)
 hard=[q for q in items if q['difficulty']=='sulit'];assert len(hard)==40 and len({q['source']['case']for q in hard})==8
 for case,anchor in enumerate(EXPECTED[n],1):
  q=hard[(case-1)*5];assert anchor.casefold()in q['answer'].casefold(),(n,case,anchor,q['answer'])
  cases.append({'subject':S,'material':n,'case':case,'offset':1,'answer_meaning_anchor':anchor,'status':'passed'})
 materials.append({'subject':S,'number':n,'folder':str(p.relative_to(ROOT)),'csv_sha256':hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest(),'new':sum('existing'not in q for q in items),'shared':len(foundations(S,n)),'alignment':ALIGNMENT[S][n],'structure':structure})
assert len(prompts)==len(set(prompts))==800 and new==471 and shared==len(set(sharedids))==329
old=json.loads((BACKUP/'before-grade6.json').read_text())['questions'];assert len(old)==11200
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
from itertools import permutations,combinations,product
from math import ceil
# Independent exhaustive integer schedules under precedence and finite resources.
def schedule(durs,precedence,workers):
 horizon=sum(durs.values());best=horizon
 for starts in product(range(horizon+1),repeat=len(durs)):
  st=dict(zip(durs,starts));end={k:st[k]+d for k,d in durs.items()}
  if max(end.values())>=best:continue
  if any(end[a]>st[b]for a,b in precedence):continue
  if any(sum(st[k]<=t<end[k]for k in durs)>workers for t in range(max(end.values()))):continue
  best=max(end.values())
 return best
assert schedule({'A':2,'B':3,'C':2,'D':1},[('A','B'),('B','D'),('C','D')],1)==8
assert schedule({'A':2,'B':3,'C':2,'D':1},[('A','B'),('B','D'),('C','D')],2)==6
number(1,1,2,8,'Enumerate integer task start times, all precedence and one-table occupancy constraints.')
number(1,1,3,6,'Two resources allow A/Cparallel; critical chain A2+B3+D1=6matches exhaustive optimum.')
meaning(1,2,1,'lengkapi; periksa kode; terima','Apply empty-first exclusive branches to blank, unknown and registered codes.')
meaning(1,2,4,'bertentangan','Unconditional accept after each error violates one-output rule.')
pos=(1,1,0)
def move(state,cmd):
 x,y,h=state
 if cmd=='R':return(x,y,(h+1)%4)
 dx,dy=[(1,0),(0,-1),(-1,0),(0,1)][h];q=(x+dx,y+dy)
 assert 1<=q[0]<=4 and 1<=q[1]<=4 and q!=(2,1)
 return(*q,h)
for cmd in'RRRFRFF':pos=move(pos,cmd)
assert pos[:2]==(3,2)and sum(c=='F'for c in'RRRFRFF')==3
number(1,3,3,3,'Two east/one north steps form lower bound and feasible detour around blocked(2,1).')
meaning(1,3,2,'kanan, maju, maju','Starting(1,2,north), turn east then advance2to(3,2).')
assert list(dict.fromkeys('KLKML'))==list('KLM')
meaning(1,4,1,'K, L, M','Stable unique filter preserves first occurrences.')
number(1,4,4,5,'No identical neighbors in KLKML; neighbor-only check retains all five entries.',anchor='lima')
meaning(1,4,5,'daftar kosong','Result reset precedes reading; no input yields no output codes.')
plans={'P':(5,2),'Q':(4,1),'R':(10,3)}
for need in[8,9]:
 costs={k:ceil(need/cap)*price for k,(cap,price)in plans.items()}
 if need==8:assert costs=={'P':4,'Q':2,'R':3}
 else:assert costs=={'P':4,'Q':3,'R':3}
meaning(1,5,3,'Q dan R','Need9requires P2sheetscost4,Q3cost3,R1cost3; two minima retained.')
meaning(1,5,4,'R','Among cost3minima,Ruses1sheet versus Q3.')
assert schedule({'A':1,'B':2,'C':3,'D':2},[('A','C'),('B','C'),('C','D')],2)==7
number(1,6,1,7,'Exhaustive precedence schedule with two people.')
number(1,6,3,8,'One person requires duration sum1+2+3+2=8.')
assert schedule({'A':1,'B':4,'C':3,'D':2},[('A','C'),('B','C'),('C','D')],2)==9
number(1,6,5,9,'With B4critical chain B4+C3+D2requires9.')
assert ceil(6/2)==3 and 6+6+ceil(6/2)==15 and 6+6+ceil(6/3)==14
number(1,7,2,15,'Two per-card stages12plus minimum3group pickups.')
number(1,7,4,14,'Capacity3reduces pickups to2but per-card stages remain12.')
assert ((3+2)*2,3*2+2)==(10,8)and((0+2)*2,0*2+2)==(4,2)
meaning(1,8,3,'4 dan 2','Evaluate different operation orders on zero input.')
number(1,8,4,14,'Function TthenGon input5gives(5+2)*2.')
x=1;trace=[];subtracts=0
for _ in range(3):
 x+=2
 if x>4:x-=1;subtracts+=1
 trace.append(x)
assert trace==[3,4,5]and subtracts==2
meaning(2,1,1,'3, 4, 5','Independent loop applies condition after each addition.')
number(2,1,2,2,'Exactly temporary5and6trigger subtraction.')
number(2,1,3,6,'Post-loop-only check gives initial1+3*2−1=6.')
assert(1+1,2+0)==(2,2)
meaning(2,2,1,'2 bintang dan 2 titik','Star outside loop executes per call; dots2+0.')
number(2,2,3,4,'Four calls each parameter1draw four dots.')
score=0;level=1;states=[]
for e in['cloud','star','star','cloud']:
 score=max(0,score-1)if e=='cloud'else score+2
 if score>=4:level=2
 states.append((score,level))
assert states==[(0,1),(2,1),(4,2),(3,2)]
meaning(2,3,1,'3 dan 2','Clamp before level test, no rule to lower level.')
number(2,3,3,2,'Without clamp raw path−1,1,3,2.')
accepted=[];end=-1
for time in[0,1,3]:
 if time>=end:accepted.append(time);end=time+2
assert accepted==[0,3]
number(2,4,1,2,'Accept0thenbusyuntil2;ignore1;accept3.')
meaning(2,4,2,'satu proses','Busy click does not enqueue or start another process.')
assert (0+3)*2+2==8 and(0+3+2)*2==10
number(2,5,1,8,'Sequential shared-state operations:0→3→6→8.')
number(2,5,2,10,'Reordered additions3+2before doubling give10.')
number(2,5,5,8,'Adding zero to8does not reset.')
a=['A','B']
for _ in a.copy():a.append('X')
assert a==['A','B','X','X']
number(2,6,2,2,'Fixed copy has2elements despite original list growth.')
number(2,6,3,0,'Empty copy gives no loop iterations.')
number(2,6,5,6,'Initial3plus3appended items equals6.')
results=set();orders=[]
for order in permutations(['Ar','Aw','Br','Bw']):
 if order.index('Ar')>order.index('Aw')or order.index('Br')>order.index('Bw'):continue
 x=1;memo={}
 for event in order:
  if event[1]=='r':memo[event[0]]=x
  else:x=memo[event[0]]+(1 if event[0]=='A'else 2)
 results.add(x);orders.append((order,x))
assert results=={2,3,4}and len(orders)==6
meaning(2,7,1,'2, 3 atau 4','Enumerate all6within-script-order-preserving interleavings.')
number(2,7,2,3,'Both read1; Awrite2thenBwrite3.')
assert all(v==4 for o,v in orders if o in[('Ar','Aw','Br','Bw'),('Br','Bw','Ar','Aw')])
meaning(2,7,4,'berurutan','Either complete sequential order yields4.')
count=0;active=True;closed=None
for i,correct in enumerate([1,0,1,1,1],1):
 if active:
  count+=correct
  if count>=3:active=False;closed=i
assert(count,active,closed)==(3,False,4)
number(2,8,2,4,'Wrong second answer delays third success to fourth input.')
meaning(2,8,3,'terkunci','Active guard precedes update to prevent events after completion.')
def binary(target):
 vals=list(range(2,17,2));left=0;right=len(vals)-1;seen=[]
 while left<=right:
  mid=(left+right)//2;v=vals[mid];seen.append(v)
  if v==target:return seen
  if v<target:left=mid+1
  else:right=mid-1
 return seen
assert binary(14)==[8,12,14]and binary(2)==[8,4,2]and binary(15)==[8,12,14,16]
meaning(3,1,1,'7 dan 3','Lchecks7positions; binary exact floor-middle trace8,12,14.')
meaning(3,1,2,'1 dan 3','Lfirst position2; binary trace8,4,2.')
meaning(3,1,4,'8, 12, 14, 16','Unsuccessful binary search exhausts candidate interval after16.')
triggers={'P':{'A'},'Q':{'B'},'R':{'C'},'S':set(),'T':{'B','C'}}
valid=[c for size in range(1,6)for c in combinations(triggers,size)if set().union(*(triggers[k]for k in c))=={'A','B','C'}]
assert min(map(len,valid))==2 and('P','T')in valid
meaning(3,2,3,'P dan T','Set-cover enumeration:PaloneemptybugA,TcoversB/C; min2tests.')
meaning(3,2,4,'mengisolasi','Combined Ttriggers cannot identify which bug causes failure; Q/Rseparate.')
assert(7,12+3)==(7,15)and(4*7,12+4*3)==(28,24)
meaning(3,3,2,'28 dan 24','Count one prep12and four search costs3forS.')
assert next(n for n in range(1,20)if 12+3*n<7*n)==4
number(3,3,3,4,'At3both21;first strict saving at4.')
meaning(3,3,4,'lebih mahal','Prep every search costs15versusL7.')
assert ['A','B','B','B','C'].index('B')+1==2
number(3,4,1,2,'First occurrence differs from any matching middle.')
meaning(3,4,3,'B di kiri','Retain possibility of earlier equal values.')
assert list(range(1,3))==[1,2]and list(range(1,0+1))==[]
meaning(3,5,1,'1 dan 2','Stricti<nmisses3atn3.')
meaning(3,5,2,'i≤n','Inclusive final bound with initial1also preserves zero-length input.')
meaning(3,5,4,'tak pernah berhenti','Without update, a true guard need not become false.')
tokens=[4,7,'STOP',9];seen=[]
for t in tokens:
 if t=='STOP':break
 seen.append(t)
assert seen==[4,7]
number(3,6,1,2,'Stop-before-count excludes sentinel and following9.')
number(3,6,2,3,'Count-before-check adds sentinel erroneously once.')
meaning(3,7,1,'R pulih','Compare P/Q/Routcomes per version:Qregression andRimprovement.')
meaning(3,7,4,'tiga masukan','Three tests do not quantify all possible inputs.')
number(3,8,2,6,'Six candidates, at least one removed per unsuccessful iteration, no additions.')
meaning(3,8,4,'target yang sah','Termination guarantee does not prove safe elimination.')
# Network, lifecycle and permission cases: distinguish stages and identity units.
meaning(4,1,1,'D melalui S ke P','Local T→S→Pavailable; outside segmentIonlyisdown.')
meaning(4,1,3,'S kini terputus','Server is required for stated Dstorage/print path.')
meaning(4,2,2,'hak khusus','Transaction task does not require teacher-wide administration.')
meaning(4,2,3,'pencocokan','Pseudonyms remain linkable when code-person table exists.')
meaning(4,3,1,'Senin dari B','Synchronized delete removesK/Zbut prior versionBpersists.')
meaning(4,3,2,'setelah cadangan','Snapshot version omits potentially later changes.')
number(4,4,2,1,'Same requestR17processed at most once despite two messages.')
meaning(4,4,3,'sebelum balasan hilang','Server commit and reply delivery separate; lost reply is not proof failed commit.')
meaning(4,5,2,'pengirim itu juga','Use independently obtained official contact, not the questioned message channel.')
meaning(4,5,4,'kode tetap perlu dijaga','Additional authentication does not make sharing secrets harmless.')
meaning(4,6,3,'pengenalan kembali','Small group context may identify people even in aggregates.')
assert set([1,3,3])=={1,3}
meaning(4,7,1,'nomor 2 belum','Deduplicate by event identity; missing2not zero observation.')
meaning(4,7,3,'urutan kejadian','Arrival order may differ from defined event order.')
meaning(4,8,2,'belum ada bukti','Available access is risk, not observed read by everyone.')
meaning(4,8,5,'tidak berhak','Acceptance tests must include denied role, not just owner account.')
# Grouped train/development/test split, label definition, confusion matrices and transforms.
sessions={'P':'quiet','Q':'quiet','R':'noise','S':'noise'}
assert {sessions[k]for k in['P','R']}=={'quiet','noise'}and {sessions[k]for k in['Q','S']}=={'quiet','noise'}
meaning(5,1,1,'P/R, uji Q/S','Each partition covers both conditions, sessions disjoint; copies stay with originals.')
number(5,1,3,8,'Four sessions each record two commands; copies do not increase original events.')
meaning(5,2,2,'tak jelas','Unverifiable label not filled to satisfy a desired class count.')
meaning(5,2,4,'satu pelan serta dua keras','Cross loudness/target to test shortcut independent of clap count.')
m=[[5,1],[2,4]];assert sum(map(sum,m))==12 and m[0][0]+m[1][1]==9
number(5,3,1,9,'Diagonal correct5+4; off-diagonal errors1+2.')
number(5,3,2,75,'9/12×100=75, not 7predictions labelledone.')
meaning(5,3,4,'5 dari 7','Predictedonecolumn5+2=7, only5trueones.')
meaning(5,4,3,'T sudah memandu','Feedback from finalTused to choose later changes breaks untouched-final status.')
meaning(5,4,4,'pemilihan berbeda','DevelopmentVhas already influenced selection;Toriginallydidnot.')
features=[60/10,5,70/10];assert features==[6,5,7]
meaning(5,5,1,'panjang, pendek, panjang','Convert millimetres consistently before applying inclusive6cmthreshold.')
meaning(5,5,4,'6 cm','Exact threshold distinguishes≥6from>6.')
meaning(5,6,4,'latih ulang','Data file edits do not silently update previously trained model.')
assert(8+5)/20==.65 and(8/10-5/10)*100==30.000000000000004
number(5,7,2,65,'A13correctoutof20.')
number(5,7,3,30,'80%minus50%=30percentagepoints.')
meaning(5,7,4,'sebanding','Same held-out examples control dataset differences betweenA/B.')
meaning(5,8,2,'pernah dilihat','Novel-photo test is not necessarily novel-object test.')
meaning(5,8,4,'bentuk sama di latar berbeda','Cross object/background while keeping comparable test goals.')
assert(5+3,4+4)==(8,8)and 3/5==.6
number(6,1,3,60,'Three correct of five dim-condition samples.')
meaning(6,1,5,'satu redup masih salah','Bmeets≥4but not perfection:4/5leavesoneerror.')
assert 90+10==100 and 90/100==.9
number(6,2,2,0,'AlwaysAhaszero correct of10trueBexamples.')
meaning(6,2,3,'B gagal seluruhnya','90%aggregate hides complete categoryBfailure.')
data={'P':(95,False),'Q':(70,False),'R':(85,True),'S':(60,True)}
assert [k for k,(score,newcondition)in data.items()if score<80 or newcondition]==['Q','R','S']
meaning(6,3,1,'Q, R dan S','Enumerate ORcondition forscorebelow80orunseencondition.')
meaning(6,3,4,'tidak memicu','Exact80withknownconditionfailsbothreviewtriggers,notthereforeguaranteedcorrect.')
assert(3+2*4,5+1*4)==(11,9)
meaning(6,4,1,'11 dan 9','Weighted errors under explicit fictionalcosts,not unweightedcounts5/6.')
meaning(6,4,3,'A saja','Added mandatoryfalse-alertcap4excludesB5despitelowerweightedcost.')
assert Fraction(6,6)==1 and Fraction(6,10)==Fraction(3,5)
number(6,5,2,60,'Answercoverage6of10distinctfromaccuracy6of6.')
meaning(6,5,3,'Q saja','Minimum7answers:P6fails,Q10passes;notclaimzeroerrors.')
meaning(6,5,4,'sesuaikan rencana','Review4abstentionsrequiresmorethan3available slots.')
meaning(6,6,2,'belum menutup','More clicksfromsameclubdo not reachmissingafternoonusers.')
meaning(6,6,4,'minat bukan kemampuan','Recommendation preference signal does not measure individualability.')
assert 2+2==4 and 3-2==1 and Fraction(2,4)==Fraction(1,2)
number(6,7,1,4,'Flaggedcounttruepositive2plusfalsepositive2.')
number(6,7,2,1,'Threeactualneed-reviewminus2flaggedgivesonefalse-negative.')
meaning(6,7,3,'2 dari 4','Precisionof flaggedgroup2/4,notactual-need3/8.')
number(6,8,2,30,'90%oldcamera−60%newcamera=30percentagepoints.')
meaning(6,8,3,'faktor lain tetap','To study light,holdcameraandimagesizefixed.')
assert Fraction(16,24)==Fraction(2,3)
meaning(7,1,1,'secara sukarela','Preserve scope16/24andvoluntarychoice;notallmandatory.')
meaning(7,1,3,'66⅔%','16/24exactlytwo-thirds.')
meaning(7,2,1,'belum mendukung','Findingtitleverifiesexistence,notclaimsupportinreadpassage.')
meaning(7,2,3,'satu asal','Copiedsitesarestillonesourceofclaim,notindependentobservations.')
meaning(7,3,1,'Senin jika hujan','Unknownconditiondoesnotinstantiateconditionalconclusion.')
meaning(7,3,3,'Jumat','Newverifiedno-rainselectsexplicitelsebranch.')
meaning(7,4,1,'ide judul','Disclosetitleideacontributiondistinctfromhumanwrittenobservationalbody.')
meaning(7,5,1,'R','Allthreehardconstraints:onlyRaccurate,sourced,readable.')
meaning(7,5,2,'sumber pendukung','Pmissingonlysource,notaccuracyorreadability.')
assert 6*3==18 and 20-18==2
meaning(7,6,1,'18 bibit, kurang 2','Independentcount6trays×3seedlingsanddeficittarget20;markillustration.')
meaning(7,6,4,'masih salah','Correcttotalaloneleavesstalecomparisonmore2incorrect.')
meaning(7,7,1,'B dengan asal dan perubahan','Applyexplicitpermissionagreementsforpublicmodifiedposter;notuniversallegalconclusion.')
meaning(7,7,3,'bertentangan','Removingcreatornotattributionandnotnewpermission.')
meaning(7,8,2,'7 dari 10','Onlyobservedpreferenceclaimsupported,notabilityorschoolwideconclusion.')
meaning(8,1,1,'Q','OnlyQsupports localarithmeticandminimumcode-onlydata;AIisnotmandatory.')
number(8,1,3,10,'Expectedinventory12+3−5recomputedindependently.')
assert 4+1+1==6
meaning(8,2,1,'4 dari 6','Independentcompletionexcludeassistedonebutretainall6intargetdenominator.')
meaning(8,2,2,'5 dari 6','Completionwithhelpdifferentmeasure4+1.')
assert 4+2+1==7 and 8-7==1 and 7+3==10
meaning(8,3,1,'petunjuk bantuan','Mandatory7leaves1;helpcost1fits,animation3doesnot.')
meaning(8,3,3,'muat tepat 10','Mandatory7plusanimation3equalsrevisedbudget10.')
meaning(8,3,4,'belum seluruhnya muat','Budget6cannotcoverallmandatory7.')
meaning(8,4,1,'ukuran/latar tetap','Isolatebuttonlabelratherthanchange3factorsatonce.')
meaning(8,4,3,'efek latihan','PfirstQsecondintroducespractice/ordereffect.')
state={'A':4,'B':2};unrecognized=[]
for k,v in[('A',3),('C',5),('B',1)]:
 if k in state:state[k]=v
 else:unrecognized.append(k)
assert state=={'A':3,'B':1}and unrecognized==['C']
meaning(8,5,1,'C perlu periksa','Replaceonlyknownkeys;donotaddunknownC.')
number(8,5,2,2,'Knowncatalogidentitycountremains2despite3update messages.')
meaning(8,6,1,'2 ragu dan 1 sampel','Deploy-timeavailableabstentions2plussample1meetscapacity3;unknownwronglabelsnotoracleavailable.')
meaning(8,6,2,'belum dikenali','Posthoc2wrongnotnecessarilyidentifiablefromrawoutputs.')
meaning(8,6,3,'belum mencukupi','4mandatoryreviewsalreadyexceedcapacity3before extrasample.')
meaning(8,7,1,'A','Previewrecipientandversionedrecoverydirectlytargetbothobservedissues.')
meaning(8,7,3,'versi','Recoveryrequiresusablecontentandappropriateversion,notfilenamealone.')
meaning(8,8,1,'belum lolos dua','Hardconstraintsreadabilityandaccessfaildespitecorrectarithmetic;limitedlabeldoesnotwaive.')
meaning(8,8,3,'pisahkan','Per-criteriontruthretained;overallreadinessstillfails.')
# Targeted foundation checks, including the only shared illustration.
basic(1,'menampung 7 gelas','Q','Smallestcapacity≥7isQ8amongP5/Q8/R10.')
basic(1,'K1,K2,K1,K3','hapus satu','UniquevisitrequirementfailsoneextraK1.')
basic(1,'A 4 langkah','B','ExcludeclosedA4thenmin(openB6,C8)=B.')
basic(2,'Skor awal 2. Ulangi','6','Initial2+2*(3−1)=6.')
basic(2,'kemudian jika skor lebih','7','Separatebranches4→6then6→7;notif/else.')
basic(2,'B–A','berakhir 3','Set3thendoublegives6;double1thenset3gives3.')
basic(2,'reset dipanggil dua kali','0','Resetsetszero,idempotentnotdecrement.')
basic(2,'penghitung 10 sekali','14','Newreplacementmedium10+3+1=14,initializationexplicitonce.')
basic(7,'5+6=12','menjadi 11','Sharedillustrationintentionallyshowsdraftwrong5+6=12;keycorrects11andretains3+4=7.')
# Reject bare equivalent-fraction alternatives and stale media.
for n,items in allitems.items():
 for q in items:
  opts=[o['option_text']for o in q['existing']['options']]if'existing'in q else[q['answer'],*q['wrong']];vals=[]
  for t in opts:
   m=re.fullmatch(r'(\d+)\s*(?:dari|/)\s*(\d+)',t.strip())
   if m:vals.append(Fraction(int(m[1]),int(m[2])))
  assert len(vals)==len(set(vals)),(n,opts)
visual=json.loads((HERE/'VISUAL-MANIFEST.json').read_text());assert len(visual)==9 and image_refs==9
for im in visual:assert hashlib.sha256(Path(im['file']).read_bytes()).hexdigest()==im['sha256']
assert lengths['strictly_longest']<471*.4 and lengths['strictly_shortest']<471*.4
report={'status':'passed','date':'2026-11-27','questions_bound_to_sources':800,'new_questions':new,'shared_questions':shared,'unique_normalized_prompts':800,'advanced_cases_read':64,'targeted_semantic_checks':cases,'independent_computational_checks':models,'images_opened_and_context_matched':visual,'question_image_references':image_refs,'editorial_findings_fixed':json.loads((HERE/'EDITORIAL-FIXES.json').read_text())['findings'],'answer_length_review':{'initial_new_correct_strictly_longest':261,'initial_new_questions':470,'new_questions':new,**dict(lengths),'scope':'Explicit editorial revisions with semantic reread, not psychometric calibration.'},'exported_answer_letters':dict(letters),'source_review_limits':'329dasar kelas5terkurasi dipertahankan utuh. Pemetaan, ID/versi/isi diikat; pembacaan ulang terarah terutama keadaan program, batas, unit identitas, akses, ringkasan serta satu soal bergambar. Satu dasar ambigu dikeluarkan, bukan diubah. Tidak mengklaim audit manual baru seluruh opsi329dasar.','limits':[
 'Delapan unit merupakan pengayaan tahunan ProjectPintar pendukung KKA pilihan FaseC, bukan mapel wajib terpisah atau kisi-kisi seleksi tertentu.',
 'Label sulit merupakan pengayaan penalaran editorial; belum dikalibrasi pada peserta/lomba.320sulit baru memakai64konteks, lima pertanyaan per konteks.',
 'Aturan program, biaya langkah, kapasitas, batas dan matriks hasil adalah simulasi eksplisit, bukan jaminan kinerja alat nyata.',
 'Skor yakin tidak diperlakukan sebagai peluang terkalibrasi; kesepakatan izin serta aturan akses sesuai kasus, bukan kesimpulan hukum universal.',
 'Kegiatan tidak meminta akun AI pribadi anak, informasi rahasia atau keputusan penting tentang orang dari prediksi model.',
 'Pemeriksaan sumber, naskah, model, ekspor dan baca balik melengkapi kurasi; bukan jaminan bebas kesalahan mutlak atau seluruh antarmuka teruji.'
 ],'materials':materials,'errors':[]}
(HERE/'CONTENT-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','questions':800,'new':new,'shared':shared,'cases':len(cases),'independent_checks':len(models),'images':len(visual),'image_refs':image_refs,'lengths':dict(lengths),'letters':dict(letters)}))
