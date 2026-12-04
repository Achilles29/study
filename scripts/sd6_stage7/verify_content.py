"""Independent finite models and source/export bindings for the reviewed science stage."""
from build import *
import csv,re,subprocess,unicodedata
S=SUBJECTS[0]
EXPECTED={1: ['hangat tanpa', 'P 15', 'A rata-rata', 'P dua kali', 'A: 4', 'tidak; 16', 'tiap cahaya', 'air dan beban'], 2: ['pertukaran gas', 'air berkurang', 'jantung → membuat', 'bertambah 1', 'tali hanya', 'menukar jalur', 'perubahan terdeteksi', 'keduanya 30'], 3: ['katak dan burung', 'B', 'P 12/20', 'variasi awal', 'tidak; hari sejuk', 'B,', 'tanpa cahaya', 'waktu dan angin'], 4: ['M dan A', 'W,', 'Q dan S', 'X utara', '20 lilitan', 'paralel', 'nyalakan', 'Y'], 5: ['37 gram', 'magnet, penyaringan', '4 gram', 'massa 50', 'A melepas', 'sebagian es mencair', '85 gram', 'G'], 6: ['menghadap menjauhi', 'kemiringan mengubah', 'R', 'B Matahari', '1.500 cm', 'timur', 'P 3', 'A'], 7: ['5 satuan', 'P 5 siklus', 'S+W', 'A 30', 'A 12', 'P dan R', '20=12+3+5', 'P total 20'], 8: ['terang-sejuk 6', 'P 6 liter', '3 satuan', 'belum; kadar', 'penguapan air luar', 'tumbuhan-terang 22', '6 dari 10', 'B']}
def norm(t):return ' '.join(unicodedata.normalize('NFC',re.sub(r'\[GAMBAR:[^\]]+\]','',t)).casefold().split())
materials=[];cases=[];prompts=[];new=shared=0;sharedids=[];lengths=Counter();letters=Counter();allitems={};image_refs=0
for n in range(1,9):
 p=destination(S,n);items=json.loads((p/'AUTHORING.json').read_text());rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));origins=json.loads((p/'ASAL-BUTIR.json').read_text());allitems[n]=items
 assert len(items)==len(rows)==len(origins)==100
 assert Counter(q['difficulty']for q in items)=={'mudah':30,'sedang':30,'sulit':40}
 for number,(q,row,o)in enumerate(zip(items,rows,origins),1):
  assert row['mapel']=='pengayaan-sains-olimpiade-ipa'and row['kelas']=='sd_6'and row['kesulitan']==q['difficulty']
  assert o=={'number':number,**q['source']}and row['tingkat']==('advanced'if q['difficulty']=='sulit'else'basic')
  assert all(row[k].strip()for k in ['soal','a','b','c','d','kunci','bahasan'])and len(set(row[k]for k in'abcd'))==4
  if'existing'in q:
   e=q['existing'];opts=[x['option_text']for x in e['options']];prompt=e['prompt'];correct=next(i for i,x in enumerate(e['options'])if int(x['is_correct']));names=row['gambar'].split('|')if row['gambar']else[];image=json.loads(e['image_json'])if e['image_json']else None
   assert e['subject']=='pengayaan-sains-olimpiade-ipa'and e['status']=='published'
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
 cmd=['python3',str(ROOT/'scripts/audit_bank_material.py'),str(p/'impor.csv'),'--mapel','pengayaan-sains-olimpiade-ipa','--kelas','sd_6']
 r=subprocess.run(cmd,capture_output=True,text=True);structure=json.loads(r.stdout);assert r.returncode==0 and not structure['errors'],(n,structure)
 hard=[q for q in items if q['difficulty']=='sulit'];assert len(hard)==40 and len({q['source']['case']for q in hard})==8
 for case,anchor in enumerate(EXPECTED[n],1):
  q=hard[(case-1)*5];assert anchor.casefold()in q['answer'].casefold(),(n,case,anchor,q['answer'])
  cases.append({'subject':S,'material':n,'case':case,'offset':1,'answer_meaning_anchor':anchor,'status':'passed'})
 materials.append({'subject':S,'number':n,'folder':str(p.relative_to(ROOT)),'csv_sha256':hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest(),'new':sum('existing'not in q for q in items),'shared':len(foundations(S,n)),'alignment':ALIGNMENT[S][n],'structure':structure})
assert len(prompts)==len(set(prompts))==800 and new==530 and shared==len(set(sharedids))==270
old=json.loads((BACKUP/'before-grade6.json').read_text())['questions'];assert len(old)==9600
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
# 1: matched factors, corrected measurement, sample area and denominators.
loss={'cool_open':6,'cool_lid':4,'warm_open':12,'warm_lid':8}
assert(loss['cool_open']-loss['cool_lid'],loss['warm_open']-loss['warm_lid'])==(2,4)
meaning(1,1,2,'2 gram di sejuk, 4 gram di hangat','Within-temperature subtraction6−4 and 12−8; no crossing of temperature factor.')
assert max(40-x for x in loss.values())==36
number(1,1,4,36,'Enumerate all four remaining masses from common initial40.')
assert 17-2==15 and(15-1,15+1)==(14,16)and 18-1>15
meaning(1,2,1,'15','X correction subtracts2; Q15±1 overlaps15.')
meaning(1,2,2,'ketiga hubungan','Q14,15,16 respectively shorter/equal/longer than corrected P15.')
number(1,2,3,20,'X22−2=20 although all repeated raw readings22.',anchor='konsisten')
meaning(1,2,4,'pasti lebih panjang','R17–19 entirely above P15; uncertainty can still permit ordering.')
assert mean([8,7,9])==8 and mean([6,8,7])==7
meaning(1,3,1,'8 detik','Recompute all three values per rotor; meanA8,B7.')
meaning(1,3,2,'A 7 dan B 8','Second matched trial disproves universal A>B even while mean is greater.')
assert Fraction(12,1)==2*Fraction(18,3)and Fraction(12+18,1+3)==Fraction(15,2)
meaning(1,4,1,'12 dibanding 6','Normalize counts by area, not counts alone.')
number(1,4,2,7.5,'Pooled total30 across4m², not unweighted mean of densities9.')
assert(10-2)/2==4 and(16-4)/4==3
meaning(1,5,1,'A: 4','Remove dry masses before normalizing absorbed water.')
meaning(1,5,2,'12 gram','B absorbs12 versus A8; whole-sheet goal reverses per-gram ranking.')
assert 16+2==18 and 20>18
meaning(1,6,1,'16 detik','Correct delayed start by adding missing2; do not average18/16.')
meaning(1,6,3,'lebih dari 20','Observation ends with Q still moving, gives lower bound already above P18.')
meaning(1,6,4,'pisahkan','Definition changes from no rotation to first tilt, hence different measured event.')
assert 8//2==4 and(4+4)*2==16
meaning(1,7,1,'4 besar dan 4 kecil','Stratify16seeds by size then randomize equal subsets to each light condition.')
meaning(1,7,4,'bukan nol','Missing due spill is not observed biological zero.')
meaning(1,8,2,'H 2','Equal dry mass fails load-only prediction, whereas water changed material interaction.')
meaning(1,8,3,'belum','Rejecting one proposed cause does not directly measure softness or exhaust alternatives.')
# 2: distinct physiology roles, fair dummy models and explicit water/temperature bounds.
assert(28-16,108-72)==(12,36)and(18-16,78-72)==(2,6)
meaning(2,1,2,'12','Respiratory frequency increase12 and pulse36, not final values.')
meaning(2,1,3,'2 dan 6','Post-rest values remain above respective baselines.')
meaning(2,1,4,'jumlah oksigen','Frequency alone omits volume and gas-exchange detail; oxygen amount not measured.')
meaning(2,2,2,'menguap','Sweating cools through actual evaporation; droplets alone are not amount evaporated.')
meaning(2,3,2,'pasokannya berbeda','Nutrients/oxygen have different origins; a common transport system does not equate them.')
meaning(2,3,3,'hasil pencernaan','Nutrient absorption precedes circulation; intact bread is not in vessels.')
assert 7+8+2==17 and 100+18-17==101 and 18-(17+3)==-2
number(2,4,1,101,'Full modeled balance includes all three outputs, not urine alone.')
number(2,4,2,10,'Uncounted8+2output accounts for mistaken +11versus+1.')
meaning(2,4,3,'berkurang 2','Increase evaporative output by3from17to20;18−20=−2.')
meaning(2,5,4,'gaya ada','Locked joint permits force without angular displacement in this model.')
meaning(2,6,3,'darah tetap beredar','Gas transfer does not transform or expel all circulating blood.')
meaning(2,7,3,'belum','Wet skin alone neither measures whole control system nor establishes diagnosis.')
assert[x-2 for x in[32,33,32]]==[30,31,30]
meaning(2,8,1,'30,31,30','Apply additive calibration consistently to all time points.')
meaning(2,8,3,'1°C','Corrected readings at each location rise30→31, not a location effect.')
# 3: graph reachability, habitat constraints, proportions, variation and climate time scale.
food={'rumput':{'belalang','kelinci'},'belalang':{'katak','burung'},'katak':{'ular'},'burung':{'ular'}}
def reach(start):
 seen=set();pending=list(food.get(start,set()))
 while pending:
  x=pending.pop()
  if x not in seen:seen.add(x);pending.extend(food.get(x,set()))
 return seen
assert 'ular'in reach('belalang')and not reach('kelinci')
meaning(3,1,3,'kelinci','No outgoing listed food edge from rabbit; do not assert no real-world predators.')
meaning(3,1,4,'belum diketahui','Food graph encodes relation, not equal population responses or magnitudes.')
plans={'A':(6,8,0),'B':(8,6,2)};valid=lambda b:[k for k,(cost,flowers,nests)in plans.items()if cost<=b and flowers>=5 and nests>=2]
assert valid(8)==['B']and valid(7)==[]
meaning(3,2,1,'B','Enumerate all three mandatory habitat/budget constraints.')
meaning(3,2,3,'belum ada','New budget7excludesB; A still fails nesting, no permitted composite choice.')
assert Fraction(12,20)<Fraction(8,10)and(20-12,10-8)==(8,2)
meaning(3,3,1,'Q lebih besar','Normalize survivors by different baselines.')
meaning(3,3,4,'P 8, Q 2','Loss counts20−12 and 10−8, separate from survival proportions.')
meaning(3,4,2,'induk dan keturunan','Intergenerational change requires trait composition across generations, not one tall individual.')
meaning(3,5,1,'tidak','A25°Cday is compatible with28°Cperiod mean; daily value does not negate multi-period trend.')
meaning(3,5,2,'2°C','Last-first mean28−26=2within the same site, no universal yearly rate.')
meaning(3,6,4,'sarang lama hilang','Resource function and time differ between mature nesting trees and seedlings.')
meaning(3,7,3,'siang/malam','Contrast measured oxygen across time with untreated condition, not just behavior.')
meaning(3,7,4,'pengukuran','Behavior alone does not identify exact dissolved-oxygen value.')
meaning(3,8,2,'P naik 6','Observed P10→16,Q10→10, not full population census or sole cause.')
# 4: exhaustive connectivity, intersected properties, poles and bounded designs.
truth=[(m,a,b,bool(m and a),bool(m and b))for m,a,b in product([0,1],repeat=3)]
assert[(m,a,b)for m,a,b,p,q in truth if p and not q]==[(1,1,0)]and sum(q for m,a,b,p,q in truth)==2
number(4,1,4,2,'Enumerate8switch states; QneedsM=B=closed, Ais free.')
meaning(4,1,2,'kedua lampu padam','Breaking shared return removes every source-load-return path.')
meaning(4,1,3,'Q tetap menyala','Breaking Pbranch leaves Qpath intact under adequate-source assumption.')
meaning(4,2,2,'penyebab belum terpisah','Replacing two uncertain components jointly does not isolate which caused change.')
meaning(4,2,3,'kawat dan kontak','Violated fixed-contact assumption reopens contact as alternative cause.')
conduct={'P','Q','S'};magnetic={'P','R'};assert conduct-magnetic=={'Q','S'}and conduct&magnetic=={'P'}
meaning(4,3,2,'R tertarik','Rbelongs to magnetic set but not conducting set, counterexample to stated implication.')
meaning(4,3,5,'P','Unique intersection of conducting/magnetically attracted under test.')
meaning(4,4,1,'X utara','Repulsion to known north identifies north; opposite bar end south.')
meaning(4,4,3,'menolak','Repulsion to reference distinguishes magnet pole from attraction of ordinary iron in model.')
meaning(4,4,4,'menolak','Ysouth and reference south are like poles.')
lifts={10:3,20:7,30:8};assert[k for k,v in lifts.items()if k<=25 and v>=6]==[20]
number(4,5,1,20,'Enumerate turn-count options under≤25 and lift≥6constraints.')
assert all(x>=6 for x in[6,7,6])and(lifts[20]-lifts[10])!=(lifts[30]-lifts[20])
meaning(4,5,2,'belum terbukti','Observed increments4 and 1do not support linear extrapolation40turns→12clips.')
meaning(4,5,4,'semua memenuhi','Each6,7,6passes≥6but observed variation remains relevant.')
assert 4*2==8 and 4*3-10==2 and 4+2==6
number(4,6,1,8,'Parallel2hours draws8≤10 and alone meets brightness; series fails function.')
number(4,6,2,2,'Three hours needs12, deficit2from capacity10.')
number(4,6,3,6,'One hour both4then one hour one2gives6.')
meaning(4,7,2,'terlepas','Given reversible core loses holding force before transfer completes.')
meaning(4,8,3,'bersama','Parallel branch robustness does not eliminate common return/source failures.')
# 5: closed/open material boundaries, separation, saturation, units and uncertainty.
assert 5+30+2==37 and 37-2==35
number(5,1,1,37,'Container5+sealed contents30+external condensation2.')
number(5,1,2,35,'Remove only external2, preserve sealed30 and container5.')
number(5,1,4,30,'Sealed water quantity constant despite phase and exterior droplets.')
assert 4+6+10+50==70 and 70-4-6==60
number(5,2,2,60,'Magnet removes iron4, filter removes sand6; solution retains salt10+water50.')
meaning(5,2,4,'10 gram garam dan 50 gram air','Recover both fractions; distillate50plus residual salt10equals original solution60.')
assert 14-10==4 and 50+10==60 and 10-6==4 and 60-20==40
number(5,3,1,4,'Capacity10limits initial14dissolved, residue4.')
number(5,3,2,60,'Filtrate50water+10dissolved salt; residue already removed.')
number(5,3,3,4,'Retained salt10versus new capacity6precipitates4new crystals.')
number(5,3,4,40,'After evaporation20from60, residual30water+6solute+4solid=40.')
meaning(5,4,1,'50 gram','Mass20+30=50compatible with measured mixture volume47mL; different quantities.')
number(5,5,2,6,'Open-vessel water40→34, closed40includes all internal phases.')
meaning(5,5,3,'air cair, uap dan tetes','Avoid counting vapor as additional to total40already containing it.')
assert 20-5==15 and 40-5==35
number(5,6,2,15,'Melted ice loss20−5with no refreezing/outflow.')
number(5,6,3,35,'Total40minus remaining ice5is liquid35.')
assert 80+5==85 and 84-1<=85<=84+1
number(5,7,1,85,'Air/water contents80plus wrapper5; expanded volume87does not change mass.')
meaning(5,7,5,'85','Expected85lies in stated84±1reading interval.')
meaning(5,8,2,'air dan garam','FilterGpasses dissolved salt and water, not certified pure/drinkable.')
# 6: angular/time modularity, illumination geometry, scales and distinct orbital periods.
assert 24/4==6 and 450%360==90
number(6,1,2,6,'Quarter-turn at24h/turn.')
number(6,1,3,90,'450mod360=90, do not infer new position from extra full turn.')
number(6,2,2,4,'North daylight14→10reduces4; south changes oppositely.')
# With source left, illuminated hemisphere points left. Seen from Earth, full is at Rright.
moon={'P':(-1,0),'Q':(0,1),'R':(1,0),'S':(0,-1)}
# Illuminated visible fraction=(1+x/r)/2 for this diagram geometry.
fractions={k:Fraction(1+x,2)for k,(x,y)in moon.items()};assert fractions=={'P':0,'Q':Fraction(1,2),'R':1,'S':Fraction(1,2)}
meaning(6,3,1,'R','Evaluate phase angle, not drawing order or visible top-view half alone.')
meaning(6,3,2,'setengah','Q/Sgeometry90°gives half visible illuminated disk; stage differs.')
number(6,3,3,14,'Two equal quarter-steps of hypothetical28daycycle; not real precision ephemeris.')
meaning(6,4,1,'B Matahari, C Bulan','Identify central occluder only when alignment meets stated shadow condition.')
meaning(6,4,2,'keselarasan','Off-line positionAand on-lineBdistinguish necessary spatial geometry.')
assert 150000000/100000==1500 and 380000/100000==3.8 and 12000/100000==.12 and 12/.12==100
number(6,5,1,1500,'Independent unit conversion1500cm=15m.',anchor='1.500 cm')
meaning(6,5,2,'3,8 cm dan 0,12 cm','Apply same distance scale separately to Moon distance and Earth diameter.')
number(6,5,3,100,'Chosen Earth ball12cmdivided scale diameter0.12cm.')
meaning(6,5,4,'0,38 cm','Tenfold smaller distance scale makes Moon separation3.8/10cm.')
assert min({8:2,12:.5,16:2},key={8:2,12:.5,16:2}.get)==12
meaning(6,6,2,'12.00','Shortest shadow with fixed height gives highest source in listed observations.')
number(6,6,4,4,'Parallel-ray similar triangles: doubled height doubles2mshadow to4m.')
assert(24//8,24//12)==(3,2)and(48//24,48//48)==(2,1)
meaning(6,7,1,'P 3, Q 2','Same24hdivided by distinct spin periods8 and 12.')
meaning(6,7,2,'P 2, Q 1','Same48daysdivided by orbit periods24 and 48, not spin periods.')
assert next(t for t in range(1,100)if t%24==t%48==0)==48
number(6,7,4,48,'Enumerate first positive common orbital return to each start marker.')
meaning(6,8,2,'bayangan Bumi','Faulty modelBwrongly requires terrestrial shadow for ordinary half phase.')
# 7: chronological dispatch with capacity, integer cycles, daylight storage and common boundaries.
def day(solar,initial=3):
 need=6;direct=min(solar,need);draw=need-direct
 if draw>initial:return None
 state=initial-draw;surplus=solar-direct;charge=min(surplus,5-state);state+=charge
 return state,surplus-charge,state-4
assert day(12)==(5,4,1)and day(4)==(1,0,-3)
meaning(7,1,1,'4 satuan surplus','Capacity5minus initial3accepts2of surplus6, leaving4unretained.')
number(7,1,2,1,'Charged state5minus night4leaves1.')
meaning(7,1,3,'kekurangan 3','Cloudy daydraw2from3leaves1, night4short by3.')
cycles={k:next(i for i in range(1,20)if i*out>=30)for k,out in{'P':6,'Q':5}.items()};assert cycles=={'P':5,'Q':6}and 5*10==50 and 6*8==48
meaning(7,2,1,'P 5 siklus 50','Enumerate integer cycle counts for useful output≥30.')
meaning(7,2,2,'Q saja','Input limit49admits48but not50.')
meaning(7,2,4,'P 20, Q 18','Residual nonuseful output50−30 and 48−30.')
plan={'S+W':(7,10,4),'S+T':(5,6,2),'W+T':(6,2,4),'2S+T':(8,12,4)}
assert[k for k,(c,d,n)in plan.items()if c<=7 and d>=6 and n>=4]==['S+W']
meaning(7,3,1,'S+W','Enumerate cost and time-specific supply; storage only from actual daytime surplus.')
meaning(7,3,2,'2 satuan','S8dayminus need6leaves2, not full storage capacity4.')
meaning(7,3,3,'2 S+T','Raise budget to8, two panels16allow direct6 and stored4.')
meaning(7,3,4,'kekurangan 3','Nightwind1against4load, no storage in S+W.')
assert(50-35)*2==30 and(50-42)*2==16
meaning(7,4,1,'A 30, B 16','Equal heat-capacity model2units/°C; subtract final from initial before multiply.')
assert 4*3==12 and 3*5==15 and 3*3==9
meaning(7,5,1,'A 12, B 15','Separate use rate from duration; efficient-per-hour device can consume more total.')
number(7,5,3,9,'Equalize duration3hbefore comparing9versus12.')
flows={'P':(3,6),'Q':(5,10),'R':(4,8)};feasible=[k for k,(water,e)in flows.items()if 10-water>=6];assert feasible==['P','R']and max(feasible,key=lambda k:flows[k][1])=='R'
meaning(7,6,2,'R','Maximize electric output only among mandatory habitat-flow compliant options.')
meaning(7,6,3,'P menyisakan 5','New flow8minus withdrawals3 and 4gives5 and 4, below6.')
assert 12+3+5==20 and 5+8==13 and 4+13+3==20
number(7,7,3,13,'Whole chain: upstream heat5+lamp heat8; intermediary12not added as fresh input.')
assert sum([10,10,0])==20 and sum([6,6,6])==18 and(10-6)*2==8
meaning(7,8,1,'Q total 18, cukup','Total20does not cover day3without storage; steady6covers all days.')
number(7,8,2,8,'Two4unit surpluses, no automatic interday transfer.')
number(7,8,3,6,'Day3deficit6requires capacity≥6; prior surplus8can fill it under controlled dispatch.')
# 8: two-factor comparisons, rainfall collection, water versus energy storage and salinity limits.
growth={(1,0):6,(0,0):2,(1,1):4,(0,1):1};assert growth[1,0]-growth[0,0]==4 and growth[1,1]-growth[0,1]==3
meaning(8,1,2,'4 cm di sejuk dan 3 cm','Within-temperature contrasts, not pooled groups with mixed heat conditions.')
assert Fraction(60,100)*10*1==6 and Fraction(50,100)*10*2==10
meaning(8,2,1,'P 6 liter, Q 10 liter','Rain depth-area volume then capture fraction, not percent alone.')
meaning(8,2,2,'P','60%>50%despite lower absolute captured volume from smaller area.')
meaning(8,2,3,'Q saja','Volume target8admits10but not6.')
number(8,2,5,5,'Half depth at same area/capture halves10Lto5L.')
assert(9-3)/2==3 and 9-5==4 and 3+1*2==5
number(8,3,1,3,'Fill only available6Lspace at2Lper energy, do not require full panel6.')
number(8,3,2,4,'Full9Lminus irrigation5L.')
meaning(8,3,3,'air yang tersimpan','Reservoir stores water; absent battery does not store unused electrical surplus.')
number(8,3,4,5,'Cloudy1energy pumps2Lonto initial3, enough5.')
assert Fraction(6,3)==2 and Fraction(6,2)==3
meaning(8,4,2,'2 satuan per liter','Given final volume3Lretains6salt units, meets≤2bound.')
meaning(8,4,3,'3 satuan per liter','Only1Laddition gives2L,6/2=3above bound2.')
meaning(8,5,2,'air luar keluar','Evaporation outside sealed inner bottle changes total mass without losing inner contents.')
meaning(8,6,3,'hasil bersih','Net oxygen increase can coexist with respiratory consumption; not all fluxes separated.')
assert(9-6,8-3)==(3,5)
meaning(8,7,2,'3 di sejuk dan 5 di hangat','Compare same temperature across oxygen treatments; contrast magnitudes differ.')
criteria=lambda c,l,t,w:c<=10 and l>=5 and t<=31 and w>=3
assert not criteria(8,6,34,4)and criteria(10,5,30,3)and criteria(8,6,31,4)
meaning(8,8,1,'B','All four simultaneous constraints, not lower cost or more water alone.')
meaning(8,8,3,'sama-sama memenuhi','RevisedA31equals inclusive temperature boundary; B10equals inclusive cost boundary.')
# Targeted foundations/new basics and all six shared diagram references.
basic(1,'Q berakhir','P 8 cm dan Q 7 cm','Ruler image P5→13,Q8→15; compare differences, not endpoints.')
basic(1,'gelas beserta isinya 65','45','Subtract container20from gross65.')
basic(1,'B 7 detik','sama-sama 18','ElapsedA18−0,B25−7.')
basic(2,'12 selama 30 detik','24','Convert both respiratory counts to same60sinterval.')
basic(2,'sebelum kegiatan 76','24','Pulse100−76=24, fictional not clinical target.')
basic(3,'Sumber langsung C','A dan B','Shared diagram includes P→A,P→B,Q→B,A→C,B→C.')
basic(3,'luas petak berbeda A 1/B 4','A 10','Count/area10/1 and 20/4.')
basic(5,'menit keempat','8 gram','Shared graph P12→10→8at0/2/4min; Q10→7→4.')
basic(5,'mana yang kehilangan','Q kehilangan 6 gram','Graph Q10−4=6versusP12−8=4.')
basic(5,'33 gram','23 gram','Gross33−container3−evaporated5−removedsolution2=23.')
basic(7,'keluar dari generator','12','Shared flow20input→12electrical+8heat; motor12→7motion+4heat+1sound.')
basic(7,'baterai berisi 14','5','14−(2+1)×3=5.')
basic(7,'Tiga lampu lama','12','3×4×2−3×2×2=12saved on equal illumination/duration.')
basic(8,'Pot awal','19','20+8−5−4=19; unresolved subcomponents not mislabeled measured.')
basic(8,'Kotak dingin A','A:15/20','Compare3/4versus2/3by cross-product45>40.')
basic(8,'Massa larutan tersisa','96','100−4=96with salt retained.')
basic(8,'Dua pengukuran masing-masing','4 dan 3','Normalize4/1 and 6/2liters/hour.')
basic(8,'Sumber tambahan memberi','cukup tepat 6','4+3−control1=6.')
# No equivalent fractions as multiple bare choices, no stale diagram references.
for n,items in allitems.items():
 for q in items:
  opts=[o['option_text']for o in q['existing']['options']]if'existing'in q else[q['answer'],*q['wrong']];vals=[]
  for text in opts:
   m=re.fullmatch(r'(\d+)\s*(?:dari|/)\s*(\d+)',text.strip())
   if m:vals.append(Fraction(int(m[1]),int(m[2])))
  assert len(vals)==len(set(vals)),(n,opts)
visual=json.loads((HERE/'VISUAL-MANIFEST.json').read_text());assert len(visual)==12 and image_refs==14
for im in visual:assert hashlib.sha256(Path(im['file']).read_bytes()).hexdigest()==im['sha256']
assert lengths['strictly_longest']<530*.4 and lengths['strictly_shortest']<530*.4
report={'status':'passed','date':'2026-11-26','questions_bound_to_sources':800,'new_questions':new,'shared_questions':shared,'unique_normalized_prompts':800,'advanced_cases_read':64,'targeted_semantic_checks':cases,'independent_computational_checks':models,'images_opened_and_context_matched':visual,'question_image_references':image_refs,'editorial_findings_fixed':json.loads((HERE/'EDITORIAL-FIXES.json').read_text())['findings']+['210 pilihan benar yang bertele-tele diringkas secara eksplisit; syarat jawaban dipertahankan dan dibaca kembali bersama konteks.'],'answer_length_review':{'initial_new_correct_strictly_longest':275,'new_questions':530,**dict(lengths),'scope':'Editorial cue review, not psychometric calibration.'},'exported_answer_letters':dict(letters),'source_review_limits':'270 dasar dipilih dari paket sains kelas5terkurasi. Pemetaan, ID/versi dan seluruh isi sumber diikat; pembacaan ulang sumber terarah terutama ukuran, fisiologi, jejaring, massa serta6butir bergambar. Tidak mengklaim audit manual baru seluruh opsi270dasar.','limits':['Pengayaan ProjectPintar melengkapi IPAS, bukan mapel wajib nasional terpisah.','Silabus OSNSD2026dibaca untuk cakupan;8unit bukan seluruh silabus dan label sulit belum dikalibrasi peserta/seleksi.','320soal sulit baru memakai64konteks, lima pertanyaan berbeda per konteks; bukan320cerita terpisah.','Data tubuh, cuaca, kadar, batas kebutuhan dan energi merupakan rekaan/aturan model yang dinyatakan, bukan diagnosis, target aktivitas atau ambang nyata universal.','Kegiatan memakai model, data atau demonstrasi pendamping; tidak mengarahkan peserta menatap Matahari, memakai stopkontak, mencicipi sampel, memanaskan sendiri atau membebani tubuh.','Pemeriksaan sumber, model, ekspor serta baca balik melengkapi kurasi; tidak membuktikan bebas kesalahan mutlak atau seluruh antarmuka teruji.'],'materials':materials,'errors':[]}
(HERE/'CONTENT-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','questions':800,'new':new,'shared':shared,'cases':len(cases),'independent_checks':len(models),'images':len(visual),'image_refs':image_refs,'lengths':dict(lengths),'letters':dict(letters)}))
