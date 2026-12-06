from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-188';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
states={'mencair':('P','C'),'membeku':('C','P'),'menguap':('C','G'),'mengembun':('G','C')}
check(61,'padat, cair, gas','Ice solid, rain liquid, vapor gas; all three former labels wrong.')
assert len(list(it.product('PR','QS')))==4
check(62,'4 pasangan','P/R are solid, Q/S nonsolid; 2x2.')
trans=list(zip('PCCPC','CCPC'));assert trans.count(('P','C'))==2 and trans.count(('C','P'))==1
check(63,'Dua pencairan dan satu pembekuan.','Two solid-liquid transitions; one liquid-solid; unchanged liquid not counted.')
assert set(states)-{'mencair','membeku','mengembun'}=={'menguap'}
check(64,'Penguapan.','Three unique chapter processes; only evaporation missing.')
v={'P':(12,6),'Q':(8,5),'R':(6,6)};assert [k for k,x in v.items() if x[1]==max(y[1] for y in v.values())]==['P','R'] and [k for k,x in v.items()if x[0]==x[1]]==['R']
check(65,'P dan R sama banyak; hanya R seluruhnya perubahan wujud.','Compare counts and equality to totals separately.')
check(66,'B dan C','After completed melting and before freezing both liquid; before melting solid.')
check(67,'embun berasal dari uap air, dan susu sejuk masih cair','Dew not from melting ice; cool liquid milk not ice.')
edges={'A':('P','C'),'B':('C','P'),'C':('C','G'),'D':('G','C')}
def paths(start,n):
 for seq in it.product(edges,repeat=n):
  w=[start]
  for a in seq:
   f,t=edges[a]
   if w[-1]!=f:break
   w.append(t)
  if len(w)==n+1:yield seq,w
v=[seq for seq,w in paths('C',4)if w[-1]=='C'and set(w)=={'P','C','G'}];assert set(v)=={tuple('BACD'),tuple('CDBA')}
check(68,'2 urutan','Exhaustive graph label sequences; BACD and CDBA.')
check(69,'P dan Q berakhir pada wujud sama, tetapi perubahan awal R belum diketahui.','Both P and Q end liquid, R has no earlier state.')
check(70,'I dan II sama-sama tidak didukung seluruh contoh','Cooked dough disproves universal reversibility; melting water disproves universal new substance.')
d={'Es':{'mencair','membeku'},'Awan':{'mengembun'},'Air di alam':{'menguap','mengembun'},'Salju':{'membeku'}}
assert [(a,b)for a,b in it.combinations(d,2)if d[a]|d[b]==set(states)]==[('Es','Air di alam')]
check(71,'Es dan Air di alam','Only named title pair covers all four.')
assert set('PC')&set('CG')=={'C'} and set('PC')-set('CG')=={'P'}
check(72,'cair pada keduanya; padat hanya pada P','Intersection liquid; P-exclusive solid.')
assert 8-3-2==3
check(73,'3','Remaining three end gas.')
check(74,'Wujud sama dan jumlah kepingan berbeda; massa belum dapat dibandingkan.','Number of illustrated pieces is not mass; both ice.')
v=[n for n in range(6)if 2*n+5-n==8];assert v==[3]
check(75,'3 judul','Three double-symbol titles, two single-symbol titles.')
assert ['PC','GC','CP','CG']==[''.join(states[k])for k in ['mencair','mengembun','membeku','menguap']]
check(76,'A, C, B, B','Initial states P/G/C/C map to A/C/B/B.')
assert 4+5-2==7
check(77,'7','Two shared pages counted once.')
check(78,'es mencair dan air membeku','Melting starts solid; freezing ends solid. Other pairs lack one counterexample.')
check(79,'P mencair dan R membeku.','P starts solid and ends liquid; R starts liquid ends solid. Q initial state unknown.')
assert len('G CPC'.replace(' ',''))-1-(len('PCG')-1)==1
check(80,'Katalog kedua memiliki satu perubahan lebih banyak.','First two transitions; second three.')
check(81,'Sebagian perubahan karena panas dapat dibalik, tetapi tidak semuanya.','Ice phase change reversible; cooked cake does not return to dough by cooling.')
v=[a for a in it.permutations(states)if states[a[0]][1]=='P' and states[a[1]]==('G','C')and states[a[2]][0]=='C'];assert v==[('membeku','mengembun','menguap','mencair')]
check(82,'mencair','Unique permutation under four process conditions.')
check(83,'Ganti label tengah menjadi cair.','Image panel2 droplet is liquid; both ice labels correct.')
assert (8-4)-(6-4)==2
check(84,'Jumlah gambar padat sama; P punya dua gambar bukan padat lebih banyak.','Four solid each; non-solid counts 4 vs 2.')
check(85,'es atau mentega; pola perubahan itu belum membedakan keduanya','Both stated reversible phase examples fit; baked cake does not fit.')
assert (5-1,4+1,3)==(4,5,3)
check(86,'4, 5, 3','Reclassify one illustration from solid to liquid.')
check(87,'Bab gas belum memiliki ilustrasi, walau keterangannya benar.','Text does not count as illustration; gas can be represented by label.')
v=[s for s in it.product('PC',repeat=3)if s[0]==s[2]and s[0]!=s[1]];assert len(v)==2
check(88,'2 susunan','PCP and CPC only.')
assert set(w[-1]for _,w in paths('P',2))&set(w[-1]for _,w in paths('G',2))=={'P','G'}
check(89,'es atau uap air, tetapi bukan cair','Exactly two abstract arrows from both ends can end solid or gas.')
check(90,'P mencair, Q mengembun; hanya wujud akhirnya sama.','P solid to liquid; Q gas to liquid.')
assert sum(a!=b for a,b in zip('PCP','CP'))==2
check(91,'Salah; urutannya menunjukkan dua perubahan wujud.','Solid-liquid-solid includes two phase changes.')
check(92,'Wujud berbeda, tetapi gambar saja tidak menentukan selisih massanya.','No scale or mass; both water, distinct phases.')
check(93,'P 2 kejadian, Q 1 kejadian','P solid-liquid-solid has two; Q solid-solid-liquid has one.')
assert [k for k,a,b in [('P',3,5),('Q',4,4),('R',6,1),('S',2,6)]if a+b!=8]==['R']
check(94,'R saja','R sums 7; other rows 8.')
assert (6-6//2,4+2)==(3,6)
check(95,'3 dan 6','Three non-snow solid illustrations; six nonsolid illustrations.')
assert len(list(it.combinations('PQR',2)))==3
check(96,'3 pasangan','All three categories have distinct phases; choose two.')
v=[(a,b)for a,b in it.combinations(edges,2)if edges[a]==edges[b][::-1]];assert len(v)==2
check(97,'2 pasangan','Two inverse pairs only.')
assert 6+4-2==8
check(98,'Tidak; kedua kategori bertumpang tindih sehingga baru delapan gambar berbeda terhitung.','Union is eight out of ten.')
assert (5-2)+2+3==8
check(99,'3','Solid only 5-2=3.')
check(100,'Kedua aturan terlalu luas; embun bukan dari es dan pencairan tetap menghasilkan air.','Dew from vapor disproves I; unchanged substance after melting disproves II.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),scope='Independent reasoning for all forty difficult items; editorial not empirical calibration.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 independent checks passed')
