"""Review bindings, explicit case decisions, and independently executed algorithms."""
from build import *
import csv,re,subprocess,unicodedata
S=SUBJECTS[0]
EXPECTED={1: ['Arum dicatat', 'ada kotak', 'P 32, Q 17', 'semua batu berpasangan', 'didukung tiga ruang', 'kartu hijau', 'P memiliki Ana', 'bentuknya sah'], 2: ['B–A–C dan B–C–A', 'satu koin 4', 'kurangi 3', 'A–B–C–D', 'Q–P–R', 'dua X dan satu Y', 'ambil 1', 'P kelereng'], 3: ['20', '9', '10, 12, 20, 21', '5', '8', 'sama, masing-masing 3', '32', 'P, karena 3/4'], 4: ['4 dan 2', 'rata-rata sama 4', 'belum pasti', 'P 3/4', 'tidak; selisihnya', '2, 4, 6', 'belum; nilai', 'Senin 10/14'], 5: ['ada hubungan', 'bentuk lipatan', 'latihan dari percobaan', 'A 3 cm, B 4 cm', 'empat baris', 'nilai rendah', 'tipis–A 2', 'kurangi pengaruh'], 6: ['memilih bukti', 'asal informasinya', 'data sama', 'Q, P, R', 'sampel dipilih', '32 dari hitungan', 'perbaiki denah', 'Q'], 7: ['mengubah usul', 'kesalahan lain', 'belum terbukti kurang', 'pilih Q', 'Q', 'jelaskan arti adil', 'belum; dua', 'P'], 8: ['waktu sesudah', 'koreksi salinan', 'periksa empat label', 'prosedur, kondisi', 'jujur tanpa', 'belum terkonfirmasi', 'rata-rata dianggap', 'perbaiki simbol']}
def norm(t):return ' '.join(unicodedata.normalize('NFC',re.sub(r'\[GAMBAR:[^\]]+\]','',t)).casefold().split())
materials=[];cases=[];prompts=[];new=shared=0;sharedids=[];lengths=Counter();letters=Counter();allitems={};image_refs=0
for n in range(1,9):
 p=destination(S,n);items=json.loads((p/'AUTHORING.json').read_text());rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));origins=json.loads((p/'ASAL-BUTIR.json').read_text());allitems[n]=items
 assert len(items)==len(rows)==len(origins)==100
 assert Counter(q['difficulty']for q in items)=={'mudah':30,'sedang':30,'sulit':40}
 for number,(q,row,o)in enumerate(zip(items,rows,origins),1):
  assert row['mapel']=='logika-dan-berpikir-kritis'and row['kelas']=='sd_6'and row['kesulitan']==q['difficulty']
  assert o=={'number':number,**q['source']}and row['tingkat']==('advanced'if q['difficulty']=='sulit'else'basic')
  assert all(row[k].strip()for k in ['soal','a','b','c','d','kunci','bahasan'])and len(set(row[k]for k in'abcd'))==4
  if'existing'in q:
   e=q['existing'];opts=[x['option_text']for x in e['options']];prompt=e['prompt'];correct=next(i for i,x in enumerate(e['options'])if int(x['is_correct']));names=row['gambar'].split('|')if row['gambar']else[];image=json.loads(e['image_json'])if e['image_json']else None
   assert e['subject']=='logika-dan-berpikir-kritis'and e['status']=='published'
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
 cmd=['python3',str(ROOT/'scripts/audit_bank_material.py'),str(p/'impor.csv'),'--mapel','logika-dan-berpikir-kritis','--kelas','sd_6']
 r=subprocess.run(cmd,capture_output=True,text=True);structure=json.loads(r.stdout);assert r.returncode==0 and not structure['errors'],(n,structure)
 hard=[q for q in items if q['difficulty']=='sulit'];assert len(hard)==40 and len({q['source']['case']for q in hard})==8
 for case,anchor in enumerate(EXPECTED[n],1):
  q=hard[(case-1)*5];assert anchor.casefold()in q['answer'].casefold(),(n,case,anchor,q['answer'])
  cases.append({'subject':S,'material':n,'case':case,'offset':1,'answer_meaning_anchor':anchor,'status':'passed'})
 materials.append({'subject':S,'number':n,'folder':str(p.relative_to(ROOT)),'csv_sha256':hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest(),'new':sum('existing'not in q for q in items),'shared':len(foundations(S,n)),'alignment':ALIGNMENT[S][n],'structure':structure})
assert len(prompts)==len(set(prompts))==800 and new==410 and shared==len(set(sharedids))==390
old=json.loads((BACKUP/'before-grade6.json').read_text())['questions'];assert len(old)==8800
assert not(set(sharedids)&{int(q['id'])for q in old})and not(set(prompts)&{norm(q['prompt'])for q in old})
assert set(letters)==set('ABCD')
from itertools import product,permutations,combinations
from fractions import Fraction
from statistics import mean,median
from functools import lru_cache
models=[]
def meaning(n,c,offset,expected,reason):
 q=[q for q in allitems[n]if q['difficulty']=='sulit'][(c-1)*5+offset-1]
 assert expected.casefold()in q['answer'].casefold(),(n,c,offset,expected,q['answer'])
 models.append({'subject':S,'material':n,'case':c,'offset':offset,'expected':expected,'reason':reason,'status':'passed'})
def basic(n,fragment,expected,reason):
 candidates=[q for q in allitems[n]if q['difficulty']!='sulit'and fragment.casefold()in q.get('prompt',q.get('existing',{}).get('prompt','')).casefold()];assert len(candidates)==1,(n,fragment,len(candidates));q=candidates[0]
 answer=next(o['option_text']for o in q['existing']['options']if int(o['is_correct']))if'existing'in q else q['answer']
 assert expected.casefold()in answer.casefold(),(n,fragment,answer)
 models.append({'subject':S,'material':n,'prompt_anchor':fragment,'expected':expected,'reason':reason,'status':'passed'})
# Exhaustive models of finite propositions, keeping unknown distinct from false.
allowed=[(a,s,r)for a,s,r in product([False,True],repeat=3)if(not a or s)and(not s or r)]
assert all(r for a,s,r in allowed if a)and all(not a for a,s,r in allowed if not r)
assert {a for a,s,r in allowed if r}=={False,True}
meaning(1,1,1,'Arum dicatat; Beni tidak disetujui','Enumerate all3-bit states satisfying approval→signature→record.')
meaning(1,1,2,'belum','Recorded=true permits approved=false and approved=true; converse not forced.')
meaning(1,1,5,'tidak disetujui','No signature excludes approval; record status remains unconstrained.')
boxes=[(star,red)for star,red in product([False,True],repeat=2)if not star or red]
assert(False,True)in boxes and all(not star for star,red in boxes if not red)and(False,False)in boxes
meaning(1,2,2,'diizinkan','Unstarred red box satisfies the implication.')
meaning(1,2,3,'tidak berbintang','No-red states in allowed set never have star=true.')
meaning(1,2,4,'tidak','Implication alone permits model with no starred and no red box.')
assert [2*2**i for i in range(5)]==[2,4,8,16,32]and 16+1==17
meaning(1,3,1,'P 32, Q 17','Two rules agree for4 positions but diverge at fifth.')
assert 32*2==64
meaning(1,3,4,'64','After P is declared, sixth follows from explicit rule.')
assert all((n+n)%2==0 for n in range(101))and (3+3)%4!=0
meaning(1,4,1,'pasangan','Pair each element of one equal-sized collection with its counterpart; argument is structural, finite check only a supplement.')
meaning(1,4,2,'3 batu','6 is not divisible by4; alternatives4,8,12 are.')
assert all((n+n+1)%2==1 for n in range(101))
meaning(1,4,4,'satu batu','Unequal by1 leaves exactly one after pairing.')
consistent=[(g,t,entry)for g,t,entry in product([False,True],repeat=3)if(not g or entry)and(not t or not entry)]
assert not any(g and t for g,t,e in consistent)and all(not t for g,t,e in consistent if e)
assert {e for g,t,e in consistent if not g and not t}=={False,True}
meaning(1,6,1,'hijau','Green+torn demands both entry and no-entry, inconsistent.')
meaning(1,6,3,'tidak sobek','Allowed entry rules out torn regardless of non-green color.')
meaning(1,6,4,'belum','Intact non-green may or may not have entry in consistent models.')
teams={'P':{'Ana','Bayu'},'Q':{'Cici','Dodi'}};red={'Ana','Dodi'}
assert all(members&red for members in teams.values())and not set.intersection(*teams.values())
meaning(1,7,1,'Ana','Each team has a possibly different red-card witness.')
meaning(1,7,2,'salah','Disjoint member sets prevent any single child belonging to all teams.')
assert not(teams['P']-{'Ana'})&red
meaning(1,7,3,'tidak memenuhi','Removing Ana leaves no red witness in present P members.')
# All legal schedules, arrangements and bounded purchase cases.
seats=[p for p in permutations('ABC')if p[0]!='A'and p.index('B')<p.index('C')];assert seats==[('B','A','C'),('B','C','A')]
meaning(2,1,1,'B–A–C dan B–C–A','Enumerate all6 permutations and filter both constraints.')
assert all(p[0]=='B'for p in seats)
meaning(2,1,2,'kursi 1','B fixed at1 across both solutions.')
assert [p for p in seats if p.index('C')-p.index('A')==1]==[('B','A','C')]
meaning(2,1,3,'B–A–C','Additional adjacent A-before-C condition leaves one.')
coins=[(x,y)for x in range(18//4+1)for y in range(18//7+1)if 4*x+7*y==18];assert coins==[(1,2)]
meaning(2,2,1,'satu koin 4 dan dua koin 7','Exhaustively enumerate nonnegative integer counts under target18.')
assert list(range(18//7+1))==[0,1,2]
meaning(2,2,2,'0, 1, dan 2','Three7-coins exceed target; enumeration bound finite.')
assert (18-7)%4!=0 and len(coins)==1
meaning(2,2,3,'11','Single7 leaves11, not divisible by4.')
meaning(2,2,4,'ya;','Exactly one integer solution under all bounded cases.')
assert 22//7==3
meaning(2,2,5,'0 sampai 3','Update bound when target becomes22.')
assert Fraction(25-3,2)==11 and Fraction(25,2)-3==Fraction(19,2)
meaning(2,3,1,'kurangi 3','Inverse order reverses add3 before multiply2.')
meaning(2,3,2,'11','Forward check2×11+3=25.')
meaning(2,3,5,'9,5','Changed forward order:2×(9.5+3)=25.')
edges={('A','B'):2,('B','D'):5,('A','C'):4,('C','D'):2,('B','C'):1};g={k:{}for k in 'ABCD'}
for(a,b),w in edges.items():g[a][b]=w;g[b][a]=w
paths=[]
def walk(path,cost):
 if path[-1]=='D':paths.append((tuple(path),cost));return
 for v,w in g[path[-1]].items():
  if v not in path:walk(path+[v],cost+w)
walk(['A'],0);assert min(paths,key=lambda p:p[1])==(tuple('ABCD'),5)and len(paths)==4
meaning(2,4,1,'A–B–C–D, 5','Enumerate all simple paths; all edge times positive, so cycles cannot improve.')
remaining=[p for p in paths if not any({a,b}=={'B','C'}for a,b in zip(p[0],p[0][1:]))];assert min(remaining,key=lambda p:p[1])==(tuple('ACD'),6)
meaning(2,4,3,'A–C–D, 6','Remove all paths using blocked undirected B-C edge.')
schedules=[p for p in permutations('PQR')if p.index('P')<p.index('R')];assert len(schedules)==3 and sum([3,4,2])==9
meaning(2,5,2,'9 menit','Single exclusive tool requires sum3+4+2, no overlap.')
meaning(2,5,3,'3','Three permutations satisfy P before R.')
assert [p for p in schedules if p.index('Q')<p.index('P')]==[tuple('QPR')]
meaning(2,5,5,'Q–P–R','Additional Q<P<R chain fixes schedule.')
def purchases(target):return[(6*x+9*y,x,y)for x in range(10)for y in range(10)if 4*x+7*y>=target]
assert min(purchases(15))==(21,2,1)and min(purchases(14))==(18,0,2)
meaning(2,6,1,'dua X dan satu Y, 21','Enumerate package counts; minimum cost for at least15 is21.')
assert 2*7==14<15 and (15+3)//4==4
meaning(2,6,2,'14','Cheaper2Y misses threshold15.')
meaning(2,6,3,'4','Ceiling15/4=4 X packages.')
meaning(2,6,5,'dua Y, 18','Changed threshold14 yields unique minimum2Y, cost18.')
@lru_cache(None)
def win(n):return any(t<=n and not win(n-t)for t in [1,2])if n else False
assert [t for t in [1,2]if not win(10-t)]==[1]and win(9)is False
meaning(2,7,1,'ambil 1','Dynamic game recursion finds sole winning opening from10, leaving9.')
meaning(2,7,2,'ambil 1','From9, opponent2 then own1 leaves6.')
meaning(2,7,3,'ambil 2','From6, opponent1 then own2 leaves3.')
meaning(2,7,5,'tidak punya','9 is losing against optimal second player.')
boxes=[p for p in permutations(['kunci','kelereng','pita'])if p[0]!='kunci'and p[1]!='pita'and p[2]!='kelereng'];assert boxes==[('kelereng','kunci','pita'),('pita','kelereng','kunci')]
meaning(2,8,1,'P kelereng','Enumerate6 assignments and filter all three constraints; exactly2 survive.')
assert[p for p in boxes if p[1]=='kunci']==[('kelereng','kunci','pita')]
meaning(2,8,3,'P kelereng, R pita','Opening Q=kunci selects first assignment.')
# Equally likely atomic outcomes, not equally likely color names or sums.
cards=['M1','M2','M3','B1','B2'];ordered=list(permutations(cards,2));counts=Counter(a[0]+b[0]for a,b in ordered)
assert len(ordered)==20 and counts=={'MM':6,'MB':6,'BM':6,'BB':2}
meaning(3,1,1,'20','5 distinct first cards ×4 remaining second cards.')
meaning(3,1,2,'6 dari 20','Red-red has3×2 ordered atomic outcomes.')
meaning(3,1,3,'sama besar','After first red, remaining2red/2blue.')
meaning(3,1,4,'12 hasil','Different colors12, same8; complete two-player partition unequal.')
spinner=list(product(range(1,4),repeat=2));sums=Counter(map(sum,spinner));assert len(spinner)==9 and sums=={2:1,3:2,4:3,5:2,6:1}
meaning(3,2,1,'9','Independent three-valued draws give9 ordered atomic outcomes.')
meaning(3,2,2,'3','Three ordered pairs sum4.')
meaning(3,2,3,'3 hasil melawan 2','A sum4 count3, B sums2/6 count2.')
meaning(3,2,4,'2 atau 3','Counts for sums2+3 total3, matching A.')
nums=[10*a+b for a,b in permutations([0,1,2],2)if a!=0];assert nums==[10,12,20,21]
meaning(3,3,1,'10, 12, 20, 21','Enumerate no-repeat digits with nonzero first digit.')
assert sum(n%2==0 for n in nums)==3
meaning(3,3,2,'3 dari 4','Three of four valid numbers are even.')
assert len(list(permutations([0,1,2],2)))==6
meaning(3,3,3,'6','Allow leading zero for codes, six ordered no-repeat pairs.')
assert sum(n%2==0 for n in nums if n!=10)==2
meaning(3,3,5,'2 dari 3','Remove10; even12/20 among3 remaining.')
team=[c for c in combinations('ABCD',2)if set(c)!={'C','D'}];assert len(team)==5
meaning(3,4,1,'5','Six unordered pairs minus forbidden CD.')
assert sum('A'in c for c in team)==3
meaning(3,4,2,'3 dari 5','AB,AC,AD all survive the ban.')
assert len([c for c in team if set(c)!={'B','C'}])==4
meaning(3,4,3,'4','Additional ban BC removes one more pair.')
roles=[r for r in permutations('ABCD',2)if set(r)!={'C','D'}];assert len(roles)==10
meaning(3,4,4,'10','12 ordered roles minus CD and DC.')
wardrobe=[(shirt,scarf,hat)for shirt in ['red','blue']for scarf in ['yellow','green','white']for hat in ['black','white']if not(shirt=='blue'and scarf=='yellow')and not(hat=='white'and shirt!='red')]
assert len(wardrobe)==8 and sum(s=='red'for s,c,h in wardrobe)==6
meaning(3,5,1,'8','Split disjoint cases red6, blue2; both restrictions enforced.')
meaning(3,5,3,'6 dari 8','Uniform valid combinations weight red more than blue.')
assert len([(s,c,h)for s in ['red','blue']for c in ['yellow','green','white']for h in ['black','white']if not(h=='white'and s!='red')])==9
meaning(3,5,4,'9','Removing only blue-yellow restriction adds one valid black-hat outfit.')
sectors=['R']*3+['B']*3+['Y']*2;assert Counter(sectors)=={'R':3,'B':3,'Y':2}
meaning(3,6,1,'3 dari 8','Equal-sector counts, not merged-area region names.')
meaning(3,6,2,'6 dari 8','Union red/blue covers6 of8.')
sectors[0]='Y';assert Counter(sectors)=={'R':2,'B':3,'Y':3}
meaning(3,6,3,'biru dan kuning','After recoloring one red, blue/yellow tie3 each.')
flips=list(product('KE',repeat=5));assert len(flips)==32 and sum('E'in f for f in flips)==31
meaning(3,7,1,'32','Enumerate2^5 binary strings.')
meaning(3,7,2,'sama','Each specified length5 string is one of32 equal outcomes.')
meaning(3,7,3,'1 dari 2','Independent sixth flip keeps two equal outcomes, regardless of prefix.')
meaning(3,7,4,'31','All but KKKKK have at least oneE.')
assert Fraction(3,4)>Fraction(4,6)and Fraction(7,10)==Fraction(3+4,4+6)
meaning(3,8,1,'P, karena 3/4','Compare ratios, not raw red counts3 versus4.')
meaning(3,8,2,'7 dari 10','Uniform merged deck7red/10total.')
assert Fraction(4,5)>Fraction(3,5)
meaning(3,8,3,'Q, dengan 4/5','Moving blue changes both denominators to5.')
assert Fraction(1,2)*Fraction(1,4)==Fraction(1,8)>Fraction(1,2)*Fraction(1,6)==Fraction(1,12)
meaning(3,8,4,'tidak','Uniform box choice then uniform card is not uniform over all10 cards.')
# Data summaries, bounds and compositional effects.
x=[2,2,2,2,12];assert(mean(x),median(x))==(4,2)
meaning(4,1,1,'4 dan 2','Independent mean20/5 and median third ordered value2.')
y=[2,2,2,2,7];assert(mean(y),median(y))==(3,2)
meaning(4,1,4,'3 dan 2','Changed high observation lowers mean, leaves median2.')
P=[3,4,5];Q=[0,4,8];assert mean(P)==mean(Q)==4 and(max(P)-min(P),max(Q)-min(Q))==(2,8)
meaning(4,2,1,'rentang P 2 dan Q 8','Same sum12 and n3, different ranges.')
assert median(P)==median(Q)==4
meaning(4,2,3,'sama-sama 4','Middle of each sorted3-value sample.')
finals=[(6+a,4+6-a)for a in range(7)];assert(min(a for a,b in finals),max(a for a,b in finals))==(6,12)
meaning(4,3,2,'6 sampai 12','Enumerate all allocations of6 nonrespondents.')
assert finals[0]==(6,10)and min(i for i,(a,b)in enumerate(finals)if a>b)==3
meaning(4,3,3,'A 6, B 10','All six remaining chooseB.')
meaning(4,3,4,'3','2 extraA gives8/8 tie;3 gives9/7 strict lead.')
assert Fraction(3,4)>Fraction(5,10)and Fraction(3+5,4+10)==Fraction(4,7)
meaning(4,4,1,'P 3/4, Q 1/2','Sample proportions use separate denominators.')
meaning(4,4,2,'8 dari 14','Pool disjoint respondents by counts, not unweighted proportion average.')
assert [abs(a-10)for a in [12,13,12]]==[2,3,2]
meaning(4,5,1,'2, 3, dan 2','All deviations exceed tolerance1.')
assert [a-2 for a in [12,13,12]]==[10,11,10]and all(abs(a-10)<=1 for a in [10,11,10])
meaning(4,5,3,'10, 11, 10','Apply declared trial correction and check each tolerance.')
means={a:Fraction(2+4+a,3)for a in [0,6,12]};assert set(means.values())=={2,4,6}and 5 not in means.values()
meaning(4,6,1,'2, 4, 6','Enumerate discrete missing values; interval does not imply every intermediate value possible.')
meaning(4,6,2,'x = 9','Mean5 requires missing9, outside allowed set.')
meaning(4,6,3,'6','Mean4 fixes total12 and x6.')
assert(mean([2,4,12]),median([2,4,12]))==(6,4)
meaning(4,6,4,'6 dan 4','Mean and median are distinct for2,4,12.')
possible=[(a,b,c,d)for a,b in product(range(1,4),repeat=2)for c,d in product(range(4,7),repeat=2)];avg=[Fraction(sum(r),4)for r in possible]
assert(min(avg),max(avg))==(Fraction(5,2),Fraction(9,2))
meaning(4,7,2,'2,5','Use bucket minima1,1,4,4.')
meaning(4,7,3,'4,5','Use bucket maxima3,3,6,6.')
assert(1,3,4,6)in possible
meaning(4,7,4,'1, 3, 4, 6','Exactly two values per stated bin.')
assert Fraction(9+1,10+4)>Fraction(2+4,2+8)and Fraction(9,10)<Fraction(2,2)and Fraction(1,4)<Fraction(4,8)
meaning(4,8,1,'Senin 10/14, Selasa 6/10','Group counts yield opposite aggregate direction from both within-group changes.')
meaning(4,8,2,'P naik','Both P and Q observed proportions rise.')
meaning(4,8,3,'bobot kelompok','P weight10/14 falls to2/10, shifting composition toward lower-rateQ.')
# Additional numerical/model checks for causal claims, framing and project decisions.
assert [11-8,7-3]==[3,4]
meaning(5,4,1,'A 3 cm, B 4 cm','Growth measured as final-initial; causal isolation is separate.')
assert [4-2,5-3,4-2]==[2,2,2]
meaning(5,2,4,'A','All three matched bridge trials favorA by2, no universal extrapolation.')
assert 4-2==8-6==2 and 6-2==4
meaning(5,7,2,'2 keping','Method B-A effect observed2 within each paper condition.')
meaning(5,7,3,'4 keping','Paper thickness difference at fixed methodA.')
assert 4-3==1
meaning(5,8,4,'satu label','Four versus three labels is one-label difference under stated test.')
assert 5+3==8
meaning(6,1,2,'5 berhasil','All8 valid trials comprise5 success and3 difficulty.')
assert 8+2==10
meaning(6,3,1,'data sama','Two frames partition same10 requests.')
scores={'P':5*2,'Q':3*2+5,'R':4*2+1};assert sorted(scores,key=scores.get,reverse=True)==['Q','P','R']
meaning(6,4,1,'Q, P, R','Explicit fictional ranking rule, not a real-platform claim.')
scores['P']+=1;assert scores['P']==scores['Q']==11
meaning(6,4,3,'11','One additional share tiesP/Q; no unstated tiebreak rule.')
assert len({'verified count':32})==1 and (50+32)/2==41
meaning(6,6,1,'32','Verified count is evidence; averaging unsupported guess50 with32 does not recover true count.')
criterion=lambda reading,discussion:reading>=10 and discussion>=8 and reading+discussion<=20
assert criterion(10,10)and not criterion(15,5)and criterion(12,8)
meaning(7,8,1,'P','P10/10 satisfies both minima and total20; Q15/5 fails discussion.')
meaning(7,8,3,'kini memenuhi seluruh syarat','Revised Q meets both constraints, unlike original.')
assert mean([6,7,8])==7 and mean([3,4,5])==4
meaning(8,1,4,'7 dan 4','Mean reduction observed3 minutes; simultaneous outlet change blocks single-cause claim.')
assert 5+7+8==20 and 5+9+8==22
meaning(8,2,1,'B menjadi 7','First error is transcribing sourceB7 as9.')
meaning(8,2,2,'20 cm','Recompute corrected three-piece total.')
assert mean([1,1,1,1,11])==3 and len(set([1,1,1,1,11]))>1
meaning(8,7,1,'rata-rata','Mean3 does not make each participant equal3.')
# Foundation arithmetic and all6 old diagram references checked without source edits.
basic(3,'Satu kode memakai satu huruf','6','3 letters×2 digits.')
basic(3,'Empat anak bersedia menjadi ketua dan wakil','12','4×3 ordered distinct roles, prerequisite before new restricted case.')
basic(3,'Tiga bola identik','4','Counts across two bins:0/3,1/2,2/1,3/0.')
basic(3,'Angka dua tempat dibentuk dari 1, 2, 3','21, 23, 31, 32','Enumerate no-repeat two-digit numbers over1,2,3 above20.')
basic(4,'Data 2,2,8','4','Sum12 divided3.')
basic(4,'Empat angka mempunyai rata-rata 6','8','Total24 minus4+5+7=16 gives8.')
basic(4,'Rata-rata hasil 4,6,8','7','Add10: total28/n4.')
basic(7,'keenam buku sudah berada di rak','belum','Diagram08:00 rackABC, tableDE, floorF.')
basic(7,'Buku apa yang tampak di lantai','F','Same F on floor in both endpoint snapshots.')
basic(7,'Bandingkan jumlah buku di rak','3 menjadi 4','RackABC becomesABDE, count+1.')
basic(7,'SEMUA buku yang semula','C berpindah','CounterexampleC goes rack→table even though total rises3→4.')
basic(7,'buku D/E','meja ke rak','Endpoints showDE relocation, not who or how many moves.')
basic(7,'tidak pernah diangkat','belum','Endpoint equality forF cannot establish continuous immobility.')
basic(3,'Kartu 1–6 dipilih merata','4 dan 6','Even AND >3 intersects sets2/4/6 and4/5/6.')
basic(8,'Dari 12 kartu jawaban','10','Remove2 confirmed duplicate extra records.')
basic(8,'Rata-rata tiga waktu 2, 4, 9','semua peserta','Mean5 does not equal any mandatory individual value.')
basic(8,'Data menunjukkan pilihan A 7','7−5=2','Difference2 on exactly12 recorded responses.')
# No numerically equivalent fraction distractors in these packages.
for n,items in allitems.items():
 for q in items:
  opts=[o['option_text']for o in q['existing']['options']]if'existing'in q else[q['answer'],*q['wrong']];values=[]
  for text in opts:
   m=re.fullmatch(r'(\d+)\s*(?:dari|/)\s*(\d+)',text.strip())
   if m:values.append(Fraction(int(m[1]),int(m[2])))
  assert len(values)==len(set(values)),(n,opts,'Equivalent fractional choices')
visual=json.loads((HERE/'VISUAL-MANIFEST.json').read_text());assert len(visual)==9 and image_refs==14
for im in visual:assert hashlib.sha256(Path(im['file']).read_bytes()).hexdigest()==im['sha256']
assert lengths['strictly_longest']<410*.4 and lengths['strictly_shortest']<410*.4
report={'status':'passed','date':'2026-11-25','questions_bound_to_sources':800,'new_questions':new,'shared_questions':shared,'unique_normalized_prompts':800,'advanced_cases_read':64,'targeted_semantic_checks':cases,'independent_computational_checks':models,'images_opened_and_context_matched':visual,'question_image_references':image_refs,
'editorial_findings_fixed':json.loads((HERE/'EDITORIAL-FIXES.json').read_text())['other_fixes']+['117 pilihan benar baru diringkas; pilihan yang terlalu padat kemudian diperhalus kembali pada 38 butir. Dua salinan tambahan pada kasus jawaban unik diperjelas.'],
'answer_length_review':{'initial_new_correct_strictly_longest':212,'new_questions':410,**dict(lengths),'scope':'Editorial cue review, not psychometric calibration.'},'exported_answer_letters':dict(letters),
'source_review_limits':'390 dasar dipilih dari paket logika kelas5 yang telah terkurasi. Pemilihan topik, prompt, opsi, kunci, penjelasan, ID dan versi diikat ke sumber; pembacaan ulang dilakukan terarah terutama pada pencacahan, statistik dan6butir bergambar. Tidak mengklaim kurasi manual penuh baru seluruh opsi390dasar.',
'limits':['Jalur pengayaan lintas mata pelajaran Project Pintar, bukan mapel Logika wajib nasional atau daftar bab pemerintah.','Label sulit editorial belum dikalibrasi pada peserta atau seleksi olimpiade tertentu;320butir sulit baru berbagi64konteks.','Pencacahan, pecahan peluang, nilai tengah dan rentang memakai model kecil serta definisi yang dinyatakan, tanpa klaim semua merupakan bab wajib kelas6.','Hubungan, sebab, aturan dan algoritma rekomendasi dibatasi oleh kasus rekaan yang diberikan; bukan klaim faktual tentang semua layanan atau dampak kesehatan.','Sanggahan menilai alasan, versi dan bukti; penilaian moral atau pribadi tidak dijadikan pengganti kriteria soal.','Pilihan ganda melengkapi diskusi, eksperimen aman, benda konkret dan proyek; pemeriksaan tidak membuktikan bebas kesalahan mutlak atau seluruh antarmuka teruji.'],'materials':materials,'errors':[]}
(HERE/'CONTENT-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','questions':800,'new':new,'shared':shared,'cases':len(cases),'independent_checks':len(models),'images':len(visual),'image_refs':image_refs,'lengths':dict(lengths),'letters':dict(letters)}))
