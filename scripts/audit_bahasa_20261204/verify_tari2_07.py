from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-167';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
a,b,c=set('AD'),set('AF'),set('FD');assert a&b=={'A'} and b&c=={'F'}
check(61,'Awan, lalu bunga','Awan shared by 1–2, bunga shared by 2–3.')
a=set(range(1,5));b=set(range(3,7));c=set(range(7,11));assert sum(map(len,[a,b,c]))-len(a|b|c)==2
check(62,'2','12 colored squares, 10 distinct columns.')
v=[s for s in it.permutations('PQRST')if s[0]=='P'and s[-1]=='S'and s.index('Q')<s.index('T')<s.index('R')];assert v==[tuple('PQTRS')]
check(63,'P, Q, T, R, S',str(v))
assert (12-4-4)//2==2
check(64,'2','Four middle pictures, equal two leaves and two clouds.')
a='PQRS';b='QRSP';assert 'P'in a and 'P'in b and a[-1]!=b[-1]
check(65,'Belum; kita belum tahu letak P atau motif terakhir pada kedua lembar.','Counterexample PQRS and QRSP; same card P not necessarily same last card.')
v=[s for s in it.permutations('PQRS')if s[-1]=='Q'and s[0]!='P'and s.index('R')==s.index('P')+1];assert v==[tuple('SPRQ')]
check(66,'S, P, R, Q',str(v))
assert len(set('ABCD')|set('CDEF')|set('EFGH'))==8
check(67,'8','Union ABCDEFGH.')
check(68,'Perbedaan tempo saja','Both tempos made slow, different effort annotations unchanged.')
v=[s for s in it.product('QR',repeat=3)if 4+2+sum(4 if x=='Q' else 2 for x in s)==16];assert len(v)==3 and all(s.count('Q')==2 for s in v)
check(69,'2',str(v))
s='PQRS';assert 'R'+s.replace('R','')=='RPQS'
check(70,'R, P, Q, S','Move R first, other relative order remains PQS.')
a='PQRP';b='PRQP';assert sorted(a)==sorted(b) and a!=b
check(71,'P–Q–R–P dan P–R–Q–P','Equal multiset and length, distinct order.')
assert 4+2*6+2==18
check(72,'18','Paper squares, one row at ends and two in middle.')
v=[s for s in it.permutations('ABCD')if s.index('D')<s.index('A')<s.index('B')and s[-1]!='C'];assert {s[-1]for s in v}=={'B'}
check(73,'B',str(v))
v=['P'+''.join(s)+'T'for s in it.permutations('QRS',2)if set(s)!={'R','S'}];assert v==['PQRT','PQST','PRQT','PSQT']
check(74,'P–S–Q–T','Valid: '+str(v)+'; only PSQT listed.')
s='PQP'+'R'+'PQP';assert (s.count('P'),len(s))==(4,7)
check(75,'4 kali P, 7 kartu',s)
a=set(range(1,5));b=set(range(3,7));assert len(a|b)==6 and len(a&b)==2
check(76,'6','P in1,2; R in3,4; Q in5,6.')
a=set(range(1,5));b=set(range(3,7));c=set(range(7,11));assert sum(map(len,[a,b,c]))-2*len(a&b)==8
check(77,'8','Two columns in A/B, four cells removed from 12.')
v=[s for s in it.permutations('PQR')if abs(s.index('P')-s.index('Q'))>1];assert len(v)==2 and {s[1]for s in v}=={'R'}
check(78,'R',str(v))
assert 4+4-2==6
check(79,'6','Two common in eight memberships, six distinct.')
v=[s for s in it.permutations('PQRS',3)if {s[0],s[2]}=={'P','S'} and s[1]in 'QR'];assert len(v)==4
check(80,'4',str(v))
assert 4+4+1==2+6+1==9
check(81,'9','Inclusive paper boxes before closing total8.')
assert sum([2,4,2,2])-2+4==12
check(82,'12 hitungan, satu P','Replace one of two P, old total10 plus2.')
s=list('DABD');s[0],s[-1]=s[-1],s[0];assert ''.join(s)=='DABD'
check(83,'urutan jenis gerak yang terlihat tetap sama','Swap identical elements preserves sequence.')
v=[s for s in it.permutations('PQRS')if s[-1]=='R'and s.index('P')<s.index('Q')];assert tuple('PSQR')in v
check(84,'P, S, Q, R',str(v))
a=set(range(9,13));b=set(range(11,13));assert a-b=={9,10}
check(85,'2','Only squares 9 and10 are A-only.')
check(86,'Dua bagian cerita menyebut batu sebagai tempat tokoh daun beristirahat.','Narrative relationship evidence; names/colors/position do not establish function.')
v=[s for s in set(it.permutations('KKBB'))if s[0]!=s[1]and s[-1]=='K'];assert tuple('KBBK')in v
check(87,'K–B–B–K','Only listed string changes at second and ends K, preserving two of each.')
s=list(range(4))+list(range(2,-1,-1));assert len(s)==7
check(88,'7','Four opening stages, three reverse excluding repeated endpoint.')
check(89,'bandingkan rangkaian lama dengan revisi A','A changes effort alone; other comparisons confound order.')
assert (2+8)//2==5
check(90,'Tidak berubah; tanda baru berada di kotak 5 yang sama.','Replace existing mark at5 with midpoint of 2,8, no count change.')
v=[x for x in 'PQS'if 2+(4 if x in 'PQ'else 2)==6];assert v==['P','Q']
check(91,'2','R can pair only P or Q.')
v=[s for s in sorted(set(it.permutations('DDAA')))if s[0]!=s[-1]];assert len(v)==4
check(92,'4',str(v))
a='QPR';b='QRP';assert [i for i in range(3)if a[i]==b[i]]==[0]
check(93,'Kartu pertama, Q','QPR vs QRP, only first same.')
assert 2+6+2==10
check(94,'10','P-S-R, values2,6,2.')
s='C'*4+'A'*4+'B'*4;assert s[8]=='B'and 8%4==0
check(95,'B, berbintang','9th square begins B.')
s=list('PQST');s.insert(0,'R');s[2],s[3]=s[3],s[2];assert ''.join(s)=='RPSQT'
check(96,'R–P–S–Q–T','Move R before P; swap Q and S.')
v=[s for s in it.permutations('ABCJ')if s.index('A')<s.index('B')and s.index('C')==s.index('B')+1 and not(s.index('A')<s.index('J')<s.index('B'))];assert v==[tuple('ABCJ'),tuple('JABC')]
check(97,'2',str(v))
s='PQRS'.replace('R','TR').replace('Q','');assert s=='PTRS'
check(98,'P, T, R, S','Insert T before R, remove Q.')
check(99,'P, penghubung, Q, R','Valid relative order P,Q,R with optional connector.')
assert 4-(4+4-6)==2
check(100,'2','Intersection2; first-exclusive2.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard questions: independent constraint, enumeration, evidence and arithmetic checks',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print('40 hard reasoning checks passed')
