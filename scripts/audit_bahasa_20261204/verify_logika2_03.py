from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-171';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
s=list('ABABAABB');t=list('ABABABAB');v=[]
for i in range(len(s)-1):
 a=s.copy();a[i],a[i+1]=a[i+1],a[i]
 if a==t:v.append(i+1)
assert v==[6] and s!=t
check(61,'menukar kartu keenam dan ketujuh, satu langkah','Unique adjacent swap starting6.')
s='AABBAABB';v=[]
for n in range(1,len(s)+1):
 for ix in it.combinations(range(len(s)),n):
  t=''.join(s[i]for i in ix)
  if t.startswith('A')and t.endswith('B')and all(x!=y for x,y in zip(t,t[1:])):v.append(t)
assert max(map(len,v))==4
check(62,'4 kartu','Longest alternating subsequence length4, delete4.')
s='AABB';v=[]
for n in range(4,8,2):
 t='AB'*(n//2)
 if any(''.join(t[i]for i in ix)==s for ix in it.combinations(range(n),len(s))):v.append(n)
assert min(v)-len(s)==2
check(63,'2 huruf','Shortest alternating string containing AABB in original order is ABABAB.')
s='ABABA'+'B';assert all(s[i]!=s[(i+1)%len(s)]for i in range(len(s)))
check(64,'menyisipkan B di antara A terakhir dan A pertama','Six alternating symbols; all circular neighbor pairs differ.')
s='ABC'*3+'A';assert s[:-1]=='ABC'*3 and s!='ABC'*(len(s)//3)
check(65,'membuang A terakhir, satu langkah','Remove last partial motif; one permitted operation.')
s='ABAABAA';v=[a for a in ['A','AB','ABA']if (a*7)[:7]==s];assert v==['ABA']
check(66,'A, B, A',str(v))
s=('BCA'*4);assert s[2:6]=='ABCA' and s[6:8]=='BC'
check(67,'B, C','Four hidden after BC: ABCA, then BC.')
pt='AB'*10;q=''.join('A'*n+'B'*n for n in range(1,5));assert next(i+1 for i,(x,y)in enumerate(zip(pt,q))if x!=y)==4
check(68,'keempat','P ABAB..., Q ABAABB..., first mismatch4.')
v=[x for pair in zip(range(1,5),range(10,6,-1))for x in pair];assert v==[1,10,2,9,3,8,4,7]
check(69,'8 dan 4',str(v))
v=[('RB'[i%2],'BKK'[i%3])for i in range(12)];assert next(i+1 for i,x in enumerate(v)if i and x==v[0])==7
check(70,'ketujuh','Two independent symbolic periods2 and3; first repeat after6.')
s=('LBB'*8)[:23];assert (s.count('L'),s.count('B'))==(8,15)
check(71,'8 daun, 15 batu','7 blocks21 plus LB.')
assert 30//3*2-18==2 and 12>=30//3
check(72,'2 kartu biru','10 red and20 blue required, deficit blue2.')
s='ABB'*6;t=s[1::2];assert (t.count('A'),t.count('B'))==(3,6)
check(73,'3 A dan 6 B',t)
v=[(p,q)for p in range(4)for q in range(4)if 2*p+4*q==6];assert min(p+q for p,q in v)==2 and (1,1) in v
check(74,'satu P dan satu Q, dua cetakan',str(v))
s='ABC'*3+'A';assert len(s)%3==1 and (s+'BC')=='ABC'*4
check(75,'2 manik: B lalu C','Need full cycle length multiple3; first addition BC.')
d={m:(m*3)[1:3]for m in ['AB','AAB','ABB']};assert d=={'AB':'BA','AAB':'AB','ABB':'BB'}
check(76,'Jika kedua A pilih AAB; jika kedua B, lihat ketiga.','Second/third letters distinguish all candidates.')
s='AAB'*3;t=s[::-1];assert t[1:]+t[0]==s
check(77,'A, A, B','Reversal BAA repeated, shift first B to end.')
s='ABC'*3;assert [k for k in range(1,5)if s[k:]+s[:k]==s]==[3]
check(78,'3 langkah','First nonzero cyclic shift preserving printed string is3.')
s='AAB'*4;assert s.translate(str.maketrans('AB','BA')).count('A')==4
check(79,'4','Four B become A in simultaneous substitution.')
a='AB'*5;b='ABABA'*2;assert next(i+1 for i,(x,y)in enumerate(zip(a,b))if x!=y)==6
check(80,'keenam','Five same, sixth differs.')
a='AB'*5;b=('AABB'*3)[:10];assert (a.count('A'),b.count('A'))==(5,6)
check(81,'P punya 5 A; Q punya 6 A','ABx5 vs AABBx2+AA.')
s='ABB'*4;v=[s[i:i+2]for i in range(0,12,2)];assert sum(x.count('A')==1 for x in v)==4
check(82,'4 pasangan',str(v))
v=[2]
for k in range(5):v.append(v[-1]+1+k%2)
assert v==[2,3,5,6,8,9]
check(83,'2, 3, 5, 6, 8, 9',str(v))
s='ABB'*3;v={s[i:i+3]for i in range(len(s)-2)};assert v=={'ABB','BBA','BAB'}and 'AAB' not in v
check(84,'A–A–B',str(v))
a='ABCABC';b='BCABCA';assert a[1:]+a[0]==b and a[0]=='A'and b[0]!='A'
check(85,'keduanya mengulang urutan putaran yang sama, tetapi hanya Nia memenuhi syarat awal','Cyclic shifts both patterns; only Nia starts A.')
assert 16-(2+4+6)==4 and 8-(1+2+3)==2
check(86,'4 kartu','Remaining2 A and2 B, length4.')
k=min(7//2,4);assert (k,7-2*k,4-k)==(3,1,1)
check(87,'3 motif; satu A dan satu B','Bottleneck A7 gives only3 complete motifs.')
s=list('CB'*6)
for i in [3,6,9,12]:s[i-1]='D'
assert s.count('C')==4
check(88,'4','After A→C, replacing multiples3 removes two C at3,9.')
assert (3+2*2)-(3+2)==2
check(89,'2','Growth5 vs7 after two steps.')
s='ABC'*3;v=[i+1 for i,c in enumerate(s)if (i+1)%2==0 and c!='A'];assert v==[2,6,8]
check(90,'3',str(v))
a='ABAB';b='AABB';v=[i+1 for i,(x,y)in enumerate(zip(a,b))if x!=y];assert v==[2,3]
check(91,'kedua dan ketiga',str(v))
s='RBB'*4;assert len(s.replace('R','RR'))==16
check(92,'16 kotak','Four red each add1; total16.')
s='QQP'*4;v=[s[i:i+4].count('P')for i in range(0,12,4)];assert v==[1,1,2]
check(93,'bagian ketiga saja',str(v))
a=list(range(1,6));b=([1,2,3,4]*2)[:5];assert a[:4]==b[:4]and a[4]!=b[4]
check(94,'Aturan menambah satu memberi 5, tetapi mengulang 1–2–3–4 memberi 1.','Two rules match first four with distinct fifth.')
s='AAB'*5;assert s.count('A')-1==9
check(95,'9 B','Ten A create nine interior gaps, both ends A.')
a={1,3,5,7,9};b={1,4,7,10};assert a&b=={1,7}
check(96,'2','Static marked squares intersection1,7.')
s='ABC'*4;v=[i+1 for i,x in enumerate(s)if x=='B'];assert sum(i%2==0 for i in v)==2 and sum(i%2==1 for i in v)==2
check(97,'P dua B dan Q dua B',str(v))
r=3+5;assert r+(r-1)==15
check(98,'15','Eight red and seven blue with red ends.')
s='ABB'*3;v=s[3:];assert len(v)==6 and (v.count('A'),v.count('B'))==(2,4)
check(99,'2 A dan 4 B','Six additions from complete ABB, two full cycles.')
d={'P':'AB','Q':'BA','R':'AA'};v=[s for s in it.product(d,repeat=3)if ''.join(d[x]for x in s)=='AB'*3];assert v==[('P','P','P')]
check(100,'P tiga kali',str(v))
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard questions: independent finite sequence, symbolic edit minima, enumeration and alternate rules',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print('40 hard reasoning checks passed')
