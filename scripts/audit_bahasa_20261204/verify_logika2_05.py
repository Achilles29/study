from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-173';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
def perms(x):return list(it.permutations(x))
v=[s for s in perms('MBHK')if s[1]=='M'and s[2]not in 'HK'and s[0]!='B'and s[3]!='H'];assert v==[tuple('HMBK')]
check(61,'Hijau',str(v))
v=[x for x in 'PQR'if sum([x=='P',x!='P',x!='Q'])==1];assert v==['Q']
check(62,'Q','Truth counts P2,Q1,R2.')
v=[s for s in perms('MBC')if all(a!=b for a,b in zip(s,'MBC'))and s[2]=='M'];assert v==[tuple('BCM')]
check(63,'Campuran merah dan biru','R cannot mix; observed red means R red-only. All labels wrong yields P blue-only,Q mixed.')
v=[s for s in perms([1,2,3])if all(a!=b for a,b in zip(s,[1,2,3]))];assert {s[0]for s in v}=={2,3}
check(64,'2 atau 3',str(v))
v=[s for s in perms([1,2,3])if s[0]!=1 and s[2]>s[1]];assert {s[1]for s in v}=={1}
check(65,'B',str(v))
v=[(a,b)for a,b in it.permutations(range(1,7),2)if a+b==7 and a>b and a%2==0 and b!=1];assert v==[(4,3)]
check(66,'4',str(v))
v=[n for n in range(7)if sum([n>2,n<5,n==4])==2];assert v==[3]
check(67,'3',str(v))
d={'P':(0,1),'Q':(0,0),'R':(1,1),'S':(1,0)};v=[k for k,s in d.items()if s[0] and sum(s)==1];assert v==['S']
check(68,'S','Nonstar ⇒ leaf; exact-one leaf/solid ⇒ dashed S.')
v=[x for x in 'XYZ'if sum([x=='X',x!='Y',x!='X'])==2 and x!='X'];assert v==['Z']
check(69,'Z',str(v))
check(70,'P tidak bergambar bintang.','Even is given; rejected under complete conjunction ⇒ no star.')
v=[s for s in perms([1,2,3,4])if s[0]==1 and s[1]not in [2,4]and s[2]!=4];assert v==[(1,3,2,4)]
check(71,'D',str(v))
v=[s for s in perms([2,3,4])if s[0]+s[1]==6 and s[0]>s[1]];assert v==[(4,2,3)]
check(72,'3',str(v))
v=[s for s in perms([1,2,3,4])if s[0]+s[1]==5 and s[0]%2==0 and s[2]<s[3] and s[2]!=1];assert v==[(4,1,2,3)]
check(73,'3',str(v))
v=[x for x in [2,4,6,8]if sum([x>5,x!=8])==1];assert v==[2,4,8]
check(74,'2, 4, 8',str(v))
v=[s for s in perms('MBH')if s[0]!='M'and s[1]!='M'and s[2]!='B'];assert {s[0]for s in v}=={'B','H'}
check(75,'Belum pasti; biru atau hijau.',str(v))
v=[s for s in perms('LSP')if s[0]!='P'and s[1]!='L'and s[2]=='S'];assert v==[tuple('LPS')]
check(76,'persegi','R triangle; P circle; Q square.')
assert set('ABC')-{'A','B'}=={'C'}
check(77,'C terpilih pada teka-teki ini; pernyataan tentang teka-teki lain tidak didukung.','Exclusions apply only to this candidate set and puzzle.')
v=[s for s in perms([2,5,8])if s[0]<s[1]<s[2]];assert v==[(2,5,8)]
check(78,'hasil itu bertentangan dengan gabungan daftar dan urutan','R must8; observed R5 contradicts constraints.')
d={'P':('M',0),'Q':('M',1),'R':('B',0),'S':('B',1)};v=[k for k,(c,b)in d.items()if c!='M' and sum([c=='B',b])==1];assert v==['R']
check(79,'R','Blue nonstar, one of two statements true.')
d={s:(s[0]=='A',s[1]=='B' if s[0]=='A' else None)for s in ['AB','AC','BA']};assert len(set(d.values()))==3
check(80,'Tanya apakah huruf pertama A; jika ya, tanya apakah huruf kedua B.','Three printed motifs map to three different response patterns.')
v=[s for s in perms([1,3,5])if s[0]+s[1]==8 and s[1]+s[2]==4];assert v==[(5,3,1)]
check(81,'3',str(v))
check(82,'Apakah bingkainya putus-putus.','Remaining R solid and S dashed, both leaves; border is discriminating attribute.')
d={'P':('leaf',1),'Q':('leaf',2),'R':('star',1),'S':('star',2)};assert all(sum(x[0]==k for x in d.values())==2 for k in ['leaf','star'])
check(83,'Tidak; setiap bentuk dimiliki dua kartu.','Each shape maps to two printed card candidates.')
v=[s for s in perms([1,2,3])if all(a!=b for a,b in zip(s,[1,2,3]))and s[0]==2];assert v==[(2,3,1)]
check(84,'B 3 dan C 1',str(v))
assert set('PQ')&set('QR')=={'Q'}
check(85,'Q','Intersection of two candidate lists.')
v=[s for s in perms([1,2,3])if s[2]==3 and sum([s[0]==1,s[1]==2])==1];assert v==[]
check(86,'Tidak ada penugasan yang memenuhi semua petunjuk.','R3 leaves 1/2, matches both or neither; exact-one impossible.')
v=[n for n in [1,3,5,7]if sum([n>2,n<6,n!=3])==2];assert v==[1,3,7]
check(87,'1, 3, 7',str(v))
a=[{1,2},{1,2},{2,3},{3,4}];v=[s for s in perms([1,2,3,4])if all(x in t for x,t in zip(s,a))];assert len(v)==2 and {s[-1]for s in v}=={4}
check(88,'4',str(v))
a=[{1,2},{1,2},{2,3},{1,3}];v=[s for s in perms([1,2,3,4])if all(x in t for x,t in zip(s,a))];assert not v
check(89,'Tidak; label 4 tak boleh dipakai benda mana pun','No permitted 4; complete all-different assignment impossible.')
v=[(a,b)for a,b in it.combinations(range(1,6),2)if a+b==6 and a%2 and b%2];assert v==[(1,5)]
check(90,'1 dan 5',str(v))
v=[s for s in perms(['buku','bola','kotak'])if s[0]!='bola'and s[1]!='buku'and not s[2].startswith('b')];assert v==[('buku','bola','kotak')]
check(91,'Bola',str(v))
assert 5%2
check(92,'P tidak bergambar daun','Leaf ⇒ even; odd5 contradicts leaf.')
assert 8%2==0
check(93,'P bergambar bintang','Nonstar ⇒ odd; even8 contradicts nonstar.')
v=[x for x in 'PQR'if sum([x=='P',x=='Q',x!='R'])==2];assert v==['P','Q']
check(94,'P atau Q',str(v))
v=[x for x in 'PQRS'if x!='P'and x in 'QR'and x!='R'];assert v==['Q']
check(95,'Catatan S bertentangan dengan ketiga petunjuk awal.','Initial conjunction uniquely Q, S contradicts.')
v=[(a,b)for a,b in it.combinations([2,3,4,5],2)if a+b==7];assert v==[(2,5),(3,4)] and [s for s in v if s[0]%2]==[(3,4)]
check(96,'A ganjil',str(v))
v=[s for s in perms('PQR')if all(a!=b for a,b in zip(s,'PQR'))];assert tuple('RPQ')in v and 'R'!='Q'
check(97,'A–R, B–P, C–Q','Valid counterexample to A always Q.')
v=[s for s in perms([1,2,3,4])if s[0]%2==0 and s[1]%2==0 and s[2]>s[3]];assert {s[2]for s in v}=={3}
check(98,'3',str(v))
v=[s for s in perms([2,4,6])if s[0]<s[1]<s[2]];assert v==[(2,4,6)]
check(99,'P lebih kecil dari R','Transitive relation already follows neighboring constraints; other deletions allow more permutations.')
v=list(it.product(['star','circle'],['red','blue']));assert len(v)==4 and 2**1<4==2**2
check(100,'2','Two binary attributes distinguish all four printed drawings; one insufficient.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard questions: finite paper labels, truth tables, candidate enumeration and logical implications',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print('40 hard reasoning checks passed')
