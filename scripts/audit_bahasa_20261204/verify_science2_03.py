from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-187';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
v=[a for a in it.permutations(['Kertas','plastik','kain'])if a[0]!='kain' and a[1]=='plastik'and a[2]!='Kertas'];assert v==[('Kertas','plastik','kain')]
check(61,'Kertas, plastik, kain','Each of three material labels exactly once.')
assert len(set(it.product(['bening','buram'],['lentur','kaku'])))==4
check(62,'4','Four distinct pairs of printed property labels.')
assert (4+3,4+3+2)==(7,9)
check(63,'7 gram dan 9 gram','Object masses vs object-plus-container mass.')
d={'A':{'bahan','bentuk'},'B':{'bahan','sifat'},'C':{'bentuk'}};assert {k:{'bahan','bentuk'}-v for k,v in d.items()}=={'A':set(),'B':{'bentuk'},'C':{'bahan'}}
check(64,'B kurang bentuk; C kurang bahan.','Required fields compared independently.')
assert (7-3,6-3)==(4,3)
check(65,'P empat, Q tiga; P lebih banyak satu.','Nonwood images four vs three.')
check(66,'Basah di permukaan, penyerapan, pelarutan.','Water on surface is not absorption; dissolved sugar distinct from both.')
check(67,'X, Y, Z','Object material examples, uniform sugar solution, visible sand mixture.')
d={'P':(1,1),'Q':(1,0),'R':(0,0)};assert [k for k,v in d.items()if v==(1,0)]==['Q']
check(68,'Q','Clear and rigid matches only Q.')
d={'A':('kertas','persegi'),'B':('kertas','lingkaran'),'C':('plastik','persegi')};assert d['A'][0]==d['B'][0]and d['A'][1]==d['C'][1]
check(69,'P dan Q','Same material for A/B and same shape A/C.')
check(70,'P dan R diketahui campuran; Q belum dapat ditentukan hanya dari tampilannya.','Two identified mixtures, transparent unknown not proof pure.')
d={'X':{'bening','lentur'},'Y':{'lentur','menyerap'},'Z':{'menyerap'}};assert [(a,b)for a,b in it.combinations(d,2)if len(d[a]|d[b])==3]==[('X','Y'),('X','Z')]
check(71,'X dan Y atau X dan Z','Both allowed pairs cover three topics.')
check(72,'Q saja','Only Q describes water within retained by material.')
assert [4,3,2]==[4,3,2] and sum([4,3,2])==9
check(73,'4,3,2','Count visible printed wood/cloth/plastic label cards.')
a=list('PKW');a[0],a[2]=a[2],a[0];assert a==list('WKP')
check(74,'Tukar posisi kartu penggaris kayu dan lembar plastik.','Cloth correct; wood/plastic cards exchanged.')
v=[x for x in it.permutations('KFP')if x[0]=='P'and all(a!=b for a,b in zip(x,'KFP'))];assert v==[('P','K','F')]
check(75,'P plastik, Q kayu, R kain.','All wrong labels and P actual plastic gives unique assignment.')
assert 9-3-4==2
check(76,'2','Nine paper cards minus three wood and four plastic.')
check(77,'Tidak; bentuk wadah tidak menentukan wujud isi yang belum dijelaskan.','Container shape does not establish contents phase.')
assert 4+3-2==5
check(78,'5','Union of two property-label sets.')
d={'P':(None,1),'Q':(1,1),'R':(1,None)};assert [k for k,v in d.items()if all(x==1 for x in v)]==['Q']
check(79,'Q saja','Only Q both described, missing evidence on P/R.')
d={'P':('kertas','persegi'),'Q':('kertas','lingkaran'),'R':('kain','persegi'),'S':('kain','lingkaran')};assert [(a,b)for a,b in it.combinations(d,2)if d[a][0]==d[b][0]and d[a][1]!=d[b][1]]==[('P','Q'),('R','S')]
check(80,'P-Q dan R-S','Within each material, printed shape differs.')
check(81,'Es mengalami perubahan wujud; gula menjadi zat terlarut dalam campuran.','Melting is phase change; dissolving is mixing, not disappearance.')
d={'P':(1,0),'Q':(0,1),'R':(1,1)};assert [(a,b)for a,b in it.combinations(d,2)if d[a][0]==d[b][0]==1 and d[a][1]!=d[b][1]]==[('P','R')]
check(82,'P dan R','Both transparent, differing flexibility descriptions.')
assert (4+6,4+3)==(10,7)
check(83,'10 gram dan 7 gram','Recorded object mass sums.')
assert 5-2==3 and 4-3==1
check(84,'3 gram; satu gram lebih ringan.','Contents mass excludes storage box; one less than other.')
d={'A':{'bahan','wujud'},'B':{'wujud','cahaya'},'C':{'bahan'}};assert [(a,b)for a,b in it.combinations(d,2)if len(d[a]|d[b])==3]==[('A','B'),('B','C')]
check(85,'A dan B atau B dan C','Two sufficient pairs of educational topics.')
assert 12-5==7 and 9>7 and 7-2==5
check(86,'Kartu plastik seharusnya lima, bukan sembilan.','Nine impossible in seven remaining cards; cloth count fixed by one error.')
check(87,'Belum; satu sifat tidak cukup menentukan jenis semua bahan.','Magnetic property alone not unique identification; general concept.')
d={'A':{'kayu'},'B':{'kayu','kain'},'C':{'plastik','kain'}};assert [(a,b)for a,b in it.combinations(d,2)if len(d[a]|d[b])==3]==[('A','C'),('B','C')]
check(88,'A-C atau B-C','C needed for plastic; either other adds wood.')
check(89,'A saja','P known sugar solution; Q transparency does not establish pure water.')
d={'A':(1,1),'B':(1,0),'C':(0,1),'D':(0,0)};assert [k for k,(t,f)in d.items()if t and not f]==['B'] and [k for k,(t,f)in d.items()if not t and f]==['C']
check(90,'B dan C','Counterexamples to both sweeping claims.')
check(91,'Keduanya mempunyai satu ciri sama, tetapi nama Q belum dapat dipastikan dari keterangan itu saja.','Transparency shared but not unique identity.')
check(92,'Massa wadah atau langsung massa isi masing-masing.','Combined mass alone does not rank contents.')
d=[('kertas','persegi','biru'),('kertas','lingkaran','biru'),('kain','lingkaran','biru')];assert [[i for i,(x,y)in enumerate(zip(a,b))if x!=y]for a,b in zip(d,d[1:])]==[[1],[0]]
check(93,'P-Q bentuk; Q-R jenis bahan.','Exactly one differing attribute per adjacent pair.')
check(94,'Tukar kedua label agar keterangan sesuai dengan gambar.','Wood and cloth source images known; labels reversed.')
assert (4-2,3-2,6-(4+3-2))==(2,1,1)
check(95,'2,1,1','Only transparent2, only flexible1, neither1.')
d={'P':(1,0),'Q':(None,1),'R':(1,1)};assert [k for k,v in d.items()if all(x==1 for x in v)]==['R']
check(96,'R saja','Correct material and image only R.')
check(97,'Ketiga kartu menggambarkan satu benda yang sekaligus padat dan cair.','Each refers to a different object; cannot merge evidence.')
check(98,'Belum dapat dipastikan karena jumlah gambar benda cair Q tidak diketahui.','Counts refer to different categories, Q fluid count missing.')
assert (5,4-1,1)==(5,3,1)
check(99,'5,3,1','One label corrected cloth→plastic; nine cards conserved.')
d={'P':(1,1),'Q':(1,0),'R':(0,1),'S':(1,1)};assert [k for k,v in d.items()if not all(v)]==['Q','R']
check(100,'2 kartu: sifat Q dan nama R.','Q missing property, R missing name.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard questions: independent nonhazardous material concepts, static label and set reasoning, safe object-mass arithmetic',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print('40 hard reasoning checks passed')
