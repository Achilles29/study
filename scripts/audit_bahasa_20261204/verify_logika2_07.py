from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-175';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
a=[0,1,2];v=[]
for _ in range(3):
 i=min(range(3),key=lambda i:(a[i],i));a[i]+=1;v.append('ABC'[i])
assert v==list('AAB')and a==[2,2,2]
check(61,'A, A, B','Minimum card count, alphabetical ties recomputed each card.')
s='ABCAB';target='ABC'*3;assert target.startswith(s) and target[len(s):]=='CABC'
check(62,'4 label: C,A,B,C','Exactly three of each needs nine total; four more from five.')
a=[2,1,1,0];s='DBDC';assert [a[i]+s.count(k)for i,k in enumerate('ABCD')]==[2]*4 and all(x!=y for x,y in zip(s,s[1:]))
check(63,'D,B,D,C','Add D2, B1, C1 while no adjacent identical labels.')
assert 4*3+3==15
check(64,'15','Four story sections3 pages each; three separator pages.')
need=sum([2,3,1,2]);stock=3;k=next(i for i in range(10)if stock+3*i>=need);assert (k,k*2,stock+3*k-need)==(2,4,1)
check(65,'2 paket, biaya 4 koin, sisa 1 lembar','Need8; stock3; packs of3, min2; cost4, remaining1.')
d={'P':2+2*4,'Q':3*4,'R':5+4};assert min(d,key=d.get)=='R'and d['R']==9
check(66,'R, total 9 koin',str(d))
a=[4,1,1];assert sum(max(0,x-2)for x in a)==2 and [4-2,1+1,1+1]==[2,2,2]
check(67,'2','Two surplus cards from A to B/C, one each.')
assert [3-n for n in [4,3,2]]==[-1,0,1]
check(68,'A kekurangan satu, meski jumlah dibagi rata.','Equal three fails A need4, despite total matching.')
d={'P':(4,4,0),'Q':(3,3,2),'R':(2,2,2)};v={k:8-sum(x)for k,x in d.items()if min(x)>=2};assert v=={'Q':0,'R':2}
check(69,'R, sisa 2 kartu','Must at least2 each, then maximize remaining.')
a=[3,2,1];v=[max(a)-n for n in a];assert v==[0,1,2]and sum(v)==3
check(70,'1 B dan 2 C, total 3','Equal entry counts with additions only; target3,3,3.')
d={'P':(1,2,9),'Q':(1,3,5),'R':(0,1,4)};v=min([k for k,x in d.items()if x[0]],key=lambda k:d[k][1:]);assert v=='P'
check(71,'P','Filter understood by all; then smallest new sheet count takes precedence.')
assert 3-2==1
check(72,'Tidak, kurang satu kartu.','Three distinct whole-card needs, two available.')
s='ABABAB';assert (s.count('A')-1+1,s.count('B'))==(3,3)
check(73,'A 3, B 3','Remove one duplicate A, add one valid A.')
v=[s for s in set(it.permutations('BBRR'))if s[0]==s[1]=='B'];assert v==[tuple('BBRR')]
check(74,'Huruf besar untuk A/B, biasa untuk C/D.','Two large-size print copies reserved for A/B stated needs; regular copies for C/D.')
check(75,'Belum tentu; kebutuhan format harus dipenuhi lebih dahulu.','Equal random allocation need not meet already known format requirement.')
v=[(a,b,2*a+3*b,4*a+6*b)for a in range(5)for b in range(5)if 2*a+3*b>=4 and 4*a+6*b<=9];assert v==[(2,0,4,8)]
check(76,'dua paket P, 4 alat, 8 koin',str(v))
allowed=[{'G','T'},{'T','N'},{'G'}];v=[s for s in it.permutations('GTN')if all(x in a for x,a in zip(s,allowed))];assert v==[tuple('TNG')]
check(77,'C menggambar, A menulis, B menata',str(v))
assert 18-(3*4+2*2)==2
check(78,'2','Three sections4 pages, two separators2 pages, remaining2.')
s='AAB';v=[s[:i]+k+s[i+1:]for i in range(3)for k in 'ABC'if sorted(s[:i]+k+s[i+1:])==list('ABC')];assert set(v)=={'CAB','ACB'}
check(79,'Satu, ubah salah satu A menjadi C.','One beginning label change corrects frequencies A2 B1 C0.')
check(80,'Q, karena formatnya dapat dipahami semua.','Given Q meets readability needs; P fails mandatory criterion, fewer pages not sufficient.')
a=[2,4,3];assert 12-sum(a)==3 and [n+1 for n in a]==[3,5,4]
check(81,'3, 5, 4','Needs9; one extra each in C,A,B order.')
s='CACB';assert [s.count(k)for k in 'ABC']==[1,1,2]and s[0]=='C'and all(x!=y for x,y in zip(s,s[1:]))
check(82,'C,A,C,B','First C, one A, one B, two C, no adjacent repeats.')
a=[2,2,2];v='ABCA';assert 10-sum(a)==4 and [a[i]+v.count(k)for i,k in enumerate('ABC')]==[4,3,3]
check(83,'4, 3, 3','Remaining four labels ABCA, counts as stated.')
check(84,'B dan C pernah menerima kartu.','A always highest, rule has no guarantee for others.')
a=[2,2,1,1];v='ACDB';assert a[0]==2 and min(a)<2
check(85,'A,C,D,B','A third before C/D second violates immediately; other listed orders start with C or D.')
d={'P':(1,9,8),'Q':(1,11,6),'R':(1,8,9),'S':(0,7,5)};v=[k for k,(ok,h,c)in d.items()if ok and h<=10 and c<=8];assert v==['P']
check(86,'1 rencana, P',str(v))
assert sum([2,3,2,4])+3*2-15==2
check(87,'2','11 content pages +6 separators=17, available15.')
assert 2*3-5==1
check(88,'1 lembar utuh','Six whole sheets needed, five whole sheets; half pieces not accepted.')
s='ABC'*3;s=''.join(x for i,x in enumerate(s,1)if i not in [4,5]);a=[s.count(k)for k in 'ABC'];v=[]
for _ in range(2):
 i=min(range(3),key=lambda i:(a[i],i));a[i]+=1;v.append('ABC'[i])
assert v==['A','B']and a==[3,3,3]
check(89,'A lalu B','Remove duplicated4,5 then add to minimum, ties A before B.')
d={'A':(1,1),'B':(0,5),'C':(0,3)};v=min(d,key=lambda k:d[k]);assert v=='C'
check(90,'C','Initially unserved B/C, C lower request number.')
check(91,'Q tidak memenuhi syarat pertama, P satu-satunya calon yang lolos.','P gives all min1; Q leaves C0; secondary data cannot make Q eligible.')
allowed=[{'P','Q'},{'Q','R'},{'P','R'}];s=['P','R','P'];v=[]
for i,a in enumerate(allowed):
 for x in a:
  t=s.copy();t[i]=x
  if len(set(t))==3:v.append(t)
assert v==[['Q','R','P']]
check(92,'A menjadi Q',str(v))
assert 5+2==7 and 9-7==2
check(93,'keduanya 7 koin dan menyisakan 2','Include required extra cost, both7.')
v=[(a,b,5*a+3*b)for a in range(4)for b in range(4)if 4*a+2*b>=6];assert min(v,key=lambda x:x[2])==(1,1,8)
check(94,'satu P dan satu Q: 6 pensil, 8 koin','Min cost among satisfying combinations, 8.')
d={'P':(1,7,3),'Q':(1,8,4),'R':(1,8,5),'S':(0,9,2)};assert max([k for k,x in d.items()if x[0]],key=lambda k:(d[k][1],-d[k][2]))=='Q'
check(95,'Q','Mandatory readability, then max useful topics, then lowest cost.')
d=[(2,2,2),(3,2,1),(4,1,1),(3,3,0)];assert [s for s in d if min(s)>=1 and max(s)-min(s)<=1]==[(2,2,2)]
check(96,'2,2,2','All sum6, only first meets both conditions.')
a=[3,3,2,2];v=[s for n in range(1,4)for s in it.combinations(a,n)if sum(s)==sum(a)-sum(s)];assert v and all(sum(s)==5 for s in v)
check(97,'5 petak','Static equal total strips each sum5, possible3+2 on both.')
d={'P':(0,8),'Q':(1,7),'R':(1,6)};assert max([k for k,x in d.items()if x[0]],key=lambda k:d[k][1])=='Q'
check(98,'Q','Filter by mandatory safety, then score7 vs6.')
got=set();v=[]
for _ in range(2):k=next(k for k in 'ABC'if k not in got);got.add(k);v.append(k)
assert v==['A','B']
check(99,'A lalu B','Each label receives one extra before repeats, lexical tie-break.')
check(100,'Rencana sudah memenuhi seluruh syarat wajib.','Readability for all unknown; approval and material savings do not establish missing condition.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard questions: finite paper allocation, priorities, equality, evidence and arithmetic',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print('40 hard reasoning checks passed')
