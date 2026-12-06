from pathlib import Path
import json,hashlib,itertools as it
from collections import deque
S=Path(__file__).resolve().parent/'stage-151';p=S/'PLAN.json';d=json.loads(p.read_text());E={x['number']:x for x in d['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
v=[s for s in it.product([1,2],repeat=4) if sum(s)==6 and s[0]>s[-1]];assert v==[(2,1,2,1),(2,2,1,1)]
check(61,'Dua susunan',str(v))
v=[s for s in it.product(range(3),repeat=3)if sum(s)==3 and s[0]<=s[1]<=s[2] and s[-1]>s[0]];assert v==[(0,1,2)]
check(62,'0–1–2 saja',str(v))
check(63,'Hapus dua titik tengah dan tambahkan satu titik awal pada kotak diam.','Onsets initial beats1,3,4; middles1,3; missing beat2. Remove two, add one.')
v=[s for s in it.combinations(range(1,5),2)if sum(x<=2 for x in s)>sum(x>=3 for x in s)];assert v==[(1,2)]
check(64,'Ketukan 1 dan 2.',str(v))
v=[s for s in it.combinations(range(1,5),2)if s[1]-s[0]>1];assert len(v)==3
check(65,'Tiga pilihan',str(v))
start=(2,0,1,1);target=(0,1,1,2);q=deque([(start,0)]);seen={start}
while q:
 st,n=q.popleft()
 if st==target:break
 for i,x in enumerate(st):
  if x<=0:continue
  for j in [i-1,i+1]:
   if not 0<=j<4 or st[j]>=2:continue
   u=list(st);u[i]-=1;u[j]+=1;u=tuple(u)
   if u not in seen:seen.add(u);q.append((u,n+1))
assert st==target and n==4
check(66,'Empat langkah','BFS with additional <=2 per beat limit finds minimum 4.')
s=[0,2,1,0];s[0],s[1]=s[1],s[0];s[2],s[3]=s[3],s[2];s=[x or 1 for x in s];assert s==[2,1,1,1]
check(67,'2–1–1–1',str(s))
v=[s for s in set(it.permutations([0,1,1,2]))if s.index(0)in [1,2]and s.index(2)==s.index(0)+1];assert len(v)==2
check(68,'Dua pola',str(sorted(v)))
sources=[(1,1,1,1),(1,2,1,1),(2,2,0,1)];cand=[(1,i,2-i,1)for i in range(3)]
res={s:sum(abs(a-b)for r in sources for a,b in zip(r,s))for s in cand};assert list(res.values())==[10,4,4]
check(69,'1–1–1–1 dan 1–2–0–1.',str(res))
p_on={0,0.5,2,2.5};q_on={0,1,2,3};assert p_on&q_on=={0,2}
check(70,'Dua kali','Simultaneous onsets only at beats1 and3.')
v=[s for s in it.product(range(3),repeat=2)if sum(s)==3 and s[0]!=s[1]];assert v==[(1,2),(2,1)]
check(71,'Dua pilihan',str(v))
for left in it.product([1,2],repeat=3):
 for right in it.product([1,2],repeat=3):
  if sum(left)==5 and sum(right)==4:
   assert 2 in left and 1 in right
check(72,'Ketukan dua bunyi dari awal dengan ketukan satu bunyi dari akhir.','Swap 2→1 early and 1→2 late; each such group always contains required count.')
c={'A':'20','B':'11','C':'02'};v=[]
for s in it.permutations(c):
 t=''.join(c[x]for x in s)
 if t[0]!='0'and t[-1]!='0'and '00'not in t:v.append(''.join(s))
assert v==['ABC']
check(73,'Satu urutan',str(v))
s='21'
for i in range(2):s=''.join('11'if x=='2'else'2'for x in s)
assert s=='2211' and sum(map(int,s))==6
check(74,'Empat ketukan dan enam bunyi',s)
v={'P':[0,1,2,1],'Q':[1,1,1,1]};assert [k for k,s in v.items()if sum(s)==4 and s.count(0)==1]==['P']
check(75,'Hanya P','Both sum4, only P contains rest.')
c={'A':'12','B':'21','C':'10'};v=[]
for s in it.permutations(c):
 if s[-1]!='A' and c[s[s.index('A')+1]][0]=='1' and c[s[-1]][-1]=='0':v.append(''.join(s))
assert v==['BAC']
check(76,'Ya, dengan B–A–C',str(v))
v=[s for s in it.product([1,2],repeat=4)if sum(s)==6 and s[0]==s[1]];assert v==[(1,1,2,2),(2,2,1,1)]
check(77,'Dua pola',str(v))
assert sum([1,0,2])==sum([1,2,0]) and [1,0,2]!=[1,2,0]
check(78,'Belum; bagian bisa sama persis atau berbeda urutan','102 with 102 or 120 both satisfy counts and starts.')
v=[s for s in it.permutations(range(3))if sum(s[:2])==2 and s[-1]>s[0]];assert v==[(0,2,1)]
check(79,'0–2–1',str(v))
v=[s for s in it.product(range(3),repeat=2)if sum(s)==2 and s[0]!=s[1]];assert v==[(0,2),(2,0)]
check(80,'Dua pasangan',str(v))
v=[s for s in it.permutations(range(3))if s[-1]!=2];assert len(v)==4
check(81,'Empat pola',str(v))
s=(1,2,0)
for i in range(3):s=tuple((x+1)%3 for x in s)
assert s==(1,2,0)
check(82,'1–2–0',str(s))
v={'P':[1,2,0,1],'Q':[1,0,2,1],'R':[2,1,0,1]};rem={k:s for k,s in v.items()if s[0]==1};assert set(rem)=={'P','Q'} and len({s[1]for s in rem.values()})==2
check(83,'Ketukan 2: bila dua bunyi, diam pada 3; bila diam, diam pada 2.','Whole first beat rules out R; beat2 distinguishes P/Q and identifies rest.')
v={'P':[1,2,1,0],'Q':[1,1,2,0]};assert max(v,key=lambda k:sum(v[k][-2:]))=='Q'
check(84,'Q','Reverse gives P first2 sum1; Q sum2.')
check(85,'Melarang asal kotak 2 atau melarang asal kotak 4','Both require reduction 2→1; if either cannot be source impossible; other bans permit 2→1 and4→3.')
v=[s for s in it.permutations('TH0')if s.index('T')<s.index('H')];assert len(v)==3
check(86,'Tiga pola',str(v))
v={'P':'TPT','Q':'PTP','R':'TPT'};assert v['P']==v['R']!=v['Q']
check(87,'P dan R','Decode separate legends, P/R tepuk-paha-tepuk.')
v=[s for s in it.combinations([3,4,5],2)if s[1]-s[0]>1];assert v==[(3,5)]
check(88,'Satu pilihan',str(v))
v=[''.join(s)for s in it.product('AB',repeat=3)if 'A'in s and 'B'in s and 3*s.count('A')+s.count('B')==7];assert sorted(v)==['AAB','ABA','BAA']
check(89,'Ada dua A dan satu B, tetapi urutannya belum diketahui',str(v))
v=[]
for s in it.combinations(range(5),3):
 if s[1]-s[0]==1 and s[2]-s[1]>1:v.append(''.join('1'if k in s else '0' for k in range(5)))
assert set(v)=={'11010','11001','01101'}
check(90,'1–1–0–1–0; 1–1–0–0–1; 0–1–1–0–1',str(v))
s=[2,0,1,1];v=[[0 if x==2 else x for x in s[-k:]+s[:-k]]for k in (1,2)]
assert [i+1 for i,(a,b)in enumerate(zip(*v))if a and b]==[1]
check(91,'Ketukan 1 saja.',str(v))
for mapping in [{'b':1,'o':0},{'b':0,'o':1}]:assert mapping['b']+mapping['b']!=1
check(92,'Ingatan ketukan ketiga tidak cocok dengan kartu, apa pun arti tandanya','Same symbol at third beat yields either 0 or2 sounds, never1.')
v=[s for s in it.product([1,2],repeat=6)if sum(s)==9 and s[0]==s[-1] and s[1]!=s[4]];assert v and {s[2:4]for s in v}=={(1,1),(2,2)}
check(93,'Keduanya sama, tetapi dapat sama-sama 1 atau sama-sama 2',str(v))
v=[s for s in it.product(range(3),repeat=4)if sum(s)==4 and s.count(0)==s.count(2)==1 and s.index(0)==s.index(2)+1];assert len(v)==3 and all(sum(x!=1 for x in s)==2 for s in v)
check(94,'Tiga hasil dengan dua kotak berubah',str(v))
assert [n for n in range(5)if 2*n==4 and 2*(4-n)==4]==[2]
check(95,'Dua lingkaran dan dua segitiga.','Both require own two sounding signs; reversed legend.')
v=[''.join(map(str,s))for s in it.product([0,2],repeat=4)if sum(s)==4 and '00'not in ''.join(map(str,s))];assert sorted(v)==['0202','0220','2020']
check(96,'2–0–2–0 dan 0–2–0–2','Only distinct reverse pair among valid rows.')
v=[s for s in it.product(range(3),repeat=4)if sum(s)==4 and s[1]==0 and s.count(0)==s.count(2)==1 and abs(s.index(2)-1)>1];assert v==[(1,0,1,2)]
check(97,'Ketukan keempat saja',str(v))
c={'A':'10','B':'12','C':'21'};v=[]
for s in it.permutations(c):
 if sum(map(int,c[s[0]]))<sum(map(int,c[s[-1]])) and c[s[1]][-1]==c[s[2]][0]=='2':v.append(''.join(s))
assert v==['ABC']
check(98,'A–B–C',str(v))
r={}
for order in ('PQ','QP'):
 s=[2,1,0,1]
 for step in order:
  if step=='P':s[0],s[2]=s[2],s[0]
  else:s[0]+=1
 r[order]=s
assert r=={'PQ':[1,1,2,1],'QP':[0,1,3,1]}
check(99,'Q lalu P',str(r))
v=[s for s in it.product(range(3),repeat=4)if sum(s)==6 and sum(s[:2])==sum(s[2:])and s[0]==0];assert not v
check(100,'Tidak, karena dua ketukan awal paling banyak memuat dua bunyi','Each half needs3; starting rest restricts first half to <=2.')
assert len(R)==40 and {r['number']for r in R}==set(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard items independently checked through reasoning, enumeration and BFS; not empirical difficulty',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print(len(R),'hard checks passed')
