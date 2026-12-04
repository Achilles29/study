"""Model terbatas atas aturan REKAAN; bukan diagnosis/standar durasi atau bukti seluruh semantik."""
from itertools import combinations,product,permutations
from collections import deque
checks=[]
def ck(n,label,ok):
 assert ok,(n,label)
 checks.append((n,label))
D={'P':set('NT'),'Q':set('TAJ'),'R':{'A'},'S':{'N'}}
plans=[]
for count in range(5):
 for ss in combinations(D,count):
  covered=set().union(*(D[k] for k in ss))
  if covered>=set('NTA') and 'J' not in covered:plans.append(ss)
ck(61,'minimum penutupan tiga bidang sambil menjaga jadwal',min(map(len,plans))==2 and ('P','R') in plans)
original={'B':'lama','C':'lama'};forward={'D':original['B']};original=dict.fromkeys(original,'baru');forward['E']=original['C']
ck(62,'terusan tetap dan perubahan sumber menurut urutan',original=={'B':'baru','C':'baru'} and forward=={'D':'lama','E':'baru'})
tablet=set(range(5,14));tv=set(range(11,17))
ck(63,'gabungan durasi layar yang tumpang tindih',len(tablet|tv)==12 and len(tablet&tv)==3)
# Exactly one complete log belongs to another invitation; enumerate all nested actual logs.
universe65='ABCDE'
subsets65=[set(c) for n in range(6) for c in combinations(universe65,n)]
reported65=[set('ABCD'),set('ACE'),set('AE')]
worlds65=[(sent,opened,attend) for sent,opened,attend in product(subsets65,repeat=3) if attend<=opened<=sent and sum(real==record for real,record in zip((sent,opened,attend),reported65))==2]
ck(65,'one misplaced log and an unresolved recipient',len(worlds65)==4 and all(o==reported65[1] and h==reported65[2] and 'E' in sent for sent,o,h in worlds65) and {'D' in sent for sent,o,h in worlds65}=={False,True})
possible=[]
for a in range(0,6):
 for b in range(10,16):
  if a+6+2<=b and b+4<=15:possible.append((a,b,b+4))
ck(67,'awal sesi dan waktu serah terima',min(possible)==(0,10,14))
records={'R':('A','musik','Senin'),'S':('A','musik','Selasa'),'T':('A','tari','Senin'),'U':('B','musik','Senin')};published=('A','musik','Senin')
match=lambda cols:[k for k,row in records.items() if all(row[i]==published[i] for i in cols)]
ck(68,'gabungan pengenal dan penghilangan satu bidang',match((0,1,2))==['R'] and match((0,1))==['R','S'] and match((1,2))==['R','U'])
allowed=[set('JRKP'),set('JRK'),set('JRP')]
feasible=[set(c) for n in range(5) for c in combinations('JRKP',n) if all(set(c)<=ok for ok in allowed)]
ck(69,'informasi bersama maksimal tiga penerima',max(map(len,feasible))==2 and set.intersection(*allowed)==set('JR'))
counts=set()
for bd,ef in product((False,True),repeat=2):
 edges=[('A','B'),('A','C'),('C','D'),('C','E')]+([('B','D')] if bd else [])+([('E','F')] if ef else [])
 reached={'A'}
 for _ in range(6):reached|={v for u,v in edges if u in reached}
 counts.add(len(reached))
ck(70,'jangkauan berbeda dan jalur ganda',counts=={5,6})
# Accumulate screen usage until a full break; enumerate all useful gap extensions.
def fits71(extra):
 gaps=[base+x for base,x in zip((1,0,2),extra)];used=0
 for i,duration in enumerate((6,4,5,3)):
  used+=duration
  if used>9:return False
  if i<3 and gaps[i]>=3:used=0
 return True
plans71=[e for e in product(range(4),repeat=3) if fits71(e)]
minimum71=min(map(sum,plans71))
ck(71,'minimum extensions at two necessary break boundaries',minimum71==3 and [e for e in plans71 if sum(e)==minimum71]==[(2,0,1)] and fits71((2,3,0)))
worlds=[(agree,d,l) for agree,d,l in product((False,True),repeat=3) if (not agree or d) and (not d or l)]
ck(72,'dua implikasi dan kegagalan arah balik',{a for a,d,l in worlds if not l}=={False} and {a for a,d,l in worlds if l}=={False,True})
# Intersections of the common access window with each personal timer.
open73={'Ana':4,'Banu':11,'Cici':-2}
length73={who:len(set(range(start,start+6))&set(range(15))) for who,start in open73.items()}
ck(73,'two simultaneous access limits',length73=={'Ana':6,'Banu':4,'Cici':4})
plans74=[(room,start,start+15) for room,start in product('AB',range(0,31,5)) if 0<=start and start+15<=30 and room=='B' and -10<=start and start+15<=40 and 15<=start and start+15<=45]
ck(74,'room and interval constraints of the latest invitation',plans74==[('B',15,30)])
consent={'A':{'kelas','laman'},'B':{'kelas'},'C':{'laman'}};photos={'P':set('AB'),'Q':set('BC'),'R':set('AC')}
photo_ok={media:{name for name,people in photos.items() if all(media in consent[who] for who in people)} for media in ('kelas','laman')}
ck(75,'persetujuan semua orang untuk setiap media',photo_ok=={'kelas':{'P'},'laman':{'R'}})
# Latest schedule and permission scopes; availability B/C/D is still unconstrained.
worlds76=[(True,b,c,d) for b,c,d in product((False,True),repeat=3)]
known76=[{w[i] for w in worlds76} for i in range(4)]
allowed76={'kelas':{'jadwal'},'guru':{'jadwal','jawaban'}}
ck(76,'latest announcement, conditional availability and recipient scope',known76==[{True},{False,True},{False,True},{False,True}] and 'jawaban' not in allowed76['kelas'] and 'jawaban' in allowed76['guru'])
plans77=[]
for n in range(6):
 for ops in combinations(('D1','D2','D3','D4','U3'),n):
  present=set(range(1,5))-{int(x[1]) for x in ops if x.startswith('D')}
  if 2 not in present and {1,3,4}<=present and 'U3' in ops:plans77.append(ops)
ck(77,'menghilangkan data pribadi sekaligus memperbaiki rujukan',min(map(len,plans77))==2 and ('D2','U3') in plans77)
# A forward keeps the photographed fields; a newer partial observation updates only room.
original78={20:('Selasa','1'),40:('Rabu','1'),70:('Rabu','2')}
photo78=original78[40];forward78=photo78
repaired78=(photo78[0],original78[70][1])
ck(78,'field provenance across photo, forward and direct observation',forward78==('Rabu','1') and repaired78==('Rabu','2') and original78[20]!=repaired78)
starts79=[t for t in range(50,69) if t>=60 and all(t+delay+1+1<=68 for delay in (2,4))]
ck(79,'latest guaranteed round-trip response before the deadline',max(starts79)==62 and 62+4+1+1==68)
ends=[(gap,25-(8+gap+6+2)) for gap in range(4,10) if 8+gap+6+2<=25]
ck(80,'sisa akhir maksimum dengan jeda minimum',max(ends,key=lambda p:p[1])==(4,5))
# Setiap cabang yang tetap aktif membawaQ; P dapat disunting per salinan.
valid=[]
for n in range(6):
 for ops in combinations(('root','redB','redC','cutB','cutC'),n):
  has_private=lambda branch:'root' not in ops and ('red'+branch) not in ops
  live=[x for x in 'BC' if 'cut'+x not in ops]
  teacher_private='root' not in ops
  if teacher_private and live and not any(has_private(x) for x in live):valid.append(ops)
ck(81,'dua cabang dan kebutuhan guru tetap lengkap',min(map(len,valid))==2 and ('redB','redC') in valid)
# Dua celah setelah kegiatanA/B, panjang wajib minimal4 bila dipasang.
all_screen=[(x,y,24+x+y) for x,y in product((0,4),repeat=2) if (x>=4 or 9+7<=12) and (y>=4 or 7+8<=12)]
ck(83,'alternatif tanpa layar mempertahankan tujuan dalam batas waktu',min(v[2] for v in all_screen)==32 and 9+7+8==24 and 7>=4 and max(9,8)<=12)
# Fictional permissions: purpose/date modifications retain other restrictions.
grants84={(photo,medium,day):False for photo,medium,day in product('PQ',('kelas','cetak','umum'),range(1,6))}
for day in range(1,6):grants84['P','kelas',day]=True
for day in (4,5):grants84['P','kelas',day]=False;grants84['Q','kelas',day]=True
grants84['Q','cetak',5]=True
pairs84=[(('Q','kelas',4),('Q','cetak',5)),(('P','kelas',4),('Q','cetak',5)),(('Q','kelas',4),('Q','umum',5)),(('Q','cetak',4),('Q','kelas',5))]
ck(84,'scope and date of three successive permission entries',[all(grants84[x] for x in pair) for pair in pairs84]==[True,False,False,False])
buttons85={'P':(set('WNG'),2),'Q':(set('NL'),2),'R':(set('WL'),3),'S':({'W'},1),'T':({'N'},1)}
fixes85=[]
for n in range(6):
 for names in combinations(buttons85,n):
  lost=set().union(*(buttons85[k][0] for k in names))
  if lost>=set('WNL') and not lost&set('GV'):fixes85.append((sum(buttons85[k][1] for k in names),names))
ck(85,'least-cost redaction preserving the explanatory content',min(fixes85)==(3,('Q','S')) and [names for cost,names in fixes85 if cost==3]==[('Q','S')])
scheduled={'recipients':frozenset('BC'),'text_source':'live'};contacts=set('BC');live_text='lama';live_text='baru';contacts.remove('C')
ck(86,'bidang dengan waktu pembekuan berbeda',(scheduled['recipients'],live_text)==(frozenset('BC'),'baru') and contacts=={'B'})
ck(87,'penerima lama yang belum mendapat koreksi berhasil',set('ABCDE')-set('CF')==set('ABDE'))
# Complete AND checkers; a shared clean-number predicate permits inference from failure.
worlds88=list(product((False,True),repeat=3)) # permission, clean number, clean location
possible88={name:[w for w in worlds88 if (w[0] and w[1],w[1] and w[2])==out] for name,out in {'P':(True,False),'Q':(False,True),'R':(True,True)}.items()}
ck(88,'combined outcomes of two partial checkers',possible88=={'P':[(True,True,False)],'Q':[(False,True,True)],'R':[(True,True,True)]})
game=[g for g in range(7) if all(homework+2+1+g<=15 for homework in (4,8))]
ck(90,'batas janji dari keadaan tugas tersulit',max(game)==4 and 4+2+1+6==13)
files={'kerja':set('JK'),'kerja_sembunyi':set('JK'),'ringkas':{'J'}}
ck(91,'tersembunyi bukan terhapus dari paket',files['kerja']==set('JK') and files['ringkas']=={'J'} and files['kerja_sembunyi']!=files['ringkas'])
# Enumerate all button sequences, including alternative minimum families and restoration order.
def press92(state,button):
 cam,mic,out,slide=state
 return {'P':(0,0,0,slide),'Q':(0,mic,out,slide),'R':(cam,0,out,slide),'S':(cam,mic,1,slide),'T':(cam,mic,out,1)}[button]
def final92(seq):
 state=(1,1,1,0)
 for b in seq:state=press92(state,b)
 return state
winning92=[seq for n in range(4) for seq in product('PQRST',repeat=n) if final92(seq)==(0,0,1,1)]
ck(92,'all minimum privacy and output setting plans',len(winning92)==9 and min(map(len,winning92))==3 and all((set(seq)==set('PST') and seq.index('P')<seq.index('S')) or set(seq)==set('QRT') for seq in winning92))
hyp={'H1':(True,False),'H2':(False,True),'H3':(True,True)}
# Pohon: Qdatang; bila ya, Qfoto. H2 langsung teridentifikasi pada tidak.
leaves={('datang_tidak',):[k for k,(d,p) in hyp.items() if not d],('datang_ya','foto_tidak'):[k for k,(d,p) in hyp.items() if d and not p],('datang_ya','foto_ya'):[k for k,(d,p) in hyp.items() if d and p]}
ck(93,'klarifikasi tiga makna dengan paling banyak dua jawaban',all(len(v)==1 for v in leaves.values()) and sum(map(len,leaves.values()))==3 and len(hyp)>2)
messages94={'P':'Jangan bagikan alamat rumah.','Q':'Rumahku di Jalan Awan nomor7.','R':'Kegiatan kelas dimulai16.00.'}
flagged94={k for k,t in messages94.items() if 'alamat' in t.casefold().split()}
ck(94,'dua batas pemeriksa kata tunggal',flagged94=={'P'} and 'Q' not in flagged94)
past95=(6-0)+(14-9)
games95=[g for g in range(10) if past95+g+2<=16 and 14+g+2<=20]
ck(95,'screen history, mandatory saving and two future limits',past95==11 and max(games95)==3 and 14+3+2==19)
# Semua pemindahan satu kartu; cari minimum ke urutan yang memenuhi dua pasangan+Kterakhir.
def valid96(order):return order.index('X')<order.index('I')<order.index('K') and order.index('Y')<order.index('P')<order.index('K')
start=tuple('IXPYK');q=deque([(start,0)]);seen={start};best=None
while q:
 order,n=q.popleft()
 if valid96(order):best=n;break
 for i in range(5):
  shortened=list(order);card=shortened.pop(i)
  for pos in range(5):
   new=shortened.copy();new.insert(pos,card);new=tuple(new)
   if new not in seen:seen.add(new);q.append((new,n+1))
ck(96,'minimum dua pemindahan untuk dua pasangan dan kirim terakhir',best==2 and valid96(tuple('XIYPK')) and not valid96(tuple('XYKIP')))
starts97=[t for t in range(1,6) if len(set(range(6))|set(range(t,t+5)))==8]
ck(97,'inverse overlap followed by an all-device break',starts97==[3] and starts97[0]+5+3==11)

# Tujuh peserta nonMira memberi4 pilihanA; hanya bit milik Mira yang belum ditentukan.
ck(98,'selisih dua panel dapat mengungkap satu pilihan',[m for m in (0,1) if 4+m==5]==[1])
options=[]
for reading,drawing in product(((4,4),(6,0)),((5,5),(7,0))):
 total=6+reading[0]+drawing[0];screen=6+reading[1]+drawing[1]
 if total<=18:options.append((screen,total,reading,drawing))
ck(100,'minimum layar di antara alternatif yang memenuhi waktu',min(options)==(10,17,(4,4),(7,0)))
if __name__=='__main__':
 for n,label in checks:print(f'{n}: OK — {label}')
 print(f'{len(checks)} pemeriksaan aspek terbatas lulus; semantik tetap dikurasi manual.')
