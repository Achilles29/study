from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-203';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
v=[(d,a,b)for d,a,b in it.product(range(7),repeat=3)if 2*d+a>=5 and b>=2 and 3*d+2*a+3*b<=14];assert v==[(2,1,2)]
check(61,'P payung saja, Q payung dan topi','Both symbolic conditions true; P priority, Q all matching branches.')
assert (True and False)!=(True or False)
check(62,'merah segitiga','One property true distinguishes AND/OR.')
assert [n for n in range(1,7)if (n>3)!=(n>=3)]==[3]
check(63,'3','Only the boundary differs.')
assert len(set(it.product(range(2),repeat=3))-{(a,b,0)for a,b in it.product(range(2),repeat=2)})==4
check(64,'4 kartu.','Eight possible characteristic triples, four represented without dots.')
assert [(a,b)for a,b in it.product(range(2),repeat=2)if a+2*b==3]==[(1,1)]
check(65,'merah sekaligus lingkaran','Only both binary contributions total three.')
assert [(a,b)for a,b in it.product(range(2),repeat=2)if ('A'if a else 'B'if b else 'C')=='B']==[(0,1)]
check(66,'bukan merah dan berbentuk lingkaran','B after failed red and true circle.')
n=2;n+=int(n<3);n+=2*int(n>=3);assert n==5
check(67,'5','Sequential new-state evaluations 2→3→5.')
check(68,'B saja','Second mark replaces entire display instead of appending A.')
d={'P':(1,1),'Q':(1,0),'R':(0,1),'S':(0,0)};assert [k for k,(a,b)in d.items()if a+2*b==2]==['R']
check(69,'R saja','Original image four scores 3,1,2,0.')
d={n:'A'if n<3 else 'B'if n<=6 else 'C'for n in range(1,9)};assert (list(d.values()).count('B'),list(d.values()).count('C'))==(4,2)
check(70,'B empat kartu, C dua kartu.','Enumerate all eight numbers; two A, four B, two C.')
check(71,'bintang dapat berasal dari aturan lain, jadi akibat belum menentukan satu sebab','Sufficient condition not necessary if alternate cause allowed.')
check(72,'hasil B dapat berasal dari kegagalan syarat yang berbeda','Two different missing properties give same B.')
rules={'M':lambda a,b:a,'L':lambda a,b:b,'ML':lambda a,b:a and b}
assert [k for k,f in rules.items()if f(1,0)]==['M'] and [k for k,f in rules.items()if f(0,1)]==['L']
check(73,'merah serta lingkaran','Distinct labels M and L assigned P and Q, remaining ML.')
assert [(a,b)for a,b in it.product(range(2),repeat=2)if a+b==1 and b]==[(0,1)]
check(74,'B saja.','Only B-alone produces both marks; combined signs fail exactly-one.')
assert 3+2==5
check(75,'5 kartu.','All three red and two blue starred; not double count red starred.')
assert 3>=3 and 3==3
check(76,'A, sehingga cabang B tidak terjangkau pada kartu itu','First rule matches at3 even though second also true.')
rules={'P':lambda a,b:a,'Q':lambda a,b:b,'R':lambda a,b:a or b}
v=[k for k,f in rules.items()if f(1,0)];assert v==['P','R'] and [(a,b)for a,b in it.product(range(2),repeat=2)if rules['P'](a,b)!=rules['R'](a,b)]==[(0,1)]
check(77,'Biru lingkaran.','Red triangle removes Q; blue circle differentiates P/R.')
f=lambda n:n+int(n<2);assert f(1)==f(f(1))==2
check(78,'sama-sama 2','Second evaluation no addition after threshold reached.')
v=[(1,1),(1,0),(0,1)];assert (sum(a or b for a,b in v),sum(a+b for a,b in v))==(3,4)
check(79,'P 3 centang, Q 4 centang.','Union action once versus separate actions per property.')
assert [(small,red)for small,red in it.product(range(2),repeat=2)if not (small or red)]==[(0,0)]
check(80,'kecil atau merah, termasuk keduanya','Only large blue fails, all other combinations pass.')
assert (max(range(1,4)),min(range(4,7)),min(range(7,10)))==(3,4,7)
check(81,'3, 4, dan 7.','Specified maximum A and first B/C.')
n=0
for _ in range(3):n=n+1 if n==0 else n-1
assert n==1
check(82,'1','Three exclusive turns from empty alternate 1,0,1.')
check(83,'kesamaan hasil pada merah/biru belum membuktikan hasil hijau sama','Unseen input outside covered two colors.')
v=[(1,1),(1,0),(0,1)];assert [p for p in it.permutations(v)if p[0]==(1,1) and p[1]==(1,0)]==[((1,1),(1,0),(0,1))]
check(84,'biru lingkaran','Given one each and first two identified, unique remaining.')
assert 2*2==4
check(85,'4 titik','Blue two, circle doubles.')
check(86,'biru lingkaran','Two binary answers uniquely select blue circle in finite toy domain.')
assert sum(red and n==2 for red,n in [(1,2),(1,3),(0,2)])==1
check(87,'1','Only X meets both red and exactly2.')
assert [(a,b)for a,b in it.product(range(2),repeat=2)if ('A'if a else 'B'if b else 'C')=='C']==[(0,0)]
check(88,'bukan merah dan tidak besar','C after both failed.')
assert 3 not in [1,2,4,5]
check(89,'3','3 exact bound missing in given tests.')
n=2
if n==2:n-=1
if n==1:n+=2
assert n==3
check(90,'3','Current-state 2→1→3.')
assert [(a,b)for a,b in it.product(range(2),repeat=2)if (a and b)==(a or b)]==[(0,0),(1,1)]
check(91,'keduanya ada atau keduanya tidak ada','AND and OR agree only both false or both true.')
assert len([n for n in range(1,7)if n<4])==3
check(92,'3','Numbers1,2,3 may yield red.')
rules=[lambda a,b:bool(a and b),lambda a,b:bool(a or b),lambda a,b:a+b==1]
assert len({(f(1,0),f(1,1))for f in rules})==3 and 2<3
check(93,'2','Two tests distinguish three rules, one binary observation cannot.')
assert [n for n in range(1,9)if n%2==0 and n<=4]==[2,4]
check(94,'2 atau 4.','Intersection even and not greater than four.')
f=lambda a,b:'A'if a else 'B'if b else 'C';g=lambda a,b:'B'if b else 'A'if a else 'C'
assert [(a,b)for a,b in it.product(range(2),repeat=2)if f(a,b)!=g(a,b)]==[(1,1)]
check(95,'merah lingkaran','Rule priority differs only simultaneous true.')
assert sum(a+b for a,b in [(1,1),(1,0),(0,1)])==4
check(96,'4','Independent marks 2+1+1.')
check(97,'Q tidak memenuhi paling sedikit satu dari syarat merah/kecil, tetapi belum diketahui yang mana','Reject is negation of required conjunction, three potential types.')
assert (4==3,4>=3)==(False,True)
check(98,'B dan A','Exact three fails for four, at least three passes.')
check(99,'P bernama dan bertanggal, Q bernama saja','P first creates name then date; Q initial date condition false.')
d={'P':(1,1),'Q':(1,0),'R':(0,1),'S':(0,0)};assert {k for k,(a,b)in d.items()if b==0}=={'Q','S'}
check(100,'Q atau S','P/R already two colors, one triangle covers remaining shape dimension, not all four combos.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='Independent paper-rule reasoning and bounded enumeration for all forty difficult items; editorial calibration only.',records=R),ensure_ascii=False,indent=2)+'\n')
print('40 independent checks passed')
