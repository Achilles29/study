from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-189';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
check(61,'Bulan dan lampu.','Moon natural reflector only; lit lamp artificial source.')
assert 6+5-3==8
check(62,'8','Union: 6+5-3.')
check(63,'Q atau R.','Moon and mirror reflect; lit lamp produces light.')
v=[a for a in it.permutations('BTO')if a[0]=='B'and all(x!=y for x,y in zip(a,'OBT'))];assert v==[('B','T','O')]
check(64,'Q tembus sebagian, R tidak tembus.','Given P clear, derangement of original O,B,T gives unique B,T,O.')
assert (10-7)-(8-7)==2
check(65,'Sumber cahaya sama banyak; P punya dua gambar pemantul lebih banyak.','7 each, non-sources 3 and 1.')
check(66,'P memang sumber; Q bukan sumber; R belum cukup dijelaskan.','Lit lamp source; moon reflects; white color insufficient.')
d={'A':{'alami','buatan'},'B':{'pantulan'},'C':{'bening','pantulan'},'D':{'sebagian','buatan'}};assert [(a,b)for a,b in it.combinations(d,2)if {'alami','bening','pantulan'}<=d[a]|d[b]]==[('A','C')]
check(67,'A dan C','Unique coverage of natural source, clear material and reflection.')
check(68,'cermin biasa dan lampu listrik menyala','Mirror shiny non-source; lamp artificial source.')
d={'P':('B',False),'Q':('T',False),'R':('O',False),'S':('O',True)};assert [k for k,(a,b)in d.items()if a=='B'and not b]==['P']
check(69,'P','Both labels differ; clear and non-source.')
check(70,'I terbantah oleh daun jambu; II tidak terbukti dari warna siluet.','Guava leaf also oval; black printed silhouette not evidence original color.')
assert len(list(it.product(['Matahari','lampu'],['Bulan','cermin','sendok'])))==6
check(71,'6 pasangan','2 source options times 3 non-source options.')
check(72,'P dan Q berbeda bentuk benda meski siluetnya sama; bentuk benda R belum pasti.','Given disc and ball; round silhouette cannot identify R.')
assert [n for n in range(7)if 2*n+(6-n)==10]==[4]
check(73,'4','Six cards, four additional symbols means four source cards.')
assert {3+2+x for x in [0,1]}=={5,6}
check(74,'5 atau 6 kartu','Five confirmed sources plus at most one unknown.')
check(75,'alami, buatan, pemantul','Sun, lit lamp, moon respectively.')
check(76,'pemantulan, tembus sebagian, sumber cahaya','L reflection, N translucent, K emission.')
assert (7-2,4+2,3)==(5,6,3)
check(77,'5, 6, 3','Move two natural cards to artificial.')
check(78,'Q saja','Only Q explicitly emits light; not reflection alone.')
d={'P':'B','Q':'T','R':'O','S':'B'};assert [(a,b)for a,b in it.combinations(d,2)if d[a]!=d[b]and 'O'not in (d[a],d[b])]==[('P','Q'),('Q','S')]
check(79,'2 pasangan','Clear/translucent pairs P-Q and Q-S.')
check(80,'Kertas tembus sebagian dan Bulan.','Translucent transmits with unclear text; moon bright reflector.')
assert [c for c in 'BTO' if 3+(c!='O')==4]==['B','T']
check(81,'Bening atau tembus sebagian.','Any transmitting category gives fourth transmitting item.')
assert 7+5==12!=14
check(82,'Klaim total, sebab dua kelompok hanya berjumlah 12.','Exhaustive disjoint groups 7+5=12.')
check(83,'Tukar label cermin dan lampu menyala.','Sun already correct; other two labels switched.')
assert 8+6-4==10
check(84,'10','Four overlapping illustrations counted once.')
check(85,'Ya, bentuk serta warnanya berbeda meski siluet sama.','Ball versus disc, blue versus green, both round silhouettes.')
d={'P':('alami','sumber'),'Q':('buatan','sumber'),'R':('alami','pemantul'),'S':('buatan','pemantul')};assert [k for k,x in d.items()if x==('buatan','pemantul')]==['S']
check(86,'S','Only S artificial reflector.')
check(87,'Kalimat di bawah bagan saja.','Two diagram captions true, sentence falsely equates reflector and source.')
check(88,'P-R-Q-S','Lit lamp source, mirror reflector, clear glass, translucent paper.')
assert len(list(it.product(range(2),range(2),range(1))))==4
check(89,'4 set','2 natural choices, 2 artificial choices, 1 reflector.')
check(90,'Foto ketiga.','Bright illuminated mirror does not emit light itself.')
assert (3,5-2+1,4+2-1)==(3,4,5)
check(91,'3, 4, 5','Natural unchanged, two artificial to reflector and one reverse.')
d={'X':set('BT'),'Y':{'O'},'Z':{'T'}};assert [(a,b)for a,b in it.combinations(d,2)if not d[a]&d[b]]==[('X','Y'),('Y','Z')]
check(92,'X-Y dan Y-Z','X possible clear/translucent, Y opaque, Z translucent; X-Z may agree.')
check(93,'Peran P sebagai sumber; nama Q belum pasti.','Sun known source, many reflectors possible.')
d={'P':{'alami','pantulan'},'Q':{'buatan'},'R':{'buatan','pantulan'}};assert len([(a,b)for a,b in it.combinations(d,2)if d[a]|d[b]=={'alami','buatan','pantulan'}])==2
check(94,'2 pasangan','P-Q and P-R.')
check(95,'I sesuai sifat bening, II bertentangan dengan I.','Clear glass transmits; cannot simultaneously transmit none under same example.')
assert sum(a!=b for a,b in it.combinations('BBTO',2))==5
check(96,'5 pasangan','Six possible pairs minus one same-category pair.')
assert (4+3-2,9-4-3)==(5,2)
check(97,'5 sumber dan 2 pemantul','Seven sources minus two, two reflectors unchanged.')
check(98,'A dan B','Both transmit and neither emits, but one clear and one translucent.')
shapes=['lingkaran','persegi','lingkaran','segitiga','persegi'];assert shapes.count('lingkaran')==2 and len(set(shapes))==3
check(99,'2 label dan 3 nama bentuk','Two missing circle labels; three distinct shapes.')
v=[x for x in it.permutations('ABP')if x[0]!='P'and x[1]!='P'and x[1]!='A'];assert v==[('A','B','P')]
check(100,'Satu, ubah R menjadi pemantul.','Q artificial, P natural, R reflector; one stated wrong assignment.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent reasoning for all forty difficult items; editorial not empirical calibration.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 independent checks passed')
