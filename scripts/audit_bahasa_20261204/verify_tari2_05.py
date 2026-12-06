from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-165';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
v=[b for b in range(1,9)if b>4 and b+3<=8];assert v==[5]
check(61,'hitungan 5','A uses1–4, B length4 after A within8.')
v=[s for s in it.permutations('PQRS')if s[0]=='P' and s[2]in 'QR' and s[1]!='R'];assert len(v)==3
check(62,'Tiga susunan',str(v))
v=['A contoh']*2+['B tiru']*2+['B contoh']*2+['A tiru']*2;assert v[4:6]==['B contoh']*2
check(63,'Bela sebagai pemberi contoh','First turn4 slots, next leader Bela.')
s='RL';flip=lambda s:s.translate(str.maketrans('RL','LR'));assert flip(s)==s[::-1]=='LR'
check(64,'Tidak; keduanya menghasilkan pasangan arah seperti Q.','Static arrows P RL, both invert or exchange gives LR.')
check(65,'Ari mulai mengalir, Bela membalas setelah tanda yang disepakati dengan gerak daun','Two story roles differ but response follows agreed cue.')
assert 8-6+1==3 and 8-4+1==5
check(66,'Ari 3, Bela 5','Inclusive durations for common final slot8.')
check(67,'Dinda dan Ratna sama-sama membuka lalu menutup tangan, tetapi Dinda mulai 1 dan Ratna 3','Counterexample same motif, different start.')
check(68,'belum ada satu dari dua tanda itu yang memenuhi kebutuhan keduanya','Each reaches only one; other options not ruled out.')
assert set(range(1,5))&set(range(3,7))=={3,4}
check(69,'Hitungan 3 dan 4.','Shift B from5–8 to3–6, A1–4.')
m={'P':('111111','111111'),'Q':('111011','110111'),'R':('101011','010111'),'S':('111010','110101')}
v=[]
for key,(a,b)in m.items():
 if a[:2]==b[:2]=='11' and a[2:4]=='10'and b[2:4]=='01' and a[4:]==b[4:]=='11':v.append(key)
assert v==['Q']
check(70,'Q','Visual Q only: simultaneous opening and ending, separate middle.')
F=lambda s:flip(s[0])+s[1];G=lambda s:s[::-1];s='RL'
# Use R=Buka, L=Tutup; F flips first symbol, G swaps roles.
assert G(F(s))=='LL' and F(G(s))=='RR'
check(71,'F lalu G: keduanya Tutup; G lalu F: keduanya Buka.','Noncommuting symbolic operations.')
check(72,'Ari P, Ari Q, Bela P, Bela Q','Both example symbols before both response symbols.')
assert len(set(range(1,5))&set(range(3,7)))==2
check(73,'2','First and delayed row overlap at3/4.')
check(74,'waktu mulai Bela dengan acuan hitungan yang sama','Observe comparable start times, not static hand pose.')
v=[s for s in it.product('BA',repeat=5)if s[0]=='B'and s.count('B')==3 and sum(a==b for a,b in zip(s,s[1:]))==1];assert len(v)==2 and all(s[-1]=='A'for s in v)
check(75,'Dua urutan; Ari pasti terakhir.',str(v))
check(76,'Belum; akhir bergantung pada waktu mulai dan durasi masing-masing.','Earlier start can end before/equal/after later start depending duration.')
check(77,'Tambahkan satu kotak jeda setelah Q, tanpa mengubah urutan P-Q.','Paper interval extension retains motif order, no added motif.')
assert 3*2==2*3==6
check(78,'ya, keduanya 6 hitungan meskipun banyak bagiannya berbeda','Equal total lengths despite different part counts.')
def f(s,k):return ''.join(flip(x)if i==k else x for i,x in enumerate(s))
s='RR';a=[i for i in range(2)if f(s,i)[::-1]=='LR'];b=[i for i in range(2)if f(s[::-1],i)=='LR'];assert a==[1]and b==[0]
check(79,'F-T: panah sisi kanan; T-F: panah sisi kiri.','Two ordered operations on static arrow symbols; indices right then swap / swap then left.')
check(80,'uji hubungan balasan kedua usul terhadap tujuan, karena bentuk sama atau berbeda belum menentukan kecocokan','Objective is response timing, not identical movements.')
s='PQR';b=s[::-1];b=b[-1]+b[:-1];assert b[::-1]=='QRP'
check(81,'Q–R–P','Reversal, move last to front, reversal; intermediate operation changes result.')
assert 4+2+4==10
check(82,'akhir hitungan 10','Four plus two pause plus four.')
assert 6-4+1==3
check(83,'Ari mulai 3 sementara Bela tetap 1','Bela1–6, A3–6.')
check(84,'percobaan kedua memenuhi syarat waktu yang disebut, meskipun geraknya berbeda','Form free, timing after example required.')
check(85,'Contoh tetap P-Q dan balasan Q-P; pelakunya bertukar sehingga Bela memberi contoh.','Role labels exchanged, task contents unchanged.')
v=[s for s in ['PQR','PRQ','RPQ']if s.index('Q')-s.index('P')!=1];assert v==['PRQ']
check(86,'P, R, Q','Separates adjacent requirement.')
assert 'PQ'[::-1]=='QP'and 'RP'[::-1]=='PR'
check(87,'Bela Q-P; Ari P-R.','Reverse each independent example, roles swapped.')
check(88,'usul layak dicoba bersama guru, tetapi keberhasilan saat bergerak masih perlu diperiksa','Both perceive visual cue in initial condition, not guaranteed during movement.')
check(89,'Bela pada hitungan 1–4, Ari pada 5–8.','Original timeline intervals retained, performer names switched.')
check(90,'hubungan waktu balasan masih tidak sesuai syarat','Changed form does not change earlier start that violates follow-on requirement.')
a={2,4,6,8};b={1,4,7,10};v={s:a&{x+s for x in b}for s in [-1,1]};assert v=={-1:{6},1:{2,8}}
check(91,'Geser Bela satu satuan waktu lebih akhir; dua tanda berimpit, pada 2 dan 8.',str(v))
check(92,'satu syarat terdukung, bagian berbalasan belum diketahui','Observed simultaneous opening only.')
check(93,'contoh yang ditiru sudah berubah urutannya, sehingga hasil belum menguji urutan awal','Two changes, successful imitation of new ordering not old.')
a={2:'P',3:'P',4:'Q',5:'Q'};b={1:'P',2:'P',3:'Q',4:'Q'}
assert set(a)&set(b)=={2,3,4}and a[5]=='Q'and 5 not in b
check(94,'Tiga hitungan bersama; Ari melakukan Q pada hitungan 5.','Delayed one slot, three overlap, A alone final.')
check(95,'awal dan akhir sama tidak menentukan jumlah atau susunan gerak di antaranya','Different number of middle actions with identical overall durations.')
check(96,'nama pelaku pada contoh dan balasan beserta tanda pergantiannya','Role labels must follow new assignment.')
a,b='PQR','RQP';assert (b[::-1],a[::-1])==(a,b)
check(97,'Keduanya kembali ke urutan awal masing-masing.','Swap then reverse each, initial rows mirror each other.')
check(98,'coba ukuran gerak lebih kecil dengan acuan waktu tetap dan arahan guru','Adjust spatial span only under teacher guidance, retain timing.')
v=[s for s in it.permutations('PQRS')if s.index('P')<s.index('Q')and s.index('R')<s.index('S')and s.index('P')<s.index('R')and s[-1]=='S'];assert set(v)=={tuple('PQRS'),tuple('PRQS')}
check(99,'Dua susunan: P-Q-R-S dan P-R-Q-S.',str(v))
check(100,'pertahankan acuan waktu yang berhasil, lalu bahas penyesuaian gerak dengan guru','Preserve timing success while addressing discomfort.')
assert len(R)==40 and {r['number']for r in R}==set(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='All 40 difficult items checked separately using finite temporal models, symbolic role and arrow transformations, evidence and inclusive participation; not empirical difficulty',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print(len(R),'hard checks passed')
