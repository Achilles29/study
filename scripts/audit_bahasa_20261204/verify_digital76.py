"""Reference checks for selected simulated navigation, display-state and menu choices.
All graphs are transcribed from inspected classroom mockups, not real systems.
"""
from pathlib import Path
from collections import deque
import json,hashlib
S=Path(__file__).resolve().parent/'stage-76'
p=json.loads((S/'PLAN.json').read_text());e={q['number']:q for q in p['entries']};checks={}
def ck(n,a,pr):
 x=e[n];assert x['new_options'][x['correct']]==a,(n,a,x['new_options'][x['correct']])
 checks[str(n)]=dict(answer=a,proof=pr)
def pages(start,controls):
 h=[start]
 for k in controls:h.append(1 if k=='A' else h[-1]+(1 if k=='N' else -1))
 return h
def graph(edges):
 g={}
 for x,y in edges:g.setdefault(x,[]).append(y)
 return g
def valid(g,r):return all(y in g.get(x,[])for x,y in zip(r,r[1:]))
def shortest(g,start,end,needed=None,avoid=()):
 q=deque([(start,0,start==needed)]);seen=set()
 while q:
  a,d,v=q.popleft()
  if (a,v)in seen:continue
  seen.add((a,v))
  if a==end and (needed is None or v):return d
  for b in g.get(a,[]):
   if b not in avoid:q.append((b,d+1,v or b==needed))
 return None
nums=['nol','satu','dua','tiga','empat','lima','enam']
ck(9,'Sesi '+str([1,2,3,4][[False,True,False,False].index(True)]),'one checked')
ck(11,str(pages(2,'N')[-1]),'next')
ck(14,'halaman '+str(pages(3,'B')[-1]),'previous')
ck(21,'Latihan '+str(3),'exact session number')
ck(23,nums[len('BOLA')],'zoom not characters')
ck(28,nums[int('2/5'.split('/')[1])],'total page count')
g=graph([('Beranda','Bahasa'),('Beranda','Seni'),('Bahasa','Cerita Daun'),('Bahasa','Cerita Hujan'),('Seni','Gambar Bunga')])
assert shortest(g,'Beranda','Cerita Daun')==2;ck(31,'Bahasa, lalu Cerita Daun','tree hierarchy')
ck(32,next(t for t in ['Bentuk — bacaan','Bentuk — latihan','Warna — bacaan','Warna — latihan']if t.split(' — ')==['Bentuk','bacaan']),'two labels')
ck(33,nums[4-2]+' kali','page difference')
ck(37,['P','Q','R','S'][[True,False,True,False].index(False)],'first incomplete')
ck(39,'Kembali ke Buku','direct label on arrow')
ck(45,list('ABC')[-2],'prior visited page')
rows=[('P',1,'Latihan'),('Q',2,'Materi'),('R',2,'Latihan'),('S',1,'Materi')]
ck(47,next(i for i,k,t in rows if k==1 and t=='Materi'),'two criteria')
ck(48,'4','help return explicitly unchanged')
ck(51,'halaman '+str(5-2),'invert movements')
g=graph([('Beranda','Materi'),('Beranda','Latihan'),('Materi','Bentuk'),('Materi','Warna'),('Latihan','Bentuk'),('Latihan','Warna')])
r=['Beranda','Materi','Bentuk'];assert valid(g,r);ck(53,', '.join(r),'category path')
ck(60,nums[len(['Bentuk','Merah','Burung','Biru','Hujan'])-len(['Merah','Biru'])],'list count')
g=graph([('Bacaan','Beranda'),('Bacaan','Galeri'),('Beranda','Galeri'),('Galeri','Gambar Awan')])
ck(61,nums[shortest(g,'Bacaan','Gambar Awan')],'BFS shortest')
ck(62,'halaman '+str(pages(4,'ANN')[-1]),'reset then next twice')
rows=[(1,'Buku','Hewan'),(1,'Audio','Hewan'),(2,'Buku','Hewan'),(2,'Audio','Hewan'),(1,'Buku','Warna'),(2,'Buku','Warna')]
ck(63,nums[sum(x==(2,'Buku','Hewan')for x in rows)],'three filters')
rows=[('P',1,0,0),('Q',1,1,1),('R',1,1,0),('S',0,1,0)]
ck(64,next(i for i,a,b,c in rows if (a,b,c)==(1,1,0)),'save, stay, no copy')
hist=list('ABCD');hist.pop();hist.pop();ck(65,hist[-1],'two history pops')
g=graph([('Gambar 2','Petunjuk 2'),('Petunjuk 2','Gambar 2'),('Gambar 2','Beranda'),('Beranda','Gambar 2'),('Beranda','Petunjuk 1')])
r=['Gambar 2','Petunjuk 2','Gambar 2'];assert valid(g,r) and 'Beranda' not in r
ck(67,' → '.join(r),'roundtrip avoids home')
ck(68,'MATA','last save before edit')
rows=[('P',1,'Bacaan',0),('Q',1,'Bacaan',1),('R',1,'Audio',0),('S',2,'Bacaan',0)]
ck(69,next(i for i,k,t,z in rows if (k,t,z)==(1,'Bacaan',0)),'three criteria')
valids=[c for c in ['NAN','NNB','BNN','ANB'] if pages(2,c)[-1]==2 and all(1<=k<=5 for k in pages(2,c))]
assert valids==['NAN'];ck(70,'Berikutnya, Awal, Berikutnya','simulate options')
ck(71,nums[len(['Audio','Hujan'])],'tab selection plus title')
assert pages(3,'NB')[-1]==pages(3,'BN')[-1]==3
ck(72,'keduanya kembali ke halaman 3','both paths')
ck(74,'Putar lalu Jeda','part2 paused to playing to paused')
ck(76,'nomor 3 dengan pilihan B','explicit preserved state')
g=graph([('C','D'),('D','B'),('A','B')]);assert valid(g,['C','D','B']) and shortest(g,'C','B')==2 and not valid(g,['C','A','B'])
ck(77,'Q','only route via D')
ck(78,nums[pages(5,'BBN')[-1]-2]+' kali','trace then remaining backward')
g=graph([('Beranda','Materi'),('Materi','Petunjuk'),('Petunjuk','Latihan'),('Beranda','Latihan')])
ck(80,nums[shortest(g,'Beranda','Latihan','Petunjuk')],'shortest with waypoint')
visited=set(pages(1,'NNNBB'));ck(81,'halaman '+str(min(set(range(1,6))-visited)),'visited history')
rows=[('P',2,0),('Q',1,1),('R',3,1),('S',2,1)]
ck(82,next(i for i,k,s in rows if (k,s)==(2,1)),'page and saved')
g=graph([('A','B'),('A','C'),('B','D'),('B','E'),('C','F')])
ends={y for x in g['A'] for y in g[x]};assert ends=={'D','E','F'}
ck(85,next(i for i in 'CDEF'if i not in ends),'exactly two choices')
assert pages(4,'BB')[-1]==pages(4,'AN')[-1]==2
ck(86,'P dua, Q dua','two equal lengths')
g=graph([('C','A'),('C','B'),('C','D'),('A','B'),('D','B')]);assert shortest(g,'C','B',avoid=['D'])==1;ck(88,'C→B','direct')
rows=[('P','Bunga','Gambar',0),('Q','Bunga','Gambar',1),('R','Daun','Gambar',0),('S','Bunga','Gambar',0),('T','Bunga','Audio',0)]
ck(90,nums[sum((t,k,s)==('Bunga','Gambar',0)for _,t,k,s in rows)],'count matches')
ck(91,'satu, yaitu Tetap','one confirmation cancellation')
g=graph([('Hasil','Pembahasan'),('Hasil','Ulangi'),('Pembahasan','Hasil')]);assert valid(g,['Hasil','Pembahasan','Hasil','Ulangi'])
ck(92,'Pembahasan, Kembali ke Hasil, Ulangi','must read before repeat')
assert pages(3,'A')[-1]==pages(3,'BB')[-1]==1;ck(93,'tidak; kedua cara dapat menghasilkan halaman1','same final')
part=2;playing=True
for a in ['Berikutnya','Putar','Jeda']:
 if a=='Berikutnya':part+=1;playing=False
 elif a=='Putar':playing=True
 else:playing=False
assert (part,playing)==(3,False);ck(94,'Berikutnya, Putar, Jeda','three state transitions')
g=graph([('Menu','Bahasa'),('Menu','Panduan'),('Menu','Musik'),('Panduan','Bahasa'),('Bahasa','Daftar cerita'),('Daftar cerita','Cerita Bulan'),('Musik','Daftar lagu'),('Daftar lagu','Lagu Bulan')]);assert shortest(g,'Menu','Cerita Bulan','Bahasa')==3
r=['Menu','Bahasa','Daftar cerita','Cerita Bulan'];assert valid(g,r);ck(95,' → '.join(r),'valid path with maximum three')
ck(97,nums[3-2],'compare count')
h=pages(2,'NNBNN');ck(98,nums[5-h.index(4)],'stop at first arrival')
rows=[('Burung',1,2),('Burung',2,1),('Kucing',1,1),('Burung',1,1)]
j,k,t=next(x for x in rows if x[0]=='Burung' and x[1]==1 and x[2]<=1)
ck(99,f'{j}—Kelas{k}—{t} menit','three filters')
g=graph([('Beranda','Cerita'),('Cerita','Awan'),('Cerita','Hujan'),('Awan','Cerita'),('Hujan','Cerita')]);assert valid(g,['Beranda','Cerita','Awan','Cerita','Hujan'])
ck(100,'Cerita, Awan, Kembali ke daftar, Hujan','two visits and return')
assert len(checks)>=45
(S/'UJI-NAVIGASI.json').write_text(json.dumps(dict(status='passed',count=len(checks),plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='Selected offline navigation graph, count and state references; other questions editorially reread.',checks=checks),ensure_ascii=False,indent=2)+'\n')
print(len(checks),'reference checks')
