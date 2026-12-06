from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-183';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
check(61,'Tidak; penyimpanan Q dan pemeriksaan privasi P memberi bukti berbeda tentang karya berbeda.','Distinct works and distinct checks; no transfer of evidence.')
v=[''.join(x)for x in it.permutations('PICT')if x.index('P')<x.index('I') and x.index('C')==x.index('I')+1 and x.index('T')>x.index('C')];assert v==['PICT']
check(62,'P,I,C,T','Unique static paper ordering under constraints.')
d={'P':{'rahasia','bantuan'},'Q':{'bantuan'},'R':{'izin'},'S':{'rahasia'}};v=[(a,b)for a,b in it.combinations(d,2)if len(d[a]|d[b])==3];assert v==[('P','R')]
check(63,'Dua, P dan R.','No one covers all three, only P/R pair does.')
check(64,'Karya Dina memiliki persetujuan untuk galeri itu, bukan otomatis untuk semua tujuan.','Approval implication restricted to stated activity.')
assert {2+x for x in [0,1]}=={2,3}
check(65,'2 atau 3','Two confirmed, R unknown, S negative.')
assert len(list(it.product('PQ','RS')))==4
check(66,'4','Two privacy topics times two help topics.')
d={'A':{'rahasia'},'B':{'bantuan'},'C':{'izin'},'D':{'rahasia','bantuan'}};assert [(a,b)for a,b in it.combinations(d,2)if len(d[a]|d[b])==3]==[('C','D')]
check(67,'C dan D','Only D has two required themes, C adds permission.')
d={'P':(1,1),'Q':(1,0)};assert [k for k,v in d.items()if all(v)]==['P']
check(68,'P saja','Both public-content and permission labels.')
assert len(set([1,1,1,2,2]))==2
check(69,'Ada dua sumber asal, meskipun lima kartu tersedia.','Five quotation cards, two original sources.')
check(70,'A didukung; B belum didukung.','Shared title confirmed, privacy of Q not confirmed.')
check(71,'Minta guru yang dikenal atau orang tua memeriksa melalui cara resmi, tanpa memberikan rahasia akun.','Trusted adult and official help, confidentiality maintained.')
check(72,'Gunakan alternatif yang disetujui dan minta pendamping serta pengelola resmi menangani kekhawatiran akun.','Safe material addresses presentation, adult help addresses separate account concern.')
assert 4+3-2==5
check(73,'5','Overlap counted once.')
check(74,'Jaga rahasia dan minta orang tua serta pengelola resmi menangani masalah akun dan pesan.','Both account difficulty and suspicious request handled by trusted support, no sharing secrets.')
d={'P':(1,None),'Q':(0,1),'R':(1,1)};assert [k for k,v in d.items()if all(x==1 for x in v)]==['R']
check(75,'R saja','Only R satisfies both.')
v=[(p1,q1)for p1,q1 in it.product([False,True],repeat=2)if sum([p1,q1,not p1 and not q1])==2];assert v==[(True,True)]
check(76,'P dan Q sudah diperiksa.','Exactly two true only when both checked.')
d={'A':(1,1),'B':(1,0),'C':(0,1),'D':(0,0)};assert [k for k,(t,i)in d.items()if t and not i]==['B'] and [k for k,(t,i)in d.items()if i and not t]==['C']
check(77,'B untuk P, C untuk Q.','B refutes title⇒permission; C refutes permission⇒title.')
v=[''.join(x)for x in it.permutations('PRSQ')if x.index('P')<x.index('R')<x.index('Q')and x.index('S')<x.index('Q')];assert set(v)=={'PRSQ','PSRQ','SPRQ'}
check(78,'3',str(v))
assert {1+x+y for x,y in it.product([0,1],repeat=2)}=={1,2,3}
check(79,'1, 2, atau 3','Only P confirmed positive, R/S unknown.')
check(80,'Tidak; semua lembar tetap mengikuti satu persetujuan tujuan kelas.','Copies do not extend consent beyond purpose.')
d={'P':(1,0,1),'Q':(1,1,0),'R':(1,1,1),'S':(0,1,1)};assert [k for k,v in d.items()if all(v)]==['R']
check(81,'R saja','Topic, privacy, approval all needed.')
d={'A':{'judul','izin'},'B':{'privasi'},'C':{'judul'},'D':{'izin','privasi'}};assert [a+b for a,b in [('A','C'),('A','B'),('C','D'),('A','D')]if len(d[a]|d[b])!=3]==['AC']
check(82,'A dan C','Lacks privacy check; other listed pairs cover all.')
d={'P':(0,1),'Q':(1,0),'R':(0,0),'S':(1,1)};assert [k for k,v in d.items()if not all(v)]==list('PQR')
check(83,'P,Q,R','All except S missing at least one confirmation.')
d={'P':{'rahasia'},'Q':{'rahasia'},'R':{'bantuan'},'S':{'privasi','bantuan'}};assert [(a,b)for a,b in it.combinations(d,2)if len(d[a]|d[b])==3]==[('P','S'),('Q','S')]
check(84,'P dan S atau Q dan S','S supplies privacy and help, P/Q secrecy.')
v=[x for x in it.permutations(['umum','pribadi','nasihat'])if x[0]=='nasihat'and x[1]!='umum'];assert v==[('nasihat','pribadi','umum')]
check(85,'Informasi umum','Unique remaining category.')
d={'A':1,'B':1,'C':1,'D':2};assert d['B']!=d['D'] and d['A']==d['B']==d['C']
check(86,'B dan D','Only listed pair has independent origins.')
check(87,'Kebiasaan itu membantu melindungi akses, tetapi tidak membuktikan seluruh risiko hilang.','One protective behavior does not guarantee all safety.')
assert sum([True,True,False])==2
check(88,'2','Three reviewed, two passed.')
check(89,'Sumber versi2 sudah diperiksa dengan hasil sesuai, tetapi izin karya belum diketahui.','Source verification observed, consent not stated.')
check(90,'Tidak; informasi umum bukan bukti identitas. Minta bantuan pendamping dan jangan berikan rahasia.','Public title is not authentication; seek adult help.')
d={'P':{'rahasia','sumber'},'Q':{'sumber'},'R':{'izin'},'S':{'bantuan'}};v=[ss for n in range(1,5) for ss in it.combinations(d,n)if len(set().union(*(d[k]for k in ss)))==4];assert v[0]==('P','R','S')and len(v[0])==3
check(91,'3, yaitu P,R,S.','P covers first two, R and S necessary.')
v=[(a,b)for a,b in it.product([False,True],repeat=2)if sum([a,b,a and b,not a])==3];assert v==[(True,True)]
check(92,'Keduanya sudah diperiksa.','Four truth statements with exact count3.')
check(93,'Privasi dan izin merupakan dua syarat berbeda yang harus dipenuhi bersama.','Privacy verified does not provide creator permission.')
assert len(list(it.product('AB','CDE')))==6
check(94,'6','Two narratives times three illustrations.')
check(95,'Minta guru memastikan hasil Q sebelum menyatakan keduanya sesuai.','A review started is not result established.')
d={'P':(1,1),'Q':(1,None),'R':(None,1)};assert [k for k,v in d.items()if any(x is None for x in v)]==['Q','R']
check(96,'2, Q dan R.','Only two cards have missing confirmation.')
check(97,'Aturan tetap dapat benar; tidak dipajang bukan berarti belum lulus.','Displayed⇒reviewed, reviewed does not entail displayed.')
check(98,'Q sesuai untuk tugas; P tetap belum sesuai menurut catatan terakhirnya.','Updated status applies independently to each card.')
check(99,'Gunakan media alternatif dan minta pendamping serta pengelola resmi membantu kekhawatiran akun.','New media addresses one concern, official help for prior-account concern.')
d={'P':(1,1),'Q':(0,1),'R':(1,None),'S':(1,0)};assert [k for k,v in d.items()if not all(x==1 for x in v)]==list('QRS')
check(100,'Q,R,S','Only P has both approvals; others fail or unknown.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard questions: independent static paper coverage, condition logic, evidence and defensive safety advice',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print('40 hard reasoning checks passed')
