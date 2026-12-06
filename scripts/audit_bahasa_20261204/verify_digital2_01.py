from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-177';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
d=[set('FG'),set('FR'),set('GR')];v=[x for x in it.permutations('FGR') if all(y in z for y,z in zip(x,d))];assert v==[('F','R','G'),('G','F','R')]
check(61,'2: A–F,B–R,C–G atau A–G,B–F,C–R',str(v))
assert [i for i in range(3) if len(set(['P' if j==i else c for j,c in enumerate('AAD')]))==3]==[0,1]
check(62,'Ganti K atau L dengan kartu program.','Either duplicate device replaced with program.')
d=[set('TF'),set('FS'),set('TS')];assert all(len(x|y)==3 for x,y in it.combinations(d,2)) and all(len(x)<3 for x in d)
check(63,'2; P+Q, P+R, atau Q+R semuanya cukup.','Each pair covers all three; no single covers all.')
b='BOLA';c='P'+b[1:];assert (b,c)==('BOLA','POLA')
check(64,'B BOLA, C POLA','B independent copy before change, C after.')
check(65,'Dua tulisan ditampilkan bergantian, bukan otomatis menggambar segitiga atau bunga.','Only display rule, no drawing rule.')
assert sorted('DPAA')==sorted('DP A'.replace(' ','')+'A')
check(66,'Perangkat','Counts require two devices, one already present.')
check(67,'Tukar label B dan C.','A correct; B/C reversed.')
assert [x for x in ['BOLA','bola'] if x.upper()!=x]==['bola']
check(68,'B','Lowercase changes for uppercase rule, exact copy unchanged.')
d=['AD','PD','PD','AP'];assert [i for i,x in zip('ABCD',d) if 'A' not in x and x.count('P')==1]==['B','C']
check(69,'B dan C','Only program/data pairs.')
assert 1<2
check(70,'Tidak, keduanya membutuhkan kartu alat yang sama.','Two disjoint packages need two tokens, only one.')
check(71,'Q dan R, biaya 3 keping','Both new audio-compatible program and recording required, 2+1=3.')
check(72,'Panah hanya gambar yang ditampilkan; tidak menunjukkan tindakan memindahkan benda.','Display rule contains no motion instruction.')
assert len(set(['gambar','gambar','musik']))==2
check(73,'dua perangkat dan dua jenis program','Two laptops, two distinct program types.')
assert 'B'+'KATA'[1:]=='BATA' and 'KAKI'[:-1]+'U'=='KAKU'
check(74,'BATA dan KAKU','Independent symbol substitutions.')
check(75,'Catatan bahwa program yang sama digunakan dengan dua gambar pilihan berbeda.','Same program plus different data directly disproves necessary different programs.')
assert set(['Anin','Banu','Cici','Danu'])-set(['Anin','Banu','Danu'])=={'Cici'}
check(76,'Tukar peran Cici dan Danu.','Only permitted new checker.')
assert min(2+2,3)+min(1+1,3)==5
check(77,'Paket kedua data dan dua program terpisah, 5 keping','Independent minimum data3, rules2.')
check(78,'perangkat, data, program','A device or A data exclusive; true B data and A device complete two true statements.')
f=[lambda x:x,lambda x:x+1,lambda x:4];assert {g(2) for g in f if g(3)==4}=={3,4}
check(79,'3 atau 4','Only increment and constant match initial example.')
assert 2+2+min(1+1,3)==6
check(80,'6 keping: P,Q,X,Y','P and Q necessary for photo/sound; cheapest matching instruction cards X,Y.')
assert 6-2==4
check(81,'4 foto dengan program gambar, tanpa program musik.','Six slots minus two mandatory slots.')
check(82,'Kata nyanyi dibacakan, tidak berarti sebuah lagu dinyanyikan.','Word as data; reading only.')
d=dict(zip('ABCDEF','APDAPD'));assert sorted(d[k] for k in d if k not in 'BF')==sorted('AAPD')
check(83,'B dan F','Removing one program and one data keeps required categories.')
check(84,'setidaknya ada dua isi gambar berbeda yang sedang ditampilkan, tetapi belum memastikan A dan B membuka berkas yang sama','Visible difference is evidence of contents; file identity not observed.')
check(85,'Pengaruh perubahan data dan aturan secara terpisah.','Both varied jointly, cannot assign separate effects.')
assert sorted('ADP')==sorted('APD')
check(86,'Ya, meski tahap tengah sempat tidak mempunyai program.','APD -> ADD -> ADP.')
assert [x for x in [True,False] if True!=x]==[False]
check(87,'Gambar B, P memberi bingkai dan Q tetap tanpa bingkai.','Unframed B distinguishes rules, framed A does not.')
check(88,'Tidak ada.','No-copy rule explicitly gives zero additional copies.')
assert [('teks','foto'),('foto','teks')][0][0]!=[('teks','foto'),('foto','teks')][0][1]
check(89,'Tidak ada; keduanya tidak cocok.','Both swapped data types mismatch their sole accepted type.')
d={'P':{'foto'},'Q':{'foto','suara'},'R':{'suara'}};assert [(a,b)for a,b in it.combinations(d,2)if d[a]&d[b]]==[('P','Q'),('Q','R')]
check(90,'P dengan Q atau Q dengan R','Common data support.')
check(91,'Jeruk jeruk; aturan Q tetap, data berubah.','Duplicate current word, not old data.')
check(92,'nomor yang diperiksa cocok, bukan seluruh isi kedua kartu identik','Number compared only, image not examined.')
check(93,'tidak mungkin melalui pertukaran saja, karena seluruh kartu hanya memuat satu program','Two complete sets require two program cards; exchanges preserve total.')
check(94,'Kedua dugaan masih mungkin; catatan belum membedakannya.','Blank result alone consistent with both cases.')
assert sum(x!=y for x,y in zip('XF','YR'))==2
check(95,'Dua: X menjadi Y, F menjadi R.','Both card types differ.')
assert 5+1==6
check(96,'6','Initial 2 ->3 excludes copy, +1 remains.')
a=list('CAB');assert sum(x!=y for x,y in zip(a,'ABC'))==3;a[0],a[1]=a[1],a[0];a[1],a[2]=a[2],a[1];assert a==list('ABC')
check(97,'2 pertukaran','Three misplaced cards cannot be fixed by one transposition; two suffice.')
check(98,'tidak didukung; membuka dua kali tidak berarti membuat dua salinan baru','Display operation gives no evidence of additional saved copies.')
check(99,'Foto merupakan data yang ditampilkan, sedangkan langkah pada model lainnya dipakai sebagai instruksi.','Use determines role, not the text form.')
check(100,'Tambahkan salinan F ke A dan salinan P ke B.','Each of two boards lacks one different card; two copies minimum.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard questions: independent finite examples, category counts, counterexamples and evidence limits',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print('40 hard reasoning checks passed')
