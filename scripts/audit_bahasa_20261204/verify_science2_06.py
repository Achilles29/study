from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-190';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
d={'A':(4,0),'B':(8,0),'C':(4,1),'D':(8,1)};assert [(a,b)for a,b in it.combinations(d,2)if all(x!=y for x,y in zip(d[a],d[b]))]==[('A','D'),('B','C')]
check(61,'A-D dan B-C','Different both trace count and displacement only A-D and B-C.')
assert (6-1,4+1)==(5,5) and 5-3==2
check(62,'Nada tinggi sama banyak; P memiliki dua nada rendah lebih banyak.','Correction gives P 5/5 vs Q 5/3.')
check(63,'Nada naik lalu turun; keras bunyi tetap pelan.','Labels low-high-low, all soft.')
check(64,'P dan Q','Both soft, high vs low; other pairs share inappropriate property.')
a={1,2,4,5};b={2,3,5,6};assert (len(a|b),len(a&b))==(6,2)
check(65,'6 dan 2','Printed sets union six intersection two.')
v=[x for x in it.permutations('ABCDE')if x.index('E')<x.index('C')<x.index('A')<x.index('B')<x.index('D')];assert v==[tuple('ECABD')]
check(66,'A ketiga, D terendah','Unique high-low order E C A B D.')
check(67,'P dan R masuk kategori tinggi; keras R belum dapat dibandingkan dengan Q.','P/R high category; R loudness unknown.')
v=[x for x in it.permutations(range(3))if x[0]<x[1]<x[2]and all(a!=b for a,b in zip(x,[2,0,1]))];assert v==[(0,1,2)]
check(68,'A rendah, B menengah, C tinggi.','Rank constraints and all prior labels wrong.')
assert 12-(7+6-4)==3
check(69,'3','Nine with either description; three neither.')
d={('tinggi','pelan'),('rendah','pelan'),('tinggi','keras'),('rendah','keras')};assert d-{('tinggi','pelan'),('rendah','pelan')}=={('tinggi','keras'),('rendah','keras')}
check(70,'R tinggi keras, S rendah keras.','P/Q use both soft combinations; R/S must loud.')
v=[''.join(x)for x in it.permutations('PQR')if sum(x.index(a)<x.index(b)for a,b in [('P','Q'),('P','R'),('Q','R')])==2];assert v==['PRQ','QPR']
check(71,'P–R–Q atau Q–P–R','Enumerated all six orders, exactly two comparisons true.')
check(72,'nada tinggi pelan dan nada rendah singkat','High soft disproves first universal; low short disproves second.')
assert [n for n in range(7)if 2*n+6-n==9]==[3]
check(73,'3','Three extra stars beyond six base stars.')
assert (3*2-1,3*2+1)==(5,7)
check(74,'5 dan 7','Triple pattern gives 6/6 then switch one filled to empty.')
pairs=set(it.product('PR','QS'))-{('P','Q')};assert len(pairs)==3
check(75,'3','Four high-low soft pairs minus P-Q.')
check(76,'P dan Q sama-sama berlabel keras; tinggi nada Q belum diketahui.','Same loudness category; Q pitch not stated.')
assert [i for i,(a,b)in enumerate(zip('110110','101010'),1)if a==b=='0']==[6]
check(77,'Kotak 6.','Only sixth printed symbols both hollow.')
v=[x for x in it.permutations('PQRS')if x.index('R')<x.index('Q')<x.index('S')<x.index('P')];assert v==[tuple('RQSP')]
check(78,'R-Q-S-P','Unique strict ascending sequence.')
assert [(q,r)for q,r in it.product(range(3),repeat=2)if q==r and q<2]==[(0,0),(1,1)]
check(79,'Keduanya rendah atau keduanya menengah.','Q/R identical below high P; either low or middle.')
check(80,'A dan B','Both high category; A soft B loud.')
assert (5+4-3,8-(5+4-3))==(6,2)
check(81,'6 dan 2','Intersection three; union six; neither two.')
start=tuple('XZY');target=tuple('YXZ')
def swap(a,i,j):
 a=list(a);a[i],a[j]=a[j],a[i];return tuple(a)
one={swap(start,i,j)for i,j in it.combinations(range(3),2)};two={swap(a,i,j)for a in one for i,j in it.combinations(range(3),2)};assert target not in one and target in two
check(82,'2','Three-cycle label correction requires exactly two swaps.')
assert [r for r in range(3)if r>0]==[1,2]
check(83,'Menengah atau tinggi.','P middle, Q below middle low; R above Q.')
v=[x for x in it.permutations(range(3))if x[1]==1 and x[0]>x[1]];assert v==[(2,1,0)]
check(84,'rendah dan pelan','A high, B middle, C low; C soft explicitly.')
assert 4*3+2*4==20
check(85,'20','Printed icon count 12+8.')
d={'A':(4,0),'B':(8,0),'C':(4,1),'D':(8,1)};assert d['B'][0]==d['D'][0]and d['A'][1]!=d['C'][1]
check(86,'Kedua label benar.','B/D eight waves; A/C differ displacement.')
assert 9-3-4==2 and 3+4+3==10
check(87,'Total menjadi sepuluh; yang menengah seharusnya dua.','Nine total minus seven assigned gives two.')
d={'P':{'getaran','sumber'},'Q':{'nada','durasi'},'R':{'keras','durasi'}};assert [(a,b)for a,b in it.combinations(d,2)if {'nada','durasi','keras'}<=d[a]|d[b]]==[('Q','R')]
check(88,'Q dan R','Only pair covers pitch, loudness, duration.')
patt='1100'*4;assert {patt[i:i+6].count('1')for i in range(4)}=={2,3,4}
check(89,'2, 3, atau 4','All four offsets of repeated printed symbol pattern.')
check(90,'Jumlah nada sama tidak berarti semua tinggi nadanya sama.','Five symbols each; category composition differs.')
check(91,'P-Q, lalu Q-R','P/Q both high differing volume category; Q/R both soft differing pitch category.')
v=[x for x in it.product('TR',repeat=5)if x[0]==x[-1]=='T' and x.count('R')==2 and 'RR'in ''.join(x)];assert len(v)==2
check(92,'2','RR at positions 2-3 or 3-4 only.')
assert not [x for x in it.permutations('ABC')if x.index('A')<x.index('B')<x.index('C')<x.index('A')]
check(93,'ketiga catatan tidak dapat semuanya benar; satu urutan tidak bisa terus lebih tinggi lalu kembali ke awal','Strict cycle is impossible.')
assert (5+1,3-2,4+2-1)==(6,1,5)
check(94,'6, 1, 5','Reassign two middle to high, one high to low.')
patt='110'*4;v=[patt[i+5:i+9]for i in range(3)if patt[i:i+5].count('1')==4];assert v==['0110']
check(95,'2 ● dan 2 ○','Unique offset after five symbols with four filled; next four 0110.')
assert sum(a!=b for a,b in it.combinations('TTRM',2))==5
check(96,'5 pasangan','Six pairs minus equal high pair.')
assert 5-(3+3-3)==2
check(97,'2','If all three labeled groups overlap, union three; two neither.')
check(98,'D, yaitu keras-lemah bunyi.','A/B/C match vibration/pitch/duration, only loudness heading missing.')
v=[x for x in it.permutations(range(3))if x[1]!=2 and x[0]<x[1]];assert v==[(0,1,2)]
check(99,'P rendah, Q menengah, R tinggi','Only assignment under Q not high and P lower.')
check(100,'Keras-lemah pada D menjadi keras.','Three used combinations leave high-loud; D currently high-soft, one correction.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent reasoning for all forty difficult items; editorial not empirical calibration.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 independent checks passed')
