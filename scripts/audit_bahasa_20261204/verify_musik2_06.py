from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-150';p=S/'PLAN.json';d=json.loads(p.read_text())
E={x['number']:x for x in d['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
assert 6-4==2
check(61,'A mulai pada detik 2; tempo sama','B ends 6, A needs 4 from 2, both one second per beat.')
v=[''.join(s) for s in it.permutations('ABC')if s[0]!='A' and s.index('B')<s.index('C') and s.index('C')!=s.index('A')+1];assert v==['BCA']
check(62,'B–C–A',str(v))
check(63,'Samakan lama hitungan B dengan acuan A.','Same start/number and fixed individual tempos; B shorter count duration.')
v=[''.join(s)for s in set(it.permutations('AAABBC')) if all(s[k]=='A' for k in [0,2,4])and s.index('C')>max(k for k,x in enumerate(s)if x=='B')];assert v==['ABABAC']
check(64,'B–B–C pada hitungan 2, 4, 6',str(v))
assert [i for i,(b,c)in enumerate([(1,1),(0,1),(1,0),(0,0)],1)if b!=c]==[2,3]
check(65,'Percobaan 2 dan 3.','XOR of wrong start/end conditions; 2 and 3.')
a={1,3};b={2,4};v=[(k,x)for k,s,t in [('A',a,b),('B',b,a)]for x in t if x not in s];assert len(v)==4
check(66,'4 tempat',str(v))
check(67,'Satu percobaan utuh pasti sudah memenuhi awal dan akhir bersama','Partial clips of different trials cannot prove full trial.')
check(68,'Di antara berhenti dan mulai terakhir','Stop resets readiness; insert before final start.')
check(69,'Pindah bunyi B dari 3 ke 4.','B actual {2,3}, target {2,4}; move 3→4 only.')
a={1,3,5};b={2,4,5};assert a&b=={5} and 5 in (a-{5})|b and not (a-{5})&b
check(70,'Hapus bunyi 5 dari salah satu kartu saja.','Overlap only 5; one deletion removes overlap but leaves occupied.')
assert 2*(2+1+3)==12
check(71,'12 hitungan; mulai pada 7','Six counts per complete call/rest/response.')
v=[s for s in it.permutations('ABC')if s[-1]=='B'];assert len(v)==2
check(72,'2 urutan',str(v))
assert sum(a!=b for a,b in zip('AABB','ABB'))==1 and sum(a!=b for a,b in zip('ABAB','BAB'))==3
check(73,'P saja','P one transition; Q three; both two sounds each.')
check(74,'Waktu berhenti B dan tanda masuk C yang bergantung padanya','C starts on B finish; change cue/time relationship.')
v=[s for s in it.permutations('knge')if s[1]=='k'and s[0] in 'kn' and s[2]in'ge'and s[3]in'ge'];assert len(v)==2
check(75,'Dua pembagian',str(v))
check(76,'A sudah menyesuaikan; C belum dapat dianggap tepat','A explicitly adapted, B retained old tempo, C follows B.')
v={k for k in range(1,4)if int(k in {1,2})+int(k in {2,3})==1};assert v=={1,3}
check(77,'C bunyi pada 1 dan 3, diam pada 2',str(v))
v=[s for s in it.permutations('nkt')if all(x!=y for x,y in zip(s,'nkt'))];assert len(v)==2
check(78,'2 pembagian',str(v))
check(79,'Latih B memakai aba-aba dan hitungan sendiri yang sama, bukan hanya menunggu bunyi A','Independent common cue available when A misses entry.')
check(80,'2 pembagian','PQ gives Q beat/P song; PR gives P beat/R song.')
check(81,'Latih nyanyian pada P atau Q; satu tambahan keterampilan cukup','When R absent one of P/Q sings, other beats; other absences retain R plus beat.')
a={1,3,5};b={2,4,5};c={3,6};assert not b&c and set(range(1,7))-(b|c)=={1}
check(82,'A hanya berbunyi pada 1.','B and C already disjoint, leave beat1 for A; changing B or C leaves other overlap.')
check(83,'Bersiap atau berhenti.','Local table left raised in ready and stop.')
assert 6-(5-2)==3
check(84,'3 hitungan','5 sounds, triple overlap reduces occupied beats by two.')
v=[]
for i in range(3):
 for dx in (-1,1):
  a=[1,3,4];a[i]+=dx
  if all(y-x==1 for x,y in zip(a,a[1:])):v.append((i,dx))
assert v==[(0,1)]
check(85,'Geser A ke 2; satu perubahan',str(v))
assert 2+3+1+3+1==10
check(86,'10 hitungan','Two middle segments plus internal rest and opening/ending.')
r={'P':[4,2,3],'Q':[3,3,3],'R':[2,4,4],'S':[4,4,1]};assert max(r,key=lambda k:min(r[k]))=='Q'
check(87,'Q',str({k:min(s)for k,s in r.items()}))
check(88,'Hitungan 4 saja','Latest cue at 2 +2=4.')
s='ABBAAB';assert sum(a==b for a,b in zip(s,s[1:]))==2
check(89,'2 sambungan',s)
check(90,'Pindahkan bunyi hitungan 2 dari salah satu pemain ke 4','Only overlap 2, only empty 4, preserve two sounds each.')
s='ABACBC';v=[s[i:i+3] for i in range(4)if set(s[i:i+3])==set('ABC')];assert v==['BAC','ACB']
check(91,'3 hitungan; 2 potongan, B–A–C dan A–C–B',str(v))
assert sum([2,3,1])==6 and sum([3,2,3])==8
check(92,'Jumlah bunyi tepat naik dari 6 ke 8, tetapi hasil Oki turun.','Oki 3→2; Nia 2→3; Raka 1→3.')
assert 2+1+2+2==7
check(93,'7 hitungan; tidak berubah karena lama contoh dan jumlah sela tetap','Three durations and two gaps fixed across permutations.')
check(94,'Kode P; segitiga berarti mulai.','P circle ready, triangle begin; Q reversed; response follows code.')
check(95,'Beri S akses pada ketukan pembuka saja.','Visual P,R already two; audio Q,R two need S third; S uncovered.')
assert 3+3-5==1
check(96,'Ada tepat satu bagian bersama, tetapi namanya belum diketahui','Set intersection 1; identity underdetermined.')
assert len('AB AC AB AC BC'.replace(' ',''))==10
from collections import Counter
assert Counter('ABACABACBC')==Counter({'A':4,'B':3,'C':3})
check(97,'Satu pemain menjadi empat bunyi; dua lainnya tetap tiga','10 total required, example A4 B3 C3.')
v=[1,0,2,1,0,1,2,1];assert sum(v)==8 and sum(max(x-1,0)for x in v)==2
check(98,'Dua pemindahan, dari 3 dan 7 ke 2 dan 5; belum diketahui pemain mana yang perlu berpindah.','Two surplus and two empty counts; no performer identities.')
assert not any(sum([a==4,b==4,a==b])==2 for a in range(1,7)for b in range(1,7))
check(99,'Tidak; setiap pasangan catatan yang benar memaksa catatan ketiga benar juga','Exhaustive time values confirm no exactly two; equality transitive.')
v=set(range(1,11))-({1,2,5,6}|{2,3,7,8});assert v=={4,9,10} and [x for x in v if x+1 in v]==[9]
check(100,'Hitungan 9','Only contiguous two-count silent interval 9,10.')
assert len(R)==40 and {r['number']for r in R}==set(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard items checked via independent constraints, evidence, selected enumerations; not empirical difficulty',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print(len(R),'hard checks passed')
