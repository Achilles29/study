from pathlib import Path
import json,hashlib,itertools as it
from fractions import Fraction
S=Path(__file__).resolve().parent/'stage-152';p=S/'PLAN.json';d=json.loads(p.read_text());E={x['number']:x for x in d['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
check(61,'percobaan pertama, tetapi belum menjelaskan percobaan kedua','First start and end shifted; second start matches but end still earlier.')
v=[tuple('AB'[i] for i,(a,b)in enumerate(zip((1,0),end))if a and b)for end in [(1,0),(0,1)]];assert v==[('A',),()]
check(62,'A mungkin memenuhi, tetapi mungkin juga tidak ada yang memenuhi.',str(v))
check(63,'Pola semula dengan pengiring lebih pelan','Original pattern and changed volume isolate proposed change.')
check(64,'Oki; catatan sore Oki dan salinannya pada Raka.','Oki direct evening; Raka derivative, Nia morning distinct.')
v=[s for s in it.product([0,1],repeat=2) if not s[0] or s[1]]
assert (1,0)not in v and (0,1)in v
check(65,'Nia belum mulai tepat dan Oki diam pada 3; belum pasti semua yang diam pada 3 mulai tepat','Conditional start→rest, contrapositive for Nia, direct for Oki, inverse not established.')
check(66,'P dilatih pada ketukan 4; Q pada ketukan 2','P ending rest differs target clap, only one error each, Q remaining 2.')
v={'P':(4,2),'Q':(3,4),'R':(2,4)};assert [k for k,s in v.items()if all(x>=3 for x in s) and any(x>3 for x in s)]==['Q']
check(67,'Q saja',str(v))
check(68,'Asli mungkin sesuai jika yang dihapus diam, atau belum sesuai jika yang dihapus bunyi','Clip has zero rest, original may zero or one depending deleted count.')
v=[s for s in it.permutations('ABC')if s[2]=='C' and s[1]in'AC'];assert v==[('B','A','C')]
a='TDHT';b='THDT';assert [i+1 for i,(x,y)in enumerate(zip(a,b))if x!=y]==[2,3]
check(69,'ketukan 2 dan 3','Nia B, record A differs B at 2 and 3.')
check(70,'Belum; masing-masing tempat baru terbukti jelas untuk bagian berbeda','Separate places/segments not evidence of one place clear throughout.')
assert not any(a and b for a,b in [(1,0),(0,1)])
check(71,'Belum; belum ada satu percobaan yang memenuhi keduanya','Target conjunctive, separate trials insufficient.')
v={'1':(0,1),'2':(1,1),'3':(0,0)}
assert [k for k,(a,b)in v.items()if a!=b and (a,b).count(0)==1]==['1']
check(72,'Percobaan 1','Local predicted concealment P=drum medium,Q=shaker medium; scenario1 only differing.')
check(73,'Nia dan Oki.','Nia before Oki before Raka, first two need later end under Raka reference.')
v=[s for s in it.product([0,1],repeat=6)if all(s[:4])and sum(s[2:])==3];assert len(v)==2 and {s.index(0)+1 for s in v}=={5,6}
check(74,'Tepat lima ketukan benar; yang salah berada pada 5 atau 6',str(v))
check(75,'Latih hitungan 1–2–3, tetap diam pada 2 lalu masuk bersama pada 3','Keep count for rest2 and onset3, rather than deleting/moving rest.')
check(76,'Periksa ketukan 2, karena hanya laporan Nara yang masih mungkin benar','3 correct rules out statements only3 wrong and both wrong, exactly one true means only2 wrong.')
ranges={}
for a,b in [(4,2),(3,3),(2,4)]:
 s={len(set(x)&set(y))for x in it.combinations(range(6),a)for y in it.combinations(range(6),b)}
 ranges[str((a,b))]=sorted(s)
assert ranges=={'(4, 2)':[0,1,2],'(3, 3)':[0,1,2,3],'(2, 4)':[0,1,2]}
check(77,'Belum; perlu catatan awal dan akhir yang berpasangan pada setiap percobaan.',str(ranges))
v=[b for b in (0,1)if sum(a and z for a,z in [(1,1),(1,b),(0,1),(0,0)])==2];assert v==[1]
check(78,'Akhir B benar, sehingga A dan B memenuhi',str(v))
check(79,'Dugaan “selalu lebih tepat” tidak sesuai contoh; belum diketahui hasil pada semua pola.','Same pattern four target, medium3 correct, slow2, counterexample to universal.')
check(80,'Nara yang menyebut ketukan 3 perlu diperbaiki','Official A rest3, video clap3, B alternative not applicable.')
check(81,'Tukar posisi dan dengarkan pengulangan yang sama dengan pengaturan sebanding.','Change position while compare same performance/settings; causal explanation not predetermined.')
sets={'P':set('ABX'),'Q':set('BC'),'R':set('CD'),'S':set('DX')};v=[(a,b)for a,b in it.combinations(sets,2)if sets[a]|sets[b]==set('ABCDX')];assert v==[('P','R')]
check(82,'P dan R',str(v))
vals=[len(set(a)&set(b))for a in it.combinations(range(6),4)for b in it.combinations(range(6),5)];assert min(vals)==3
check(83,'Tiga percobaan','Enumerated minimum intersection 3; 4+5−6.')
check(84,'Awal sempat membaik pada 2, tetapi hasil itu belum bertahan pada 3','Corrected dates false,true,false.')
check(85,'P dan R','B order correct and entry not; P success order, R targeted entry.')
v=[k for k,s in {'A':(3,4),'B':(3,3)}.items()if any(tuple(x+dx for x in s)==(4,4)for dx in (-1,1))];assert v==['B']
check(86,'B saja, dengan menggeser satu ketukan ke kanan',str(v))
v=set(it.product(['dekat','jauh'],['diam','bercakap']))-{('dekat','bercakap'),('jauh','diam')}
assert v=={('dekat','diam'),('jauh','bercakap')}
check(87,'Dekat/diam serta jauh/bercakap',str(sorted(v)))
check(88,'Bandingkan Danu dengan Sita pada penampilan itu','Nia=Oki=Sita; link Danu same trial.')
check(89,'Catatan itu cocok untuk salinan potongan, belum tentu untuk penampilan asli','Edited copy removed rest, cannot infer original lacked it.')
assert ({1,2,3,4}-{1,4})&({1,2,3,4}-{2,4})=={3}
check(90,'Ketukan 2–3','Only error3, neighboring preceding beat2.')
for n,o,r in [(0,0,0),(0,0,1)]:assert sum([n==o,o==r,n!=r])==2
check(91,'Kedua keadaan mungkin memenuhi tepat dua laporan benar','Both equal P/Q correct; Nia=Oki≠Raka P/R correct.')
v=[]
for n in range(1,5):
 v=[''.join(s)for s in it.product('PQ',repeat=n)if s.count('P')>=2 and s.count('Q')>=1 and all(a!=b for a,b in zip(s,s[1:]))]
 if v:break
assert n==3 and v==['PQP']
check(92,'Tiga sesi: P–Q–P',str(v))
assert Fraction(1,4)==Fraction(2,8)
check(93,'A salah satu dari empat, B dua dari delapan; bagian salah dari jumlah ketukan sama, jadi klaim jauh lebih teliti belum didukung.','Same proportion of errors, not broad skill measurement.')
assert 4/4==1 and 6/3==2
check(94,'Tidak satu pun; jumlah dan lama satu ketukan sama-sama berbeda','4 beats at1 vs3 at2. Neither specified equality holds.')
check(95,'Saran Nia','First success before break; Nia after break; other events not necessarily after.')
v=[s for s in it.product([0,1],repeat=4)if sum(s)==1 and s[1]==0 and sum(s[:2])==1 and sum(s[1:3])==1];assert not v
check(96,'Catatan tidak dapat semuanya benar; Nara memaksa A salah dan Oki memaksa C salah','B correct, errors A and C contradict exactly one.')
v=[i+1 for i,(a,b)in enumerate(zip('T0TT','TT0T'))if a!=b and i!=2];assert v==[2]
check(97,'Ketukan kedua',str(v))
check(98,'Apakah kedua pemain masih selesai pada waktu yang sama.','Added time can affect end alignment; prior A not proof for B.')
v=[s for s in it.permutations(['pembuka','diam','akhir']) if s[0]=='diam'and s[1]in ['diam','akhir'] and s[2]in ['pembuka','akhir']];assert v==[('diam','akhir','pembuka')]
check(99,'Nia diam, Oki akhir, Raka pembuka.',str(v))
check(100,'Dua pemeriksaan: akhir C dan pola D','A/B already fail; C and D each one unknown; worst case both must be checked.')
assert len(R)==40 and {r['number']for r in R}==set(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard items independently checked using constraint and evidence reasoning, selected exhaustive enumeration; not empirical difficulty',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print(len(R),'hard checks passed')
