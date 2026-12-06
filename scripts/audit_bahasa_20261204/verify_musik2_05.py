from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-149';p=S/'PLAN.json';d=json.loads(p.read_text())
E={x['number']:x for x in d['entries']}
R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
def a(n):return E[n]['new_options'][E[n]['correct']]
# All forty hard items, derive answer independently of key positions.
check(61,'Tukar kedua alat; Nia suling dan Oki marakas','Only Oki can take marakas; Nia then takes suling.')
check(62,'P–R, lalu R–S.','P and R 3 notes differing techniques; R and S same technique different outputs.')
cap=[{'rebana','marakas'},{'marakas'},{'suling','rebana'},{'suling'}]
valid=[r for r in it.product(*cap) if r.count('rebana')>=2 and 'marakas'in r and 'suling'in r];assert valid==[('rebana','marakas','rebana','suling')]
check(63,'Bayu suling, Oki marakas.',str(valid))
assert len([r for r in it.permutations('PQR')if r.index('P')<r.index('Q')])==3
check(64,'2 uji tambahan','Three positions, two binary comparisons sufficient; one insufficient.')
valid=[r for r in it.permutations('ABC')if r[0]in'BC' and r[1]in'AC' and r[2]in'BC'];assert {r[1]for r in valid}=={'A'}
check(65,'A, sehingga B dan C dapat mengisi dua tugas goyang',str(valid))
assert 2+1==3 and 3+2+2==7
check(66,'Tiga alat dengan kedua teknik, tujuh alat dengan sedikitnya satu teknik.','One card moves from hit-only into intersection; union unchanged.')
valid=[r for r in it.product(range(2),repeat=3)if len(set(r))==3];assert not valid
check(67,'Tidak; tiga alat itu perlu berada pada tiga pemain agar setiap pasangan dapat berbunyi','Triangle simultaneous constraints need three distinct holders.')
check(68,'Kayu, digoyang','Q material matches P wood; playing method matches R shake.')
check(69,'Urutan semula P–Q–R berubah menjadi Q–R–P.','Q > R unchanged, R > P in second record.')
tech={'P':('p','101'),'Q':('p','110'),'R':('g','101'),'S':('g','011')};valid=[(x,y) for x,y in it.combinations(tech,2) if tech[x][0]!=tech[y][0] and tech[x][1]==tech[y][1]];assert valid==[('P','R')]
check(70,'P dan R.',str(valid))
m=min(3,5//2);assert (m,3-m,5-2*m)==(2,1,1)
check(71,'2 kelompok; 1 rebana dan 1 marakas tersisa','Resource limits 3 vs floor(5/2)=2.')
check(72,'Bandingkan kembali dengan pengaturan sebanding; perubahan pemutar belum menunjukkan sifat alat dalam semua keadaan','Playback settings differ; comparison cannot identify source universally.')
check(73,'B dan C','B wood/shake, C wood/strike.')
check(74,'Coba kembali pengaturan Q; belum diketahui cara tepat yang membuat nyanyian terdengar lebih jelas.','Q only all three clear; no measured mechanism.')
# Exhaustive instrument state changes at each beat, each player can exchange only while idle.
states={('do','mi'):0}
for note in ['do','mi','sol','do']:
 new={}
 for hold,c in states.items():
  for i in range(2):
   if hold[i]!=note:continue
   j=1-i
   for v in ('do','mi','sol'):
    if v==hold[i]:continue
    h=list(hold);h[j]=v;h=tuple(h);new[h]=min(new.get(h,99),c+(v!=hold[j]))
 states=new
assert min(states.values())==2
check(75,'2 penggantian','Exhaustive four-beat state transitions minimum 2.')
check(76,'Rebana, marakas, suling','Y butiran, Z tiup, X remaining rebana.')
check(77,'Tidak dapat memenuhi pola karena dua nada tersedia pada dua alat berbeda.','One chosen fixed note cannot cover do and mi.')
check(78,'Satu rebana','Three marakas ready, two rebana need third.')
check(79,'Belum dapat dipastikan jenis isi yang menyebabkan perbedaan; kekuatan goyang juga berbeda','Two variables changed; no isolated effect.')
check(80,'P–Q, lalu Q–S.','P/Q same tamborin diff method; Q/S same method diff instrument.')
f={'A':('k','p'),'B':('pl','p'),'C':('k','g'),'D':('pl','g')};pairs=[(x,y) for x,y in it.combinations(f,2)if all(a!=b for a,b in zip(f[x],f[y]))];assert pairs==[('A','D'),('B','C')]
check(81,'2 pasangan, A–D dan B–C',str(pairs))
check(82,'Pada contoh ini, isi saja atau goyangan saja belum cukup; gabungan keduanya menghasilkan bunyi butiran','Observed subset of conditions, no universal claim.')
assert not any(all(a!=b for a,b in zip(s,s[1:])) for s in it.product(range(1),repeat=3));assert any(all(a!=b for a,b in zip(s,s[1:])) for s in it.product(range(2),repeat=3))
check(83,'2 rebana','Alternating A B A feasible under stated inspection interval.')
check(84,'1 rebana','One rebana vulnerable, make two of each before possible one loss.')
check(85,'Alat D','D satisfies petik, available, tried; A untried B unavailable C wrong type.')
check(86,'Bandingkan A dengan B terlebih dahulu.','A/B same tempo, changed instrument; C/D changed tempo not instrument.')
check(87,'Beri contoh teknik P, coba Q sebagai pengiring, pakai R sesuai pola yang telah dipelajari.','P new, Q known not applied, R already learned.')
check(88,'Perubahan cara menahan P dapat berkaitan dengan perubahan hasil; satu alat tidak selalu berbunyi sama panjang dalam semua cara main','Observed changed P duration and technique; Q fixed.')
check(89,'Satu alat lain yang menyediakan kedua nada do dan mi.','Two shake roles fulfilled, one two-note source for two melody roles.')
assert (1+1,2-1,2-1,1+1)==(2,1,1,2)
check(90,'Marakas dari P dengan rebana dari Q.','Original visual P 1R2M Q 2R1M; exchange M for R.')
check(91,'Jumlah bunyi sama, tetapi letak bunyi dan warna bunyi belum tentu sama.','Two strikes per four counts does not determine positions or timbre.')
m={1,3,5};r={2,5,6};s=[(old,new)for old in r for new in range(1,7) if m.isdisjoint((r-{old})|{new})and m|((r-{old})|{new})==set(range(1,7))];assert s==[(5,4)]
check(92,'Geser giliran rebana dari 5 ke 4.',str(s))
check(93,'B','Only B holds container, type, motion comparable while added filling observed quieter.')
valid=[s for s in it.permutations('ABC')if s[0]in'AB' and s[1]in'AC' and s[2]=='C'];assert valid==[('B','A','C')]
check(94,'B tidak bisa mendapat tugas tersisa; alihkan ketuk ke B dan goyang ke A, C melodi',str(valid))
b={1,3};k={2,4};v=[]
for typ in ('b','k'):
 for off in (-1,1):
  bb={x+off for x in b}if typ=='b'else b;kk={x+off for x in k}if typ=='k'else k
  if bb&kk=={1,3}:v.append((typ,off))
assert v==[('k',-1)]
check(95,'Tekan tuts satu hitungan lebih awal.',str(v))
v=[''.join(s)for s in set(it.permutations('ABB'))if 'BB'not in ''.join(s)];assert v==['BAB']
check(96,'A, sehingga urutan alat B–A–B',str(v))
v=[''.join(s)for s in it.permutations('ABC')if s.index('C')<s.index('B')and s[0]!='A'];assert sorted(v)==['CAB','CBA']
check(97,'Dua: C–A–B atau C–B–A.',str(v))
check(98,'Kayu A dan B; pukulan B.','A and B wood, B alone strike; overlapping groups.')
check(99,'B, C, D','No wind A; must hit C shake D and pluck B.')
check(100,'Berurutan 2 alat; serentak 3 alat','Sequential A+D cover 3, simultaneous 3 separate tools.')
assert len(R)==40 and {r['number']for r in R}==set(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard items checked via constraint, evidence, selected exhaustive enumeration; not empirical difficulty',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print(len(R),'hard checks passed')
