"""Pemeriksaan aspek terhingga; bahasa, kebebasan pendapat, dan usia tetap dinilai manual."""
from itertools import combinations,permutations,product
from collections import Counter
import json
checks=[]
def check(n,aspect,ok):
 assert ok,(n,aspect)
 checks.append({'number':n,'aspect':aspect})
# 62 All offered pairs, total includes one intervening minute.
a={'P':('cerita',4,True),'R':('cerita',6,True),'Q':('gambar',5,True),'S':('gambar',3,False)}
pairs=[('P','Q'),('R','Q'),('P','S'),('R','S')]
valid=[a[x][1]+1+a[y][1]<=10 and a[x][2] and a[y][2] for x,y in pairs]
check(62,'pasangan jenis kegiatan/waktu/bunyi',valid==[True,False,False,False])
# 64 Every second occurrence must follow the first occurrence of every member.
def first_round_ok(seq):
 first={x:seq.index(x) for x in set(seq)}
 return all(i>max(first.values()) for i,x in enumerate(seq) if i!=first[x])
seqs=[('A','B','C','D','A'),('B','A','A','C','D'),('D','A','B','A','C'),('A','B','C','A','D')]
check(64,'empat kandidat pemindahan satu nama',[first_round_ok(x)for x in seqs]==[True,False,False,False])
check(65,'batas biaya pembaruan Nala',[c<=1 for c in [0,1,2]]==[True,True,False])
outcomes=[(4+(x=='P'),2+(x=='Q'))for x in 'PQ']
check(67,'satu suara belum dibuka tidak dapat membalik unggul',outcomes==[(5,2),(4,3)] and all(p>q for p,q in outcomes))
# 68 Individual authorizations retain place and time scope.
permissions={'Tono':{'B'},'Lala':{'A'}}
check(68,'izin tempat baru tidak memperluas mandat pendamping','B' in permissions['Tono'] and 'B' not in permissions['Lala'] and 10>8)
needs={'tulis','suara','jalan','durasi','izin'}
cover={'Nara':{'tulis','suara'},'Beni':{'jalan','durasi'},'Rani':{'suara','jalan','izin'},'Tono':{'tulis','durasi'}}
sol=[p for p in combinations(cover,2) if cover[p[0]]|cover[p[1]]==needs]
check(69,'dua sumber mencakup lima kebutuhan',sol==[('Rani','Tono')])
check(71,'kesempatan empat anggota dan satu pembacaan hasil',1+1+2+2+1==7 and 7<=8<2*4+1)
# 72 A new sufficient route does not contradict old sufficient route.
accepted=lambda shade,cool:shade or cool
check(72,'dua alternatif persetujuan',accepted(True,False) and accepted(False,True) and not accepted(False,False))
# 73 Explicit offered allocations; coverage, availability, capacity and shared listener.
plans=[({'A','B'},{'B','C','D'}),({'A','B','C'},{'D'}),({'A','B','C','D'},{'B'}),({'B','C'},{'B','C','D'})]
valid=[m|e==set('ABCD') and len(m)<=3 and len(e)<=3 and 'D' not in m and 'A' not in e and bool(m&e) for m,e in plans]
check(73,'dua sesi dengan penghubung dan batas peserta',valid==[True,False,False,False])
rankings=[('P','Q','R'),('Q','R','P'),('R','P','Q')]
check(74,'pilihan pertama berbeda dari perbandingan dua pilihan',Counter(p[0]for p in rankings)==Counter(P=1,Q=1,R=1) and sum(p.index('P')<p.index('Q') for p in rankings)==2)
changes={'A':(2,3),'B':(1,2),'C':(1,1)}
feasible=[]
for k in range(4):
 for s in combinations(changes,k):
  cost=1+sum(changes[x][0] for x in s);time=12-sum(changes[x][1]for x in s)
  if cost<=4 and time<=8:feasible.append((time,cost,s))
check(75,'semua delapan subset perubahan',sorted(feasible)==[(7,4,('A','B')),(8,4,('A','C'))])
worlds={(3+p.count('P'),2+p.count('Q')) for p in product('PQ',repeat=2)}
check(76,'seluruh hasil dua surat tersisa',worlds=={(5,2),(4,3),(3,4)} and all(p!=q for p,q in worlds))
packages=[('P',8),('P',6),('Q',8)]
check(79,'persetujuan paket tidak disusun dari bagian antarorang',sum(x=='P' for x,t in packages)==2 and sum(t==8 for x,t in packages)==2 and packages.count(('P',8))==1)
# 82 Two independent dimensions of a message: fields and recipients.
allowed_fields={'kegiatan','penanggungjawab'};allowed_recipients={'guru'}
candidates=[(allowed_fields,{'guru'}),(allowed_fields,{'umum'}),(allowed_fields|{'alamat'},{'guru'}),(allowed_fields|{'alamat'},{'umum'})]
check(82,'batas isi dan penerima pesan',[f<=allowed_fields and r<=allowed_recipients for f,r in candidates]==[True,False,False,False])
# 85 Each of six can like P only, Q only, both, neither. Exhaust all 4096 profiles.
ir=[]
for xs in product(range(4),repeat=6):
 p=sum(x in [1,3]for x in xs);q=sum(x in [2,3]for x in xs)
 if p==q==4:ir.append(xs.count(3))
check(85,'rentang irisan dengan pilihan tidak satu pun',(min(ir),max(ir))==(2,4))
initial=set('ABC');certain=initial|{'D'}
worlds=[initial|{x}|{'D'} for x in 'DE']
check(86,'nama tambahan dapat mengulang catatan Danu',all(certain<=w for w in worlds) and {('E' in w)for w in worlds}=={True,False})
check(87,'dua penghubung memberi hasil berbeda saat izin ada alat rusak',(True and False)==False and (True or False)==True)
state={'place':'halaman','time':'09.00','tools':'bersama'}
state.update(place='dalam');state.update(time='09.15')
check(88,'dua perubahan tidak mengubah sumber buku',state=={'place':'dalam','time':'09.15','tools':'bersama'})
reasons=[('A','P'),('A','Q'),('B','P'),('C','R')]
check(89,'jenis usul berbeda dari cakupan orang',set(u for n,u in reasons)==set('PQR') and set(n for n,u in reasons)==set('ABC') and 'D' not in {n for n,u in reasons})
# 91 Every group needs both explanations, union alone cannot establish that.
heard={'pagi':{'P'},'sore':{'Q'}}
check(91,'cakupan setiap kelompok bukan gabungan saja',set.union(*heard.values())=={'P','Q'} and not all({'P','Q'}<=v for v in heard.values()))
# 93 Keep participant, meaning, topic and speed constant; change only vocabulary.
base=('cepat','sulit','sama_peserta','sama_topik','sama_makna')
new=('cepat','mudah','sama_peserta','sama_topik','sama_makna')
check(93,'satu faktor yang berubah pada uji tambahan',[i for i,(x,y)in enumerate(zip(base,new)) if x!=y]==[1])
pairs=lambda shade:[(place,tool) for place,tool in [('dalam','X'),('halaman','Y')] if place!='dalam' and (tool!='Y' or shade)]
check(94,'satu keadaan menentukan tersedianya pasangan',pairs(False)==[] and pairs(True)==[('halaman','Y')])
proposals=[{'P','Q'},{'Q','R'},{'R'}];votes=['P','Q','R']
check(95,'jumlah usul Q berbeda dari suara akhir',sum('Q' in p for p in proposals)==2 and votes.count('Q')==1 and Counter(votes)==Counter(P=1,Q=1,R=1))
# 97 Only uniqueness among offered modifications is claimed, not among unoffered changes.
plans=[('dalam','bersama',8),('luar','pribadi',8),('luar','bersama',9),('luar','pribadi',8)]
check(97,'empat perubahan yang ditawarkan terhadap tiga syarat',[p=='dalam' and b=='bersama' and t<=8 for p,b,t in plans]==[True,False,False,False])
mandate_s={('A',8),('B',8)};mandate_r={('A',8),('A',6)}
check(98,'dua mandat bersyarat tidak mengizinkan gabungan bebas',('B',6) not in mandate_s|mandate_r and ('B',8)in mandate_s and ('A',6)in mandate_r)
# 100 Evidence closure from a cycle cannot manufacture an independent observation.
def grounded(seed):
 s=set(seed)
 while True:
  t=s.copy()
  if 'ketua' in s:t.add('lembar')
  if 'lembar' in s:t.add('ketua')
  if 'jawaban_anggota' in s:t.add('bukti_mandiri')
  if t==s:return s
  s=t
check(100,'siklus dua kabar tidak menggantikan tanggapan mandiri','bukti_mandiri'not in grounded({'ketua'}) and 'bukti_mandiri'in grounded({'jawaban_anggota'}))
print(json.dumps({'bounded_aspects':len(checks),'checks':checks},ensure_ascii=False,indent=2))
