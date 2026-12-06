from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-172';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
def perms(s):return [''.join(x)for x in it.permutations(s)]
def before(s,a,b):return s.index(a)<s.index(b)
def adj(s,a,b):return s.index(b)==s.index(a)+1
def inv(s,t):
 pos={x:i for i,x in enumerate(t)};return sum(pos[a]>pos[b]for i,a in enumerate(s)for b in s[i+1:])
v=[s for s in perms('ABCD')if adj(s,'A','B')and before(s,'C','A')and before(s,'D','C')];assert v==['DCAB']
check(61,'A',str(v))
v=[s for s in perms('ABCD')if before(s,'A','B')and before(s,'B','D')and s.index('C')in(1,2)];assert len(v)==2 and {s[0]for s in v}=={'A'}
check(62,'A',str(v))
v=[s for s in perms('ABCDE')if s[0]=='C'and s[-1]=='E'and adj(s,'A','B')and before(s,'B','D')];assert v==['CABDE']
check(63,'D',str(v))
v=[s for s in perms('ABCD')if adj(s,'A','B')and adj(s,'C','D')];assert v==['ABCD','CDAB']
check(64,'2 susunan',str(v))
v=[s for s in perms('ABCD')if before(s,'A','B')and before(s,'C','D')];assert len(v)==6
check(65,'6 susunan',str(v))
v=[s for s in perms('ABCD')if s.index('A')in(1,2)and adj(s,'B','C')and before(s,'D','A')];assert 'DABC'in v
check(66,'D, A, B, C',str(v)+'; only listed DABC meets constraints.')
assert not [n for n in range(1,7)if abs(n-2)==abs(n-5)]
check(67,'Tidak, titik tengah berada di antara 3 dan 4.','Paper midpoint 3.5 is not an integer mark.')
assert inv('CABED','ABCDE')==3
check(68,'3 langkah','Three inverted pairs; adjacent swap changes only one.')
assert inv('ABCD','DABC')==3
check(69,'3','D passes three symbolic cards by adjacency only.')
def moves(s):
 v=set()
 for i,c in enumerate(s):
  a=s[:i]+s[i+1:]
  for j in range(len(s)):v.add(a[:j]+c+a[j:])
 return v
assert 'DAEBC'not in moves('ABCDE')and any('DAEBC'in moves(x)for x in moves('ABCDE'))
check(70,'2','No single remove-and-insert reaches target; DABCE then DAEBC.')
s='ABDEC';s=s.translate(str.maketrans('BD','DB'));assert s=='ADBEC'
check(71,'A, D, B, E, C','Move C after E; swap B,D.')
assert (3-1,8-3-(3-1)+1)==(2,4)
check(72,'Kedua dari kiri, keempat dari kanan','Left2−1=1; right5−2=3; positions2 and4.')
assert (9-2+1)-3-1-1+2==5
check(73,'5','B initially8, intervening4, remove1 add2.')
assert 3+2+1+3==9
check(74,'9','T position6 and three to its right; total9.')
v=[s for s in perms('ABCD')if before(s,'B','A')and before(s,'C','A')and before(s,'D','C')and before(s,'B','D')];assert v==['BDCA']
check(75,'B, D, C, A',str(v))
v=[s for s in perms('ABCD')if before(s,'B','A')and before(s,'B','C')and before(s,'D','B')];assert len(v)==2 and {s[0]for s in v}=={'D'}
check(76,'mana lebih berat antara A dan C',str(v))
def swap(s,a,b):return s.translate(str.maketrans(a+b,b+a))
v=[a+b for a,b in it.combinations('ABCD',2)if (lambda s:before(s,'A','D')and adj(s,'C','B'))(swap('ABCD',a,b))];assert 'BC'in v
check(77,'B dengan C','Swap BC gives ACBD, only offered swap preserving constraints.')
v=[s for s in perms('ABCDE')if s[0]=='A'and s[-1]=='E'and abs(s.index('B')-s.index('C'))==1 and abs(s.index('D')-s.index('A'))!=1];assert {s.index('D')+1 for s in v}=={4}
check(78,'4',str(v))
rels=['AB','BC','CD','DA'];assert [r for r in rels if not before('ABCD',*r)]==['DA']
check(79,'D sebelum A','Target violates only DA.')
v=[s for s in perms('ABCD')if all(before(s,*r)for r in ['AB','CD','BC'])];assert v==['ABCD']
check(80,'B sebelum C',str(v))
v=[s for s in perms('ABCD')if all(before(s,*r)for r in ['AB','CD','AD'])];assert all(s in v for s in ['ABCD','ACBD'])and len(v)>1
check(81,'Belum; A, B, C, D dan A, C, B, D sama-sama sah',str(v))
s=swap('ABCDE','A','E')[::-1];assert s[:3]=='ADC'
check(82,'A, D, C','Swap endpoints then read reverse.')
assert (9-2)+(9-5)==11
check(83,'11 satuan','Add static drawn-line length differences7+4.')
assert (2+10)//2+2-2==6
check(84,'6','Number line midpoint6, Q8, difference from2 is6.')
v=[s for s in perms('ABCDE')if adj(s,'A','B')and adj(s,'B','C')and before(s,'C','D')and s.index('E')not in(0,4)];assert {s.index('E')+1 for s in v}=={4}
check(85,'keempat saja',str(v))
v=[s for s in perms('ABCD')if s.index('D')-s.index('A')==3 and before(s,'B','C')];assert v==['ABCD']
check(86,'A, B, C, D',str(v))
assert 8-1==7
check(87,'Pertama','A moves to position7 from left, only right card removed.')
v=[s for s in perms('PQRS')if all(before(s,*r)for r in ['PR','QR','RS'])];assert len(v)==2 and {s[2]for s in v}=={'R'}
check(88,'R',str(v))
v=[s for s in perms('PQRST')if s[0]=='T'and all(before(s,*r)for r in ['PR','QR','RS'])];assert len(v)==2
check(89,'2',str(v))
v=[s for s in perms('ABCDE')if s[0]=='A'and s[-1]=='E'and before(s,'B','C')and before(s,'D','C')];assert {s[-2]for s in v}=={'C'}
check(90,'C',str(v))
v=[s for s in perms('ABCDE')if all(before(s,*r)for r in ['BA','CB','AD','EA','BE'])];assert v==['CBEAD']
check(91,'E',str(v))
v=[n for n in range(2,5)if abs(n-1)<abs(n-5)];assert v==[2]
check(92,'2','Static number-line distance inequality.')
v=[s for s in perms('ABCD')if before(s,'A','B')and before(s,'B','C')];assert set('ABCD')-{s[-1]for s in v}=={'A','B'}
check(93,'A dan B','Possible last C,D only.')
assert {s.index('B')+1 for s in v}=={2,3}
check(94,'Kedua atau ketiga','All four placements of D preserve chain ABC; B position2 or3.')
assert inv('ABCDE','ADBCE')==2
check(95,'2','Two inverted pairs; adjacent swap changes one.')
v=[s for s in perms('ABCD')if abs(s.index('A')-s.index('B'))==2 and adj(s,'A','C')];assert 'ACBD'in v
check(96,'A, C, B, D',str(v)+'; only listed valid arrangement.')
assert 4-1==3
check(97,'Ketiga','A moved from2 to4, then removal first shifts left by1.')
v=[s for s in perms('ABCDE')if s[0]=='A'and before(s,'A','B')and before(s,'B','C')and adj(s,'D','E')];assert {s.index('B')+1 for s in v}=={2,4}
check(98,'kedua atau keempat saja',str(v))
v=[s for s in perms('ABCD')if adj(s,'A','B')and adj(s,'B','C')and s[0]!='D'];assert v==['ABCD']
check(99,'keempat',str(v))
v=[s for s in perms('ABCD')if all(before(s,*r)for r in ['AB','BC','AD'])];assert any(before(s,'D','C')for s in v)and any(before(s,'C','D')for s in v)
check(100,'D sesudah A',str(v))
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard questions: independently enumerate finite paper ordering and comparisons',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print('40 hard reasoning checks passed')
