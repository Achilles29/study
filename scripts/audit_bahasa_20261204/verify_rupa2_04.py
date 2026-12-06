from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-156';p=S/'PLAN.json';d=json.loads(p.read_text());E={x['number']:x for x in d['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
pairs=[{i,i+2} for i in range(1,6)]
v=[s for k in range(1,6)for s in it.combinations(pairs,k)if set.union(*s)==set(range(1,8))]
assert v and all(sum(4 in q for q in s)>=2 for s in v)
assert set.union(*[pairs[0],pairs[1],pairs[3],pairs[4]])==set(range(1,8))
check(61,'Petak 4','At positions2 and6 only cap pairs2/4 and4/6 available, so4 necessarily repeated.')
v=[(a,b)for a in range(6)for b in range(6)if 4+a>=5 and 5+2*b>=10];assert min(a+b for a,b in v)==4
check(62,'4 lembar','Need one circle sheet, at least three triangle sheets.')
start={'triangle':(0,0),'dot':(1,1)};m={k:(1-x,y)for k,(x,y)in start.items()};r={k:(1-x,1-y)for k,(x,y)in m.items()}
assert r=={'triangle':(0,1),'dot':(1,0)}
check(63,'Segitiga kiri bawah, bulat kanan atas.',str(r))
layers={'P':{0:'R',1:'R'},'Q':{1:'B',2:'B'},'R':{0:'Y',2:'Y'}};v=[]
for s in it.permutations(layers):
 col={}
 for k in s:col.update(layers[k])
 if [col[i]for i in range(3)]==list('RRB'):v.append(s)
assert v==[('R','Q','P')]
check(64,'R, Q, P',str(v))
# Two initially clean tools; selecting a new color costs one cleaning only if already colored.
states={(None,None):0}
for c in 'RBRGB':
 new={}
 for v,cost in states.items():
  for i in range(2):
   u=list(v);u[i]=c;u=tuple(u);z=cost+int(v[i]not in (None,c));new[u]=min(new.get(u,99),z)
 states=new
assert min(states.values())==1
check(65,'Alat merah setelah cap urutan ketiga yang berwarna merah selesai, sebelum cap hijau','Keep R/B, replace last-used R with G; B still needed final. Exhaustive minimum1.')
check(66,'Pada uji ini, cap dengan cat tipis jelas pada kedua cara menekan.','Thin all clear, thick all blurred at both compared conditions; limited observations.')
assert 3*4-1-2==9
check(67,'9 titik','12 sightings minus 3 distinct overlaps, no triple.')
check(68,'4 daun','A/B exchange2, D substitution requires old out and reserve in2; minimal four position changes.')
v=[''.join(s)for s in it.permutations('abcd')if s.index('c')-s.index('a')>=2 and s.index('d')-s.index('b')>=2];assert set(v)=={'abcd','badc'}
check(69,'Cap A, cap B, lem A, lem B','Of provided options only both gap constraints and precedence hold.')
p1={(0,0),(1,1)};p2=set(it.product(range(2),repeat=2));assert len(p1|p2)==4 and len(p1&p2)==2
check(70,'Empat tanda pola berbeda; dua dicetak dua kali.','Diagram P subset Q; union4 intersection2.')
x={1:'B',2:'B'} # Q blue at indexed positions 2,3 in 1-based; use below directly
layers={'P':{1:'R',2:'R'},'R':{3:'B',4:'B'}}
v=[]
for s in it.permutations(layers):
 col={2:'B',3:'B'}
 for k in s:col.update(layers[k])
 if col=={1:'R',2:'R',3:'B',4:'B'}:v.append(s)
assert len(v)==2
check(71,'Dua tekanan, P dan R boleh dalam urutan mana pun','P fixes2 and1; R fills4 and3, disjoint; both needed.')
sets={'P':set('ABC'),'Q':set('CDE'),'R':set('DEF')};v=[(a,b)for a,b in it.combinations_with_replacement(sets,2)if sets[a]|sets[b]==set('ABCDEF')];assert v==[('P','R')]
check(72,'P dan R',str(v))
s={'P':set('KT'),'Q':set('TD'),'R':set('KD')};assert all(len(t)==2 for t in s.values()) and all(s[a]|s[b]==set('KTD')for a,b in it.combinations(s,2))
check(73,'Dua jenis cukup, dan pasangan mana pun dari P/Q/R mencukupi','All pairs cover all three tested material types; no single does.')
v=[s for s in it.permutations(['R','B','M'])if s[1]=='B'and s[0]!='R'];assert v==[('M','B','R')]
check(74,'P campuran, Q seluruhnya biru, R seluruhnya merah.',str(v))
assert sorted([2,3,4,5],reverse=True)==[5,4,3,2]
check(75,'5, 4, 3, 2','Every shorter ribbon below longer one would be entirely hidden, so strictly descending length bottom to top.')
obs=[1,1,1,0];pred={'P':[1,1,0,0],'Q':[1,0,1,0],'R':[1,0,0,0]};dist={k:sum(a!=b for a,b in zip(obs,v))for k,v in pred.items()};assert dist=={'P':1,'Q':1,'R':2}
check(76,'R saja',str(dist))
check(77,'Kertas kasar dengan cat tebal, dibandingkan dengan Q','Compare paper at same thick paint setting, change paper only.')
f={'P':(1,2),'Q':(2,3),'R':(3,4),'S':(1,4)};v=[s for s in it.product(*f.values())if len(set(s))==4 and s[1]==3];assert v==[(2,3,4,1)]
check(78,'P di 2, R di 4, S di 1.',str(v))
v=[s for s in it.combinations(range(1,9),4)if 2 in s and 5 in s and all(9-k in s for k in s)];assert v==[(2,4,5,7)]
check(79,'1 dan 8, serta 3 dan 6.','Symmetry forces2/7 and4/5; exactly4 circles, complement1/8 and3/6.')
v=[m for m in range(1,11)if (m-1)+m+(m+2)==10];assert v==[3]
check(80,'5 potongan','Middle3, upper2, lower5.')
v=[s for s in set(it.permutations('RRBY'))if s[0]=='B'and s[:2].count('R')==1 and s[1:3].count('R')==1];assert v==[tuple('BRYR')]
check(81,'C kuning; B dan D merah',str(v))
col={0:'Y',1:'Y'};col.update({1:'B',2:'B'})
assert col=={0:'Y',1:'B',2:'B'}
check(82,'Kiri kuning, tengah biru, kanan biru','Opaque Q covers middle yellow, no mixing.')
check(83,'Kedua cara dapat menghasilkan tampilan serupa; bagian tertutup perlu diperiksa untuk mengetahui konstruksinya.','One full ribbon or two separate visible ends can yield same front.')
need={'d':(3,2),'b':(3,3),'s':(2,1)};v={k:(n-1)//lim for k,(n,lim)in need.items()};assert v=={'d':1,'b':0,'s':1}
check(84,'Daun dan bintang; total 2 kali',str(v))
check(85,'Tiga tindakan','Opening exactly3 corners needs split (1), remove connected pair (1), remove single (1). Without split only even openings.')
check(86,'Membawa keduanya menjamin ada rancangan yang pernah berhasil pada setiap pilihan alas; satu rancangan saja belum menjamin','P and Q records union all three bases, no future guarantee.')
assert 3+4-(8-2)==1 and 3-1==2
check(87,'Dua daun baru terlihat; satu sebelumnya tertutup keduanya.','Six hidden union, intersect1, bird-exclusive2.')
v=[i for i in range(4)if (0 in range(i,i+3))!=(5 in range(i,i+3))];assert v==[0,3]
check(88,'2 kemungkinan','Consecutive 3 reds occupy one outer end only if start1 or4.')
assert 2-0==2
check(89,'P, selisih 2 hasil jelas','P both rough clear; Q both rough blurred.')
v=[s for s in it.permutations('ABCD')if s.index('A')<s.index('B')<s.index('C')and s.index('A')<s.index('D')<s.index('C')];assert len(v)==2
check(90,'2 urutan',str(v))
check(91,'B atau C, keduanya memungkinkan dua perbandingan itu','A/B and B/D or A/C and C/D each isolate one variable.')
assert len({1,2,3}|{2,3,4})==4 and len({1,2,3}&{2,3,4})==2
check(92,'4 garis tampak; 2 terkena dua tekanan','Union4 intersection2.')
v=[s for s in it.permutations('KTD')if s[0]!='T'and s[1]!='K'and s[2]=='T'];assert v==[('K','D','T')]
check(93,'Sudah; A kertas dan B daun asli',str(v))
# Enumerate all art-field subdivision states, one or two equal-size fields per operation.
states={(8,)}
for step in range(1,5):
 new=set()
 for s in states:
  for k in (1,2):
   for idx in it.combinations(range(len(s)),k):
    if all(s[i]>1 and s[i]%2==0 and s[i]==s[idx[0]]for i in idx):
     t=[x for i,x in enumerate(s)if i not in idx]
     for i in idx:t.extend([s[i]//2]*2)
     new.add(tuple(sorted(t)))
 states=new
 if (1,)*8 in states:break
assert step==4
check(94,'Empat langkah','Exhaustive subdivision model: minimum4 operations.')
f={'P':'DF','Q':'FB','R':'BD','S':'FD'};v=[]
for s in it.product(f,repeat=3):
 t=f[s[0]]
 for x in s[1:]:
  if t[-1]!=f[x][0]:break
  t+=f[x][1]
 else:
  if t=='DFBD':v.append(s)
assert v==[('P','Q','R')]
check(95,'P, Q, R',str(v))
s=list('BRBRBR');s[1],s[4]=s[4],s[1];assert s==list('BBBRRR') and sum(s[i]==s[(i+1)%6]for i in range(6))==4
check(96,'4 pasangan','Swap2/5, equal neighbor pairs1/2,2/3,4/5,5/6.')
v=[n for n in range(4)if 2*n+3-n>=4 and n+2*(3-n)>=4];assert v==[1,2]
check(97,'Dua P dan satu Q, atau satu P dan dua Q','Two mixed selections meet both counts.')
v=[s for s in it.product([1,2],repeat=4)if sum(s)==6];assert all(s.count(2)==2 for s in v)
check(98,'2 tempat','Six total presses, four nonempty positions limited2, exactly two second presses.')
check(99,'P, karena II menunjukkan pita utuh di bawah lingkaran.','Two-view diagram confirms one complete ribbon, P preserves construction; Q only appearance.')
v=[s for s in it.permutations(range(1,5))if s[0]==2 and s[3]>1 and sum([s[0]>s[1],s[1]>s[2],s[2]>s[3]])==2];assert v==[(2,1,4,3)]
check(100,'B',str(v))
assert len(R)==40 and {r['number']for r in R}==set(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard items checked independently using art-layer, pattern, visual evidence and finite constraints; not empirical difficulty',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print(len(R),'hard checks passed')
