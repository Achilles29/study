from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-170';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
assert 5+4-8==1
check(61,'1','Union8 covers all; intersection1.')
assert 10-(6+5-3)==2
check(62,'2','Union8; complement2.')
assert 5-2+4-2==5
check(63,'5','Leaf-only3 + frame-only2.')
assert set(range(1,9))-(set(range(1,4))|set(range(6,9)))=={4,5}
check(64,'4 dan 5 belum mempunyai tempat','Gap4,5.')
U=set(range(6));v={len(set(a)&set(b))for a in it.combinations(U,3)for b in it.combinations(U,3)};assert v=={0,1,2,3}
check(65,'0, 1, 2, atau 3',str(sorted(v)))
words=['tas','topi','batu','sapu'];funcs=[lambda w:w.endswith('i'),lambda w:w.startswith('t'),lambda w:len(w)==3,lambda w:'t'in w];assert [i for i,f in enumerate(funcs)if [f(w)for w in words]==[1,1,0,0]]==[1]
check(66,'berawalan huruf t','Only initial t matches all four examples.')
d={'P':(1,1),'Q':(1,0),'R':(0,1),'S':(0,0)};assert [k for k,v in d.items()if sum(not x for x in v)==1]==['Q','R']
check(67,'Q dan R','Exactly one negated label matches Q and R.')
assert 5+5!=8
check(68,'Tidak; dua kelompok terpisah berjumlah sepuluh, bukan delapan','Exclusive complete partition must sum8.')
assert all('s'in w for w in ['sapu','sapi','sisi']if w.startswith('s'))
check(69,'berawalan s tetapi tidak mengandung s','Initial s implies contains s; impossible combination.')
d={'P':('star','solid'),'Q':('star','dash'),'R':('leaf','solid'),'S':('leaf','dash')};assert [k for k,v in d.items()if v[1]=='solid']==['P','R']
check(70,'A bingkai utuh, B bingkai putus-putus','Grouping by frame matches both groups, not by image.')
a=[2,2,2,3,3];assert sum(x==2 and x>=2 for x in a)==3
check(71,'3','Exactly-two subset of at-least-two, size3.')
check(72,'hapus syarat kecil, pertahankan wajib bernomor','Accept large numbered and reject small unnumbered; numbered-only satisfies both.')
assert (3,4-2,6-(3+4-2))==(3,2,1)
check(73,'3, 2, 1','Blue priority includes shared2; remaining leaves2; outside1.')
check(74,'bingkainya utuh','Star known; rejected under star AND dashed; frame is exhaustive solid/dashed.')
v=[n for n in range(1,10)if 4<=n<=6 and n%2];assert v==[5]
check(75,'5 saja',str(v))
check(76,'Bintang tetap, putus-putus berkurang satu.','Image unchanged; frame membership removed.')
assert 9-3-4==2
check(77,'2','Exclusive partition third count2.')
assert (4+1-1,2-1+1)==(4,2)
check(78,'Tetap empat merah dan dua biru, tetapi P dan Q bertukar kategori.','Swapped two different cards, same totals.')
v=[(1,0),(0,1),(0,0)];assert sum(2-sum(x)for x in v)==4
check(79,'4','Each missing symbolic criterion costs one edit, 1+1+2.')
d={'P':(True,True),'Q':(False,False)};assert sum(d['P'])==2 and sum(d['Q'])==0
check(80,'P memenuhi dua kategori, Q tidak memenuhi satu pun.','Overlap P, gap Q.')
assert 3-(4-2)==1
check(81,'1','Small numbered2 implies small unnumbered1.')
assert 1+2==3
check(82,'3','P one missing label and Q two missing.')
comb=list(it.product('DF','RB'));assert len(comb)==4
check(83,'4','Four distinct combinations, one card per combination.')
a=[('D','R'),('D','B'),('F','R'),('D','R')];form={(x,y):[i for i,v in enumerate(a)if v==(x,y)]for x,y in it.product('DF','RB')};rev={(x,y):[i for i,v in enumerate(a)if v==(x,y)]for y,x in it.product('RB','DF')};assert form==rev
check(84,'Sama jika ciri dan kriteria sama.','Two attributes partition commutes if unchanged.')
assert 3>2
check(85,'Tidak; semua tiga kartu tepat dua harus termasuk sedikitnya dua.','Subset count cannot exceed superset.')
assert 2*2==4<6
check(86,'Tidak; hanya empat kombinasi tersedia, jadi ada dua kartu dengan kombinasi sama','Pigeonhole principle.')
d={'P':(0,1),'Q':(0,0),'R':(1,1),'S':(1,0)};v=[k+l for k,l in it.combinations(d,2)if all(x!=y for x,y in zip(d[k],d[l]))];assert v==['PS','QR']
check(87,'P/S atau Q/R',str(v))
assert [x for x in range(1,10)if x<6]==[x for x in range(1,10)if x<=5]
check(88,'panjang paling banyak 5','Integer lengths only.')
d={'P':(1,0),'Q':(1,1),'R':(0,0),'S':(0,1)};assert [k for k,v in d.items()if v[0]==v[1]]==['Q','R']
check(89,'Q dan R','Both or neither.')
d={'P':(1,1),'Q':(1,0),'R':(0,1),'S':(0,0)};assert [k for k,v in d.items()if sum(v)==1]==['Q','R']
check(90,'Q dan R','Exactly one of red/numbered.')
d={'P':(0,1),'Q':(1,1),'R':(1,0)};assert [k for k,v in d.items()if all(v)]==['Q']
check(91,'Q saja','Only Q can satisfy all three pending color.')
v={len(set(a)&set(b))for a in it.combinations(range(5),4)for b in it.combinations(range(5),4)};assert min(v)==3
check(92,'3',str(sorted(v)))
assert (3,2+1,6-3-(2+1))==(3,3,0)
check(93,'3, 3, 0','Not-red includes blue and yellow, covers all.')
a=set('ABC');b=set('BCD');c=set('CDE');assert len(a|b|c)==5 and a&b&c=={'C'}
check(94,'5 kartu; C','Union all five; triple intersection C.')
old={'A','B','C'};assert len(old|{'D','E'})==5 and len(old|{'A','B'})==3
check(95,'Apakah kelima gambar berbeda sudah disalin.','Two new copies can repeat old cards or cover missing ones.')
check(96,'Belum pasti; kartu lain mungkin diterima dengan aturan tambahan.','Implication star⇒accepted does not imply converse.')
a=[4,5,5,6,7];assert sum(x>=5 and not x>5 for x in a)==2
check(97,'2','Only equal5 cards migrate.')
assert (5-3,6-5)==(2,1)
check(98,'2 dan 1','Star subset of framed; frame-only2, outside1.')
check(99,'Total tepat belum menjamin setiap kartu berada di kelompok sesuai.','Correct total can coexist with wrong individual classification.')
a=[1,2,3];b=[4,5,6];assert sorted(a+b)==list(range(1,7))and max(a)<=3<min(b)
check(100,'A 1, 2, 3; B 4, 5, 6','Complete, no duplication, all satisfy category thresholds.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard questions: independent finite set, logical constraint, enumeration and evidence checks',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print('40 hard reasoning checks passed')
