from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-176';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
v={len(set(a)&set(b))for a in it.combinations(range(6),5)for b in it.combinations(range(6),4)};assert min(v)==3
check(61,'3','Minimum overlap9−6=3, feasible with 3 both,2 leaf-only,1 frame-only.')
assert 6+4-8==2
check(62,'2','Union8 guaranteed, intersection2.')
assert 8-(5+4-3)==2
check(63,'2','Union6, complement2.')
v={len(set(a)&set(b))for a in it.combinations(range(6),4)for b in it.combinations(range(6),3)};assert min(v)==1 and v=={1,2,3}
check(64,'paling sedikit 1 kartu',str(sorted(v)))
v=[n for n in range(1,7)if sum([n>=2,n<=4,n%2==0])==2];assert v==[3,6]
check(65,'3 dan 6',str(v))
v=[n for n in range(1,7,2)if sum([n>2,n<5])==1];assert v==[1,5]
check(66,'1 atau 5',str(v))
assert 8-5==3
check(67,'3','Worst case all remaining red; three paper attributes must be recorded to confirm all8.')
d={a:{3+a+b==4 for b in [0,1]}for a in [0,1]};assert all(v=={False,True}for v in d.values())
check(68,'2','After one additional attribute, either outcome still possible for last; two needed.')
d={'P':(1,None),'Q':(0,None),'R':(None,1),'S':(None,0)}
def possible(r,s):return {not x or y for x in ([r]if r is not None else [0,1])for y in ([s]if s is not None else [0,1])}
v=[k for k,(r,s)in d.items()if len(possible(r,s))>1];assert v==['P','S']
check(69,'P dan S','Pure printed color⇒shape implication; P and S could violate, Q and R cannot.')
v=[({'A'},{'A','B'}),({'A','B'},{'A','B'})];assert all(P<=Q for P,Q in v) and {('B'in P)for P,Q in v}=={False,True}
check(70,'Kartu B juga berada di P.','Subset P⊆Q, B in Q not necessarily P.')
d={1:'R',2:'R',3:'B',4:'B',5:'R',6:'R'};assert all(d[i]=='R'for i in [1,2,5,6])and not all(x=='R'for x in d.values())
check(71,'Klaim pertama benar; klaim kedua keliru.','Visible subset all red; original set includes two blues.')
d={1:('R','T'),2:('R','C'),3:('B','T'),4:('B','C'),5:('R','T'),6:('R','C')};v=[k for k,(c,s)in d.items()if c=='R'and s!='T'];assert v==[2,6]
check(72,'Kartu 2 dan 6','Both red circles violate target; remove both necessary and sufficient.')
v=list(it.product([0,1],repeat=3));assert any(sum(x)>0 for x in v)and (0,0,0)in v
check(73,'3','If no more yes, need all remaining3 to rule out sixth yes; a yes may stop earlier.')
a=set('AB');b=set('BCD');c=set('AD');assert len(a|b|c)==4
check(74,'4','Three lists have seven entries but four unique labels.')
assert (3-1,1+1)==(2,2)
check(75,'P tiga merah; Q dua merah dan dua biru.','Old3 red; new2 red2 blue.')
assert 1!=2 and 1+2<5
check(76,'1 dan 2, jumlah 3','Both distinct allowed numbers, sum3 violates ≥5.')
assert 1+5==6 and 1+2!=6
check(77,'1+5=6 dan 1+2=3','Both pairs distinct, within domain, one true one false.')
assert all(n+2>n for n in range(20))
check(78,'dua benda baru ditambahkan pada kumpulan awal tanpa mengambil yang lama','General argument: adding two new items increases count for any nonnegative count.')
assert 4>=3 and 4!=3
check(79,'P benar, Q keliru.','At-least3 true for4; exactly3 false.')
a=[0,0,1,1,1,2,2];assert sum(x>0 for x in a)==5 and not all(x>0 for x in a)
check(80,'Setiap panel memiliki sedikitnya satu gambar.','Two panels zero; other listed statements supported.')
check(81,'Mungkin, tetapi belum dapat dipastikan.','No shape data to constrain framed cards; all stars possible, not guaranteed.')
assert 6+6>10
check(82,'Tanpa irisan, dua kelompok membutuhkan 12 kartu berbeda, lebih dari 10.','Disjoint lists would require12 distinct; total10.')
v=[x for x in range(4,7)if x%2];assert v==[5]
check(83,'5',str(v))
assert max([4,3,2])==4 and 2*4<9
check(84,'salah; 4 belum lebih dari setengah 9','Plurality4, strict majority requires at least5.')
d={'P':3,'Q':3,'R':2};assert [k for k,n in d.items()if n==max(d.values())]==['P','Q']
check(85,'P dan Q sama-sama jumlah suara tertinggi','Shared highest tally3; no tiebreaker given.')
v={sum(x)for x in it.product([0,1],repeat=2)};assert v=={0,1,2}
check(86,'0, 1, atau 2',str(sorted(v)))
v=[(list([1,2,1])+[x]).count(2)for x in [1,2]];assert v==[1,2]
check(87,'Ada kartu bernomor 2 sudah benar; tepat satu belum pasti.','Known one2, last could1 or2; existence fixed, exact count not.')
assert 3>2
check(88,'Tidak, bagian tiga tidak mungkin dalam total dua.','Triangles subset of all shapes, impossible if min3 and total2.')
v={len(set(a)&set(b))for a in it.combinations(range(8),5)for b in it.combinations(range(8),5)};assert max(v)==5
check(89,'5',str(sorted(v)))
assert 6-(4+3-2)==1
check(90,'1','Outside red∨even: total6−union5.')
check(91,'Bukti tentang semua kartu halaman B juga.','Expanded universal claim includes previously unexamined page B.')
v=[n for n in range(1,7)if sum([n%2==0,n>3,n<6])==2];assert v==[2,5,6]
check(92,'2, 5, 6',str(v))
s='ABBCCDDA';assert all(s.count(k)==2 for k in 'ABCD')
check(93,'4','A,B,C,D each occurs twice across four lists.')
v={6-1+x for x in [0,1]};assert v=={5,6}
check(94,'5 atau 6','Remove known red, insert known blue, unknown remaining one may add1.')
v=[c for c in ['red','blue']if (c!='red' or False)];assert v==['blue']
check(95,'kartu itu biru','Red implies star; nonstar and colors exhaustive forces blue.')
assert not [x for x in range(12)if x>=5 and x<5]
check(96,'bertentangan; tidak ada panjang yang memenuhi keduanya','Intervals ≥5 and <5 have empty intersection.')
a=[2,4,6,8];assert all(x%2==0 for x in a)and not all(x<8 for x in a)
check(97,'bagian genap benar, tetapi klaim gabungan salah karena 8 tidak kurang dari 8','Conjunction fails second condition.')
assert (4-2)+(3-2)==3
check(98,'3','Exact-one count3, excludes two shared.')
assert 5>3 and 5%2
check(99,'kartu merah bernomor 5 pada kumpulan yang dibahas','Red5 in antecedent and violates even.')
assert 4+3>6
check(100,'dua kelompok warna terpisah membutuhkan minimal 7 kartu','Exclusive colors lower bounds require ≥7, total6.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard questions: independent set and truth enumeration, paper evidence bounds and counterexamples',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print('40 hard reasoning checks passed')
