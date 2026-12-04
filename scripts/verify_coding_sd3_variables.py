"""Independent finite state simulations and searches; no author-script import."""
import pathlib,csv,itertools,collections,json
ROOT=pathlib.Path(__file__).resolve().parents[1] if pathlib.Path(__file__).parent.name=='scripts' else pathlib.Path('/www/wwwroot/study')
P=ROOT/'docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/04-variabel-dan-keadaan-program/impor.csv';rows=list(csv.DictReader(P.open(encoding='utf-8-sig')));checks=[]
def ans(n):r=rows[n-1];return r[r['kunci'].lower()]
def test(n,expected):assert ans(n)==expected,(n,ans(n),expected);checks.append(n)
a,b=3,5;a=a+b;b=a-b;a=a-b;test(61,f'A {a}, B {b}')
score=stars=0;lives=2;processed=0
for event in ['S','F','S','S','F','S']:
 if lives==0:break
 processed+=1
 if event=='S':
  score+=2
  if score==4:stars+=1
 else:score=0;lives-=1
a=(score,lives,stars);assert processed==5;test(62,f'skor {a[0]}, nyawa {a[1]}, bintang {a[2]}')
p=4
if p<6:p+=3
if p>6:p-=2
q=4
if q<6:q+=3
elif q>6:q-=2
test(63,f'P {p}, Q {q}')
v=0;resets=0
for _ in range(3):
 v+=2
 if v>=5:v=1;resets+=1
assert v==1 and resets==1;test(64,'nilai akhir 1; pengisian menjadi 1 sekali')
v=maximum=3
for change in [4,-5,6,-2]:v+=change;maximum=max(maximum,v)
test(65,f'skor {v}, terbesar {maximum}')
solutions=[(x,y)for x in range(1,5)for y in range(1,5)if(9-x+y,3+x-y)==(6,6)];assert solutions==[(4,1)];test(66,'4 pergi, 1 kembali')
actual=(6-2,4+2);reported=(6-2,4);assert actual==(4,6)and actual[1]-reported[1]==2;test(67,'tambahkan B dua menjadi 6; bukunya berpindah, catatan tujuan belum diperbarui')
colors=['merah','hijau','biru'];state='biru';history=[]
for op in ['L','L','R','L','L']:state='merah'if op=='R'else colors[(colors.index(state)+1)%3];history.append(state)
test(68,f'{state}; merah muncul dua kali');assert history.count('merah')==2
p=min(10,9+4)-4;q=min(10,9-4+4);test(69,f'P {p}, Q {q}')
p=q=2;temp=p
for _ in range(3):p+=temp;q*=2
test(70,f'P {p}, Q {q}')
possible=[v for v in range(9)if max(0,v-3)+2>=5];test(71,str(min(possible)))
total=0
for _ in range(3):
 per=0
 for _ in range(2):per+=1;total+=1
test(72,f'putaran {per}, total {total}')
a,b,c=2,5,7;a=b;b=c;c=a;p=(a,b,c)
a,b,c=2,5,7;t=a;a=b;b=c;c=t;q=(a,b,c)
assert p==(5,7,5)and q==(5,7,2);test(73,'hanya Q sesuai; P berakhir 5, 7, 5 karena nilai awal A terhapus')
v=2;history=[]
for _ in range(3):v=2*v-1;history.append(v)
test(74,', '.join(map(str,history)))
r='A';s='B'
for _ in range(3):r+=s;s+='B'
test(75,f'R {len(r)} huruf, S {len(s)} huruf')
on=False;score=0
for _ in range(5):on=not on;score+=2 if on else 1
assert on;test(76,f'menyala, {score} poin')
outputs={old:5 for old in [2,8]};assert len(set(outputs.values()))==1;test(77,'dua angka awal berbeda sudah menghasilkan isi terbaru sama, sehingga informasi awal tidak lagi tersedia di X')
events=[7,7,4,7];p=0;prev=None;seen=set()
for event in events:
 if event!=prev:p+=1
 prev=event;seen.add(event)
test(78,f'P {p}, Q {len(seen)}')
possible=[v for v in range(9)if min(v+3,7)==7];test(79,f'{len(possible)} kemungkinan, paling kecil {min(possible)}')
assert all((v+2)*2==v*2+4 for v in range(11));test(80,'hasilnya selalu sama; dua tambahan masing-masing 2 pada penggandaan P setara tambahan 4 pada Q')
qty=4;cost=0;correct=0
for _ in range(3):qty-=1;cost=2;correct+=2
assert(qty,cost,correct)==(1,2,6);test(81,'sisa 1, biaya 2; ganti “biaya menjadi 2” dengan “biaya ditambah 2”')
p=q=0;np=nq=0
for _ in range(3):
 np+=1;p+=int(np>=2)
 q+=int(nq>=2);nq+=1
test(82,f'P {p}, Q {q}')
flag=False;gifts=0
for value in [2,5,1,6]:
 if value>=4 and not flag:gifts+=1;flag=True
assert flag and gifts==1;test(83,'1 hadiah, sudah')
board=4;copies=[board,board]
for copy in copies:board=copy+1
test(84,f'akhir {board}, kurang {4+2-board} dari tujuan 6')
a,b=3,7;transfers=0
for _ in range(4):
 if a<b:a+=1;b-=1;transfers+=1
assert transfers==2;test(85,'A 5, B 5; dua pemindahan')
results=set()
for ops in itertools.permutations('ABC'):
 v=3
 for op in ops:v={'A':lambda x:x+2,'B':lambda x:x+3,'C':lambda x:4}[op](v)
 results.add(v)
assert results=={4,6,7,9};test(86,'8')
possible=[(a,b)for a in range(2,10)for b in range(10)if a+b==9 and a-2==2*(b+2)];assert possible==[(8,1)];test(87,'A 8, B 1')
results={}
for ops in set(itertools.permutations('PPB')):
 v=2
 for op in ops:v=v+3 if op=='B'else max(0,v-2)
 results[ops]=v
assert max(results.values())==3 and [ops for ops,v in results.items()if v==3]==[tuple('PPB')];test(88,'dua penalti dahulu lalu bonus; akhir 3')
colors=['merah','hijau','biru']
def run(ops,start):
 state=start
 for op in ops:state='merah'if op=='R'else colors[(colors.index(state)+1)%3]
 return state
assert all(run('RL',c)=='hijau'for c in colors)and not any(all(run(op,c)=='hijau'for c in colors)for op in ['R','L']);test(89,'R lalu L')
score=4;coupon=0
for _ in range(2):
 score+=2
 if score>=5:coupon+=1;score=0
test(90,f'skor {score}, kupon {coupon}')
n=3;c=0;iterations=n
for _ in range(iterations):n-=1;c+=1
p=(n,c);n=3;c=0
while c<n:n-=1;c+=1
q=(n,c);test(91,f'P: {p[0]}, {p[1]}; Q: {q[0]}, {q[1]}')
paths=[[4,6,4],[4,5,6,4]];changes=[sum(a!=b for a,b in zip(p,p[1:]))for p in paths];assert changes==[2,3];test(92,'sedikitnya 2, tetapi belum pasti tepat 2')
x=2;cards=[]
for _ in range(2):cards.append(x);x+=1
p=sum(cards);q=2*x;test(93,f'P {p} petak, Q {q} petak')
objects=[4,6];a,b=objects;t=a;a=b;b=t;assert objects==[4,6];test(94,f'{sum(objects)} biji nyata; T berisi {t}')
front=collections.deque([((1,8,3),0,'')]);seen={(1,8,3)};solutions=[]
while front:
 (a,b,c),count,ops=front.popleft()
 if a==6 and b>=2 and c>=1:solutions.append((count,ops,(a,b,c)));continue
 if count>=4:continue
 for name,state in [('B',(a+3,b-3,c)),('C',(a+2,b,c-2))]:
  if min(state)<0 or state in seen:continue
  seen.add(state);front.append((state,count+1,ops+name))
assert min(s[0]for s in solutions)==2 and all(s[2]==(6,5,1)for s in solutions);test(95,'2 tindakan; satu pemindahan dari B dan satu dari C')
possible=[ops for ops in itertools.product([False,True],repeat=4)if 5+sum(3 if s else -1 for s in ops)==9];assert len(possible)==6 and {sum(p)for p in possible}=={2};test(96,'2 berhasil dan 2 gagal')
solutions=[]
for ops in itertools.permutations('ABC'):
 v=largest=3
 for op in ops:v={'A':lambda x:x+4,'B':lambda x:x-2,'C':lambda x:5}[op](v);largest=max(largest,v)
 if(v,largest)==(5,7):solutions.append(ops)
assert solutions==[tuple('ABC')];test(97,'tambah 4; kurangi 2; isi menjadi 5')
streak=longest=total=0
for ok in [1,1,0,1,1,1,0,1]:
 streak=streak+1 if ok else 0;longest=max(streak,longest);total+=ok
test(98,f'berjalan {streak}, terpanjang {longest}, seluruh berhasil {total}')
a=b=1
for _ in range(3):a=a+b;b=a+b
test(99,f'A {a}, B {b}')
# Search programs as transformations of all four possible initial values.
front=collections.deque([((0,1,2,3),'')]);seen={(0,1,2,3)};best=None
while front:
 state,ops=front.popleft()
 if state==(4,4,4,4):best=ops;break
 for name,operation in [('Z',lambda x:0),('I',lambda x:x+1),('D',lambda x:2*x)]:
  new=tuple(operation(x)for x in state)
  if new in seen or len(ops)>=4:continue
  seen.add(new);front.append((new,ops+name))
assert best is not None and len(best)==4
state=(0,1,2,3)
for op in 'ZIDD':state=tuple({'Z':lambda x:0,'I':lambda x:x+1,'D':lambda x:2*x}[op](x)for x in state)
assert state==(4,4,4,4);test(100,'4 langkah: isi 0, tambah 1, gandakan, gandakan')
assert checks==list(range(61,101));print(json.dumps({'independent_models':len(checks),'question_numbers':checks,'result':'pass'}))
