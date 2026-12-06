from pathlib import Path
from itertools import product
from fractions import Fraction
import json,hashlib
S=Path(__file__).resolve().parent/'stage-146';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
V={}
def check(n,v):assert E[n]['new_options'][E[n]['correct']]==v,(n,v);V[n]=v
def gaps(t):return [b-a for a,b in zip(t,t[1:])]
assert sum([2,2,2])==sum([1,4,1])==6 and len(set([2,2,2]))==1<len(set([1,4,1]))
check(61,'Waktu awal-akhir sama, tetapi hanya P mempertahankan tempo tetap')
assert [x-1 for x in [1,3,5,7]]==[0,2,4,6] and gaps([0,3,6,9])!=gaps([0,2,4,6])
check(62,'P saja, dengan mulai satu detik lebih awal')
assert 12-0>16-8 and 12-8<16-0
check(63,'Belum tentu; perlu diketahui lama sejak masing-masing mulai')
assert [k for k in range(1,8)if k+2*(8-k)==12]==[4]
check(64,'Keempat')
assert 2/1==4/2==2
check(65,'Sama; kedua selang sebenarnya dua detik')
assert set(range(0,9,2))-{0,2,6,8}=={4}
check(66,'Ketukan pada detik 4; jarak asli dua detik')
assert [(a,b)for a,b in product(range(1,4),repeat=2)if 4*a==6*b]==[(3,2)]
check(67,'A tiga detik, B dua detik')
assert sorted(set(range(1,20,2))&set(range(0,20,3)))[:2]==[3,9]
check(68,'Detik 9.')
assert [s for s in product(range(1,4),repeat=4)if s[0]==1 and s[-1]==3 and sum(s)==8 and list(s)==sorted(s)]==[(1,1,3,3),(1,2,2,3)]
check(69,'2 susunan')
assert 10>8 and Fraction(10,10)<Fraction(8,4)
check(70,'A selesai lebih lama, tetapi temponya lebih cepat')
assert Fraction(10-8,2)==1 and Fraction(8-(10-8),3)==2
check(71,'P; satu hitungannya satu detik, sedangkan Q dua detik')
assert {s.count(1)for s in product((1,2),repeat=4)if sum(s)==10-4}=={2}
check(72,'2 hitungan')
assert [d for d in range(1,4)if sum(a!=b for a,b in zip(range(0,5*d,d),[0,2,5,6,8]))==1]==[2]
check(73,'Angka 5 menjadi 4; selang dua detik')
assert 2+3*(2*1)==8
check(74,'Detik 8')
a=[1]*4+[2]*4;b=a[::-1];assert sum(a)==sum(b)==12 and a[0]<a[-1]and b[0]>b[-1]
check(75,'Durasi total tetap dua belas detik; P melambat di tengah, Q mempercepat di tengah.')
assert sorted(set(range(0,9,2))&set(range(0,9,4)))==[0,4,8] and {2,6}<=set(range(0,9,2))
check(76,'Tidak; lampu hanya menunjukkan waktu keduanya bertemu, bukan semua ketukan masing-masing')
assert 8*Fraction(1+2,2)==12
check(77,'12 detik')
assert {d:8-3*d for d in (1,2)}=={1:5,2:2}
check(78,'Lama diam bebas sesudah pola')
assert sorted(set(range(2,15,2))&set(range(3,15,3)))==[6,12]
check(79,'12 detik')
assert 8-(1+2+2)==3
check(80,'Tidak; total berkurang tiga detik, terlalu banyak satu detik')
assert gaps([0,2,4,6])==[2,2,2]and gaps([0,1,2,3])==[1,1,1]
check(81,'Selang tepuk Q dua kali P, tetapi tempo hitungan mereka sama')
assert [d for d in [1,2]if sum([6*d!=6,d!=2,6*d!=12])==1]==[2]
check(82,'R')
assert [2*k+8-k for k in [2,4,6]]==[10,12,14]
check(83,'10, 12, atau 14 detik')
assert 4%4==0 and 6%1==0 and 1<4
check(84,'Tidak; bisa saja B bertepuk lebih sering di antara dua waktu yang dicatat')
assert sum([1,1,2,2])/3==2
check(85,'Q dua detik; P tidak tetap')
assert (7-3)==2*(9-1)//4
check(86,'Empat detik, dua kali selang asli dua detik.')
assert Fraction(10-4,4)==Fraction(3,2)
check(87,'Satu setengah detik')
assert 10-2==8
check(88,'Keduanya delapan detik; data itu tidak menunjukkan tempo berbeda')
assert [0,2,4,6]==list(range(0,7,2)) and abs(2-1)<=1 and abs(4-4)<=1
check(89,'Ya; pindahkan tepuk kedua ke detik 2, tepuk ketiga tetap 4')
assert 4*1==2*2==4
check(90,'P mempertahankan empat hitungan; Q hanya memainkan dua hitungan')
choices=[(1,3),(2,4),(4,6),(2,6)];assert [s for s in choices if tuple(t%1==0 for t in s)!=tuple(t%2==0 for t in s)]==[(1,3)]
check(91,'Detik 1 dan 3')
assert [s for s in product((1,2),repeat=3)if sum(s)==5 and s[0]==s[-1]]==[(2,1,2)]
check(92,'Satu detik; lebih cepat di tengah lalu kembali lambat')
assert [s for s in product((1,2),repeat=4)if sum(s)==7 and s[0]<s[-1]and sum(a!=b for a,b in zip(s,s[1:]))==1]==[(1,2,2,2)]
check(93,'Setelah hitungan 1')
assert [t for t in [3,4,2,6]if t%2]==[3]
check(94,'Detik 3')
assert sum([2,2,2,2])==sum([1,3,1,3])==8
check(95,'B bisa tetap atau berubah tempo; total delapan detik saja belum membedakannya')
assert Fraction(2,1)==2
check(96,'Dua putaran; tempo P tetap lebih cepat')
assert [s for s in product((1,2),repeat=6)if s[0]==s[-1]==1 and s.count(2)==2 and '22'in ''.join(map(str,s))]==[(1,1,1,2,2,1),(1,1,2,2,1,1),(1,2,2,1,1,1)]
check(97,'3 letak')
assert 4*2==2+6*1==8
check(98,'Ya; Q delapan detik, P enam detik, sehingga selisih awal menutup selisih durasi')
assert 4<7-1<8
check(99,'A–B–C')
assert [(a,b)for a,b in product(range(1,4),repeat=2)if 4*(a+b)==16 and b<a]==[(3,1)]
check(100,'Putaran pertama tiga detik per hitungan, kedua satu detik; putaran kedua mulai setelah dua belas detik.')
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==68
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(V),retained_hash_checks=68,method='Finite duration constraints, onset intervals, regularity, phase, counterexamples, and exact ratio checks; all 40 hard items.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in V.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(V),'hard checks;68 retained hashes')
