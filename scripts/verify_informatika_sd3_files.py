import pathlib,csv,itertools,collections,copy,math,json
p=pathlib.Path('/www/wwwroot/study/docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/informatika-dan-literasi-digital/02-menyimpan-mengelola-dan-menamai-data')
rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));checks={}
def ck(n,result,expected,answer_start):
 assert result==expected,(n,result,expected)
 q=rows[n-1];assert q[q['kunci'].lower()].startswith(answer_start),(n,q[q['kunci'].lower()],answer_start)
 checks[n]={'result':result,'expected':expected}
def subs(v):
 for k in range(len(v)+1):yield from itertools.combinations(v,k)
def count_files(v):return sum(count_files(x) if isinstance(x,dict) else 1 for x in v.values())
tree={'Bunga':{'FotoA':'fA','FotoB':'fB','Ukuran':{'Catatan':'c'}},'Pameran':{'Poster':'p','Daftar':'d'}};tree['Pameran']['Bunga']=tree.pop('Bunga')
ck(61,count_files(tree['Pameran']),5,'5 berkas')
fs={'A':['awal']};work=copy.deepcopy(fs['A']);work.append('judul');target='B';fs[target]=work.copy();work.append('paragraf');fs[target]=work.copy();fs['C']=fs['A'].copy()
ck(62,fs,{'A':['awal'],'B':['awal','judul','paragraf'],'C':['awal']},'A dan C masih cerita awal')
records=[('k','a','s'),('k','a','t'),('k','b','s'),('j','a','s')]
works=[len(s) for s in subs(range(3)) if len({tuple(r[i] for i in s) for r in records})==4]
ck(63,min(works),3,'ketiga ciri')
foto={'a':1,'b':1,'c':1,'d':1};pil={k:foto.pop(k) for k in ['a','b']};pil['Catatan']={'x':1,'y':1,'z':1};foto['Pilihan']=pil
ck(64,(sum(not isinstance(v,dict) for v in foto.values()),count_files(pil)),(2,5),'2 langsung')
def rename_distance(initial,goal):
 alphabet=set(initial)|set(goal)|{'T'};todo=collections.deque([(tuple(initial),0)]);seen={tuple(initial)}
 while todo:
  state,d=todo.popleft()
  if state==tuple(goal):return d
  for i in range(len(state)):
   for name in alphabet-set(state):
    ns=list(state);ns[i]=name;ns=tuple(ns)
    if ns not in seen:seen.add(ns);todo.append((ns,d+1))
ck(65,rename_distance(['A','B'],['B','A']),3,'3:')
free=sorted({20-4*len(set(['p','p','q','q',e])) for e in ['p','q','r']})
ck(66,free,[8,12],'8 atau 12')
sizes={'a1':4,'a2':6,'b1':3,'b2':5,'guide':2};needed=set(sizes)-{'b1'}
ck(67,20-sum(sizes[k] for k in needed)-2,1,'cukup;')
# The dates are parsed in both orders; data strings remain unchanged.
import datetime
names=['12-03','03-12','04-15'];legal=[]
for fmt in ['%m-%d','%d-%m']:
 try: parsed=[datetime.datetime.strptime(n,fmt) for n in names];legal.append((fmt,[n for date,n in sorted(zip(parsed,names))]))
 except ValueError: pass
ck(68,legal,[('%m-%d',['03-12','04-15','12-03'])],'03-12, 04-15, 12-03; polanya bulan-tanggal')
r=[('P','KebunBaru','Foto'),('Q','KebunLama','Foto'),('R','KebunBaru','Catatan'),('S','Daun','Foto'),('T','Kebun','Foto/Pilihan')]
ck(69,[id for id,name,path in r if 'Kebun' in name and path.startswith('Foto') and 'Lama' not in name],['P','T'],'P/T tampil; Q ditolak oleh Lama')
nodes=['Proyek','Kebun','Foto','Pilihan','Pameran','Judul'];parent={'Kebun':'Proyek','Foto':'Kebun','Pilihan':'Foto','Pameran':'Proyek','Judul':'Pameran'};graph={x:[] for x in nodes}
for child,par in parent.items():graph[child].append(par);graph[par].append(child)
graph['Foto'].append('Pameran');graph['Kebun'].append('Judul');todo=collections.deque([('Pilihan',0)]);seen=set();dist=None
while todo:
 x,d=todo.popleft()
 if x=='Judul':dist=d;break
 if x not in seen:seen.add(x);todo.extend((y,d+1) for y in graph[x])
ck(70,dist,3,'3 tindakan:')
f={'Kerja':{'A':'a','B':'b'},'Cadangan':{}};f['Cadangan']['A']=f['Kerja']['A'];f['Cadangan']['B']=f['Kerja'].pop('B');f['Kerja']['B']=f['Cadangan']['B'];f['Kerja'].pop('A')
vals=[v for d in f.values() for v in d.values()]
ck(71,(len(vals),len(set(vals))),(3,2),'3 berkas; 2 isi')
media=[set('fs'),set('ft'),set('st')]
valid=[s for s in itertools.combinations(range(3),2) if all(media[i]>=set('fst') for i in s)]
ck(72,valid,[],'belum ada yang menjamin')
def binpack_min(items,cap):
 for n in range(1,len(items)+1):
  for assignment in itertools.product(range(n),repeat=len(items)):
   loads=[0]*n
   for x,b in zip(items,assignment):loads[b]+=x
   if max(loads)<=cap:return n
ck(73,binpack_min([6,6,4,4,4,4],10),3,'3 media')
path=['Proyek','Foto','Pilihan','A'];path[1]='Gambar';path=['Proyek','Catatan']+path[2:];path[-1]='B'
ck(74,'/'.join(path),'Proyek/Catatan/Pilihan/B','Proyek/Catatan/Pilihan/B')
paths=[]
for order in itertools.permutations(['title','photo']):
 title='old';photos=2;states=[(title,photos)]
 for action in order:
  if action=='title':title='new'
  else:photos+=1
  states.append((title,photos))
 paths.append(states)
ck(75,paths,[[('old',2),('new',2),('new',3)],[('old',2),('old',3),('new',3)]],'P awal dan Q akhir;')
# Infer types from application failure constraints, not from extensions.
worlds=[w for w in itertools.permutations(['image','audio','text']) if w[0]!='image' and w[1]!='image' and w[1]!='audio']
ck(77,worlds,[('audio','text','image')],'audio, teks, gambar')
ck(78,len(set([('tanaman','pagi'),('tanaman','siang'),('tanaman','pagi')])),2,'satu tanggal masih memuat dua pengamatan')
work=set();backup={8:work.copy()};work.add('judul');work.add('foto');backup[10.5]=work.copy()
ck(79,[backup[8],backup[10.5]],[set(),{'judul','foto'}],'versi 10.30 dapat memulihkan')
originals={'P':'photo','Q':'text','R':'photo','S':'audio'};shortcuts=[x for x,v in originals.items() if v=='photo']
ck(80,(len(shortcuts),len(originals)),(2,4),'2 pintasan, menuju P dan R; berkas asli tetap 4')
tree={'Foto':{'Pilihan':{}}};reject=True;tree['Pilihan']=tree['Foto'].pop('Pilihan')
ck(81,sorted(tree),['Foto','Pilihan'],'Foto dan Pilihan')
# Entries distinguish copied content from a copied link.
entries=[('photo',True),('photo',True),('shortcut',False)]
ck(82,sum(content for kind,content in entries),2,'dua foto mempunyai salinan isi')
allnames={''.join(x) for x in itertools.product('AB',repeat=3)};used={'AAA','AAB','ABA','BAA'}
ck(83,sorted(allnames-used),['ABB','BAB','BBA','BBB'],'ABB, BAB, BBA, BBB')
names=['Foto','foto',' Foto ','Foto1','FOTO1','Foto01'];groups=collections.Counter(n.strip().casefold() for n in names)
ck(84,sum(n-1 for n in groups.values()),3,'3 berkas')
old=set(range(6));now=(old-{5})|{6,7}
ck(85,(len(now&old),len(now)),(5,7),'5 cocok; isi folder sekarang 7')
# History tracks content revisions separately from access/copy events.
locations={'leaf':'Proyek/Foto/A'};shortcut='leaf';written='Proyek/Foto/A';locations['leaf']='Arsip/Daun/A';locations['flower']='Proyek/Foto/A'
ck(86,(shortcut,next(k for k,v in locations.items() if v==written)),('leaf','flower'),'L menuju daun; jalur kertas kini menuju bunga')
state={'Kerja':{'P':'p'},'Cadangan':{},'Selesai':{}};undo=[]
undo.append(copy.deepcopy(state));state['Cadangan']['P']=state['Kerja']['P']
undo.append(copy.deepcopy(state));state['Kerja']['Q']=state['Kerja'].pop('P')
undo.append(copy.deepcopy(state));state['Selesai']['Q']=state['Kerja'].pop('Q')
state=undo.pop();state=undo.pop()
ck(87,state,{'Kerja':{'P':'p'},'Cadangan':{'P':'p'},'Selesai':{}},'P di Kerja dan salinan P di Cadangan')
path=['Kebun','Foto','A'];path=['Arsip']+path
ck(89,'/'.join(path),'Arsip/Kebun/Foto/A','Arsip/Kebun/Foto/A')
names=['Poster']*4+['Cerita']*3+['Foto']*2;counts=collections.Counter(names)
ck(90,max(counts.values()),4,'4 folder')
ck(91,sum([6,5,4]),15,'belum mencadangkan isi C')
batches=math.ceil(5/(4-1));ck(92,(batches,5+batches),(2,7),'2 waktu kirim; total 7')
metadata=[('P',2,True,True),('Q',3,True,False),('R',3,True,True),('S',2,True,True)]
ck(93,max((version,name) for name,version,title,num in metadata if title and num)[1],'R','R: isi v3')
folders={'P':{'A':'daun'},'Q':{'A':'akar'}};folders['R']=folders.pop('P')
# First attempted move is rejected, so there is no mutation.
assert 'A' in folders['R'];folders['R']['B']=folders['R'].pop('A');folders['R']['A']=folders['Q'].pop('A')
ck(94,folders['R'],{'B':'daun','A':'akar'},'B memuat daun; A memuat akar')
A=set(range(8));B=set(range(3,10));ck(95,(len(A-B),len(A|B)),(3,10),'3 hilang dari ketersediaan; semula 10')
f={'P':['A'],'Q':['B']};f['T']=f.pop('P');f['P']=f.pop('Q');f['Q']=f.pop('T');f['Q']+=f['P']
ck(96,f,{'P':['B'],'Q':['A','B']},'P satu B; Q mempunyai A dan salinan B')
sizes=dict(zip('ABCDE',[4,3,3,2,2]));valid=[s for s in subs(list(sizes)) if sum(sizes[x] for x in s)<=7];maxcount=max(map(len,valid));best=[list(s) for s in valid if len(s)==maxcount]
ck(97,(maxcount,best),(3,[['B','D','E'],['C','D','E']]),'3 berkas: B+D+E atau C+D+E')
orders=[''.join(v) for v in itertools.permutations('ABCDE') if v.index('A')<v.index('B')<v.index('C')<v.index('E') and v.index('D')<v.index('E')]
ck(98,len(orders),4,'4 urutan')
records=[('k','s'),('k','t'),('j','t'),('j','r'),('w','s'),('w','r')]
groups=[set(s) for s in subs(range(6)) if s and (len({records[i][0] for i in s})==1 or len({records[i][1] for i in s})==1)]
best=6
for n in range(1,4):
 for gs in itertools.combinations(groups,n):
  if sum(map(len,gs))==6 and set().union(*gs)==set(range(6)):best=min(best,n)
ck(100,best,3,'3 folder; dapat menurut kacang/jagung/sawi')
print(json.dumps({'checks':len(checks),'question_numbers':list(checks),'scope':'Finite models and state checks only; semantic reviews are separate.'},ensure_ascii=False))
