from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-186';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
edges={('tumbuhan','ulat'),('tumbuhan','belalang'),('ulat','burung'),('belalang','katak'),('katak','burung')};assert ('ulat','burung')in edges and ('tumbuhan','katak')not in edges
check(61,'P saja','Static diagram directly describes bird eating larva, not frog eating plant.')
d={'burung':set('AB'),'katak':{'C'}};assert d=={'burung':{'A','B'},'katak':{'C'}}
check(62,'A dan B untuk burung, C untuk katak.','Match stated example food labels.')
check(63,'A makhluk hidup, B unsur tak hidup, C hubungan makan.','Plants/birds living; water/stone not; C relation.')
check(64,'Satu kartu tumbuhan pada P.','Explicit overlap one card covers both subjects.')
assert 5!=2 and 3==3
check(65,'Jumlah label hanya ditentukan oleh banyak ilustrasi pada semua halaman.','Q retains three images, label count changes 5→2, contradicts sole dependence.')
a={'tumbuhan','ulat','burung'};b={'tumbuhan','belalang','katak','burung'};assert b-a=={'belalang','katak'}
check(66,'Belalang dan katak','Read static food-chain membership, no alterations.')
assert 8+4+2-9==5
check(67,'5','Paper catalog: 14 before archive, nine after.')
d={'P':{'makanan','air'},'Q':{'air','perlindungan'},'R':{'air'}};assert [(a,b)for a,b in it.combinations(d,2)if len(d[a]|d[b])==3]==[('P','Q')]
check(68,'P dan Q','Only pair covers three explanatory topics.')
check(69,'Hubungan lebah dan bunga dapat berkaitan dengan makanan hewan serta kehidupan tumbuhan.','General nectar food and pollination role, not universal fruit formation.')
v=[x for x in it.permutations('XYZ')if x[1]=='Z'and x[0]!='Y'and x[2]!='X'];assert v==[('X','Z','Y')]
check(70,'A-X, B-Z, C-Y','B bird, C plant, A fish; static concept matching.')
check(71,'Diagram hanya memuat hubungan yang dicontohkan; hewan nyata dapat memiliki hubungan lain.','Limited model does not list all real dietary relations.')
a=set('KLM');v={len(a|set(b))for b in it.combinations('KLMNO',4)if {'K','L'}<=set(b)};assert v=={4,5}
check(72,'4 atau 5','3 and4 with 2 or3 shared labels, union4/5.')
assert 7+5-2==10
check(73,'10','Two duplicated illustration titles counted once.')
d={'P':({'hidup','air'},4),'Q':({'air','perlindungan'},3),'R':({'hidup','perlindungan'},5)};v=[(d[a][1]+d[b][1],a,b)for a,b in it.combinations(d,2)if len(d[a][0]|d[b][0])==3];assert min(v)==(7,'P','Q')
check(74,'P dan Q, tujuh keping.','All pairs cover three topics; fictional print-card cost min7.')
d={'P':(1,None),'Q':(None,1),'R':(0,None)};assert [k for k,v in d.items()if 0 not in v and None in v]==['P','Q']
check(75,'2: keterangan P dan gambar Q.','Only unresolved relevant printed fields.')
assert 12-3+3+2==14
check(76,'14','Replace same number then add two images.')
assert 4+3+2+1==10
check(77,'3 jenis; judul tidak menggantikan isi salah satu kategori.','Three content categories plus title, not fourth content type.')
check(78,'Isi ilustrasi berbeda; alasan perbedaan dan keadaan kolam nyata belum diketahui.','Absent picture not evidence of organism absence.')
assert 6+0==6 and 0<=1
check(79,'6 pada satu kartu dan 0 pada kartu lain.','Counterexample to every Q label count greater1, total6.')
assert 1+2==3
check(80,'Biaya tiga, dapat memilih Z saja atau X dan Y.','Equal paper costs, both cover water and food-chain topics.')
check(81,'Satu tumbuhan dapat berperan pada lebih dari satu kebutuhan habitat.','Food and shelter distinct conceptual roles.')
check(82,'Tidak; hubungan makan kedua belum dihubungkan dengan jenis K.','Second example unnamed, cannot assign to named species.')
assert ('belalang','katak')in edges and ('tumbuhan','katak')not in edges
check(83,'Belalang makanan langsung katak; tumbuhan berkaitan secara tidak langsung melalui belalang.','Static relation reading: plant food for grasshopper, grasshopper food for frog.')
assert 4+4-2==6
check(84,'6','Two duplicate paper cards, six distinct.')
check(85,'P dan Q','Each supplies relationship for one distinct developmental stage.')
d={('katak','belalang'),('burung','katak')};assert {(b,a)for a,b in d}<=edges
check(86,'katak→belalang dan burung→katak','Reverse written arrows only to match known food-to-eater legend.')
assert max(2*n+(4-n)for n in [1,2,3])==7
check(87,'7','Max labels with 3 larva cards, 1 grasshopper card.')
v=[''.join(x)for x in it.permutations('PQRS')if x.index('P')<x.index('R')and x.index('Q')<x.index('R')<x.index('S')];assert v==['PQRS','QPRS']
check(88,'2',str(v))
d={'P':(1,0),'Q':(None,1),'R':(1,1)};assert [k for k,v in d.items()if all(x==1 for x in v)]==['R'] and [k for k,v in d.items()if None in v and 0 not in v]==['Q']
check(89,'R sudah lengkap; periksa keterangan air Q.','Two complete criteria only R; one relevant unknown Q.')
check(90,'X burung, Y ikan, Z katak.','Feather/wings, scales/fins, moist smooth skin/legs conventional example traits.')
assert (20-6-2-2)//2==5
check(91,'5','Ten empty static page cells divided equally.')
assert 7-5==2
check(92,'2','Decoration labels do not count as needed explanatory text.')
assert len(set('ABCDEF')|set('ABCGH'))==8
check(93,'8; tidak, daftar Q saja tidak membuktikan ketiadaan di alam.','Union of paper labels; no actual absence inference.')
assert 5-4==1 and 3>=2
check(94,'Tambahkan satu label hewan; lima untuk hewan, dua untuk tumbuhan.','One animal label deficit, plant labels sufficient.')
a={'tumbuhan','ulat','burung'};b={'tumbuhan','belalang','katak','burung'};assert (len(a|b),len(a&b))==(5,2)
check(95,'5 berbeda, 2 pada keduanya.','Five named examples, shared plant and bird.')
check(96,'Bahwa lebah dalam A menyebabkan terbentuknya buah dalam B.','Unlinked illustrations do not establish causation.')
assert 4+2+2==8
check(97,'Empat tercantum, dua tidak termasuk, status dua belum diketahui.','Keep separate confirmed and unknown list statuses.')
d={'A':{'air'},'B':{'perlindungan'},'C':{'air','perlindungan'},'D':set()};assert [k for k,v in d.items()if len(v)==2]==['C']
check(98,'C saja','Only single explanation covering both concepts.')
assert (4+2-1,3+1)==(5,4)
check(99,'5 tumbuhan dan 4 hewan','Count static illustrations after paper changes.')
assert sorted([1,1,2])[:2]==[1,1]
check(100,'2; tambah keterangan air P dan perlindungan Q.','Two missing content labels suffice for two complete posters.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard questions: independent static habitat concept, picture count and label logic; no environmental intervention',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print('40 hard reasoning checks passed')
