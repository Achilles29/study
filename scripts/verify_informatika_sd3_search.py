import pathlib,csv,itertools,collections,functools,json
p=pathlib.Path('/www/wwwroot/study/docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/informatika-dan-literasi-digital/03-pencarian-dan-kata-kunci')
rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));checks={}
def ck(n,value,expected,prefix):
 assert value==expected,(n,value,expected)
 q=rows[n-1];assert q[q['kunci'].lower()].startswith(prefix),(n,q[q['kunci'].lower()],prefix)
 checks[n]={'result':value,'expected':expected}
def subsets(v):
 for n in range(len(v)+1):yield from itertools.combinations(v,n)
words=[set('kacang daun pot harga'.split()),set('kacang akar tanah harga'.split()),set('kacang akar pot'.split()),set('jagung akar pot gambar'.split()),set('kacang daun tanah gambar'.split()),set('jagung akar tanah'.split())]
vocab=set().union(*words);clauses=[(w,True) for w in vocab]+[(w,False) for w in vocab]
def hits(clauses):return [i for i,row in enumerate(words) if all((word in row)==polarity for word,polarity in clauses)]
minimum=99
for n in range(1,4):
 for cs in itertools.combinations(clauses,n):
  if hits(cs)==[2]:minimum=min(minimum,n)
ck(61,minimum,3,'3 syarat')
found=set('PQRS')|set('RSTU');known=set('PQT');unknown=set('SU')
ck(62,(len(known),len(known|unknown)),(3,5),'3 pasti; paling banyak 5')
cards={'A':{'awan','hujan'},'B':{'awan'},'C':{'angin'},'D':{'hujan'}};query={'awan','hujan'}
ck(63,([i for i,w in cards.items() if w>=query],[i for i,w in cards.items() if w&query]),(['A'],['A','B','D']),'awan hujan: P menampilkan A')
coverage=[(set('jh'),4),(set('hm'),3),(set('mt'),3),(set('jhmt'),8)]
complete=[sum(coverage[i][1] for i in s) for s in subsets(range(4)) if set().union(*(coverage[i][0] for i in s))>=set('jhmt')]
ck(64,min(complete),7,'A dan C, total 7')
sources=[{'topic':'akar','type':'gambar','format':'PNG'},{'topic':'akar','type':'teks','format':'PDF'},{'topic':'daun','type':'gambar','format':'PDF'}];constraint={'topic':'akar','type':'gambar','format':'PDF'}
valid=[]
for remove in constraint:
 matches=[i for i,row in enumerate(sources) if all(row[k]==v for k,v in constraint.items() if k!=remove)]
 if matches and all(sources[i]['topic']=='akar' and sources[i]['type']=='gambar' for i in matches):valid.append(remove)
ck(65,valid,['format'],'lepaskan batas format PDF')
@functools.lru_cache(None)
def decision_depth(candidates):
 if len(candidates)<=1:return 0
 best=99
 for word in vocab:
  yes=tuple(i for i in candidates if word in words[i]);no=tuple(i for i in candidates if word not in words[i])
  if yes and no:best=min(best,1+max(decision_depth(yes),decision_depth(no)))
 return best
ck(66,decision_depth(tuple(range(6))),3,'3 pertanyaan')
titles={'A':'Rumah kaca di kebun','B':'Rumah di kebun kaca','C':'Kaca rumah di kebun','D':'Rumah kaca mini','E':'RumahKaca'}
ck(67,[k for k,v in titles.items() if 'rumah kaca' in v.lower() and 'mini' not in v.lower()],['A'],'A saja')
visible=set('ABC'[:2])|set('CDE'[:2]);ck(68,('A' in visible,'C' in visible,'E' in visible),(True,True,False),'pemeriksaan hasil belum tampak')
trials={'P':('akar',False),'Q':('akar',True),'R':('akar mangrove',False),'S':('akar mangrove',True)}
pairs=[a+'–'+b for a,b in itertools.combinations(trials,2) if trials[a][0]!=trials[b][0] and trials[a][1]==trials[b][1]]
ck(69,pairs,['P–R','Q–S'],'P–R dan Q–S')
g={'S':['A','B'],'A':['C'],'B':['C'],'C':['S','T'],'T':[]};todo=collections.deque([('S',0,0)]);seen=set();distance=None
while todo:
 node,mask,d=todo.popleft();mask|={'A':1,'B':2}.get(node,0)
 if node=='T' and mask==3:distance=d;break
 if (node,mask) in seen:continue
 seen.add((node,mask));todo.extend((n,mask,d+1) for n in g[node])
ck(70,distance,6,'6 tindakan:')
links=['P','P','Q'];origin={'P':'P','Q':'P'};ck(71,(len(links),len(set(links)),len({origin[x] for x in links})),(3,2,1),'X/Y tersedia; tiga tautan')
catalog={'P':{'akar','tumbuhan'},'Q':{'akar','tanaman'},'R':{'daun','tumbuhan','tanaman'},'S':{'akar','tumbuhan','tanaman'}}
ck(73,[k for k,v in catalog.items() if 'akar' in v and bool(v&{'tumbuhan','tanaman'})],['P','Q','S'],'wajib akar DAN sedikitnya satu')
ck(74,min(n for n in range(1,13) if n-2>=3),5,'5 pembukaan')
labels1=set('ABCD');labels2=set('ABCE');ck(75,(len(labels1|labels2),2*3),(5,6),'P dengan glosarium 5 istilah')
queries={'U':['A','X','B'],'V':['C','A','D'],'W':['B','D','C']};goal=set('ABCD')
valid=[list(z) for z in subsets(queries) if set().union(*(set(queries[k][:2]) for k in z))>=goal]
ck(76,min(valid,key=len),['V','W'],'V dan W')
worlds=list(itertools.product([False,True],repeat=3));counterexamples=[x for x in worlds if all(x) and not(x[0] and x[1])]
ck(77,counterexamples,[],'laporan itu tidak cocok')
source={'P':{'akar'}};index={k:v.copy() for k,v in source.items()};source['P']={'batang'};before=[k for k,v in index.items() if 'akar' in v];index={k:v.copy() for k,v in source.items()};after=[k for k,v in index.items() if 'akar' in v]
ck(78,(before,after,list(source)),(['P'],[],['P']),'hasil 11.00 dapat berasal')
plants={'P':(True,True),'Q':(True,False),'R':(False,True)}
ck(80,[k for k,(roundleaf,aquatic) in plants.items() if roundleaf and not aquatic],['Q'],'Q, karena tetap daun bulat')
tags={'P':{'daun','hijau'},'Q':{'daun','merah'},'R':{'bunga','hijau'},'S':{'bunga','merah'}}
vocab81={'daun','bunga','hijau','merah'};valid=[]
for subset in subsets(vocab81):
 changed={**tags,'Q':set(subset)}
 first={k for k,v in changed.items() if v>={'daun','hijau'}}
 second={k for k,v in changed.items() if v>={'daun','merah'}}
 if first=={'P','Q'} and not second:valid.append((len(set(subset)^tags['Q']),sorted(subset)))
ck(81,min(valid),(2,['daun','hijau']),'hapus merah dan tambahkan hijau')
pages={'P':'X melahirkan','Q':'Y tidak bertelur','R':'Z bertelur'};retained={k for k,v in pages.items() if 'bertelur' not in v};needed={'P','Q'}
ck(82,sorted(needed-retained),['Q'],'P relevan tetapi hasil belum lengkap')
screens=[list(range(1,5)),list(range(4,8)),list(range(7,11))];flat=sum(screens,[])
ck(83,(len(set(flat)),len(flat)-len(set(flat))),(10,2),'10 hasil; nomor 4 dan 7')
# Shortest valid sequence of word additions/removals with a nonempty query and nonempty result.
rows84=[frozenset(['akar','tanah']),frozenset(['tanah','air']),frozenset(['air','kolam'])];v84=set().union(*rows84);start=frozenset(['akar','tanah']);target=frozenset(['air','kolam']);todo=collections.deque([(start,0)]);seen={start};distance=None
while todo:
 query,d=todo.popleft()
 if query==target:distance=d;break
 for w in v84:
  new=query^{w}
  if new and new not in seen and any(row>=new for row in rows84):seen.add(new);todo.append((new,d+1))
ck(84,distance,4,'4 tindakan: akar tanah → tanah')
states={'A':(1,0),'B':(0,1),'C':(1,1),'D':(0,0)}
ck(85,[k for k,(price,shop) in states.items() if not(price and shop) and (price or shop)],['A','B'],'A dan B')
texts=['daun muda daun muda daun','daun muda daun'];phrase='daun muda daun'.split();occurrences=0;matching_pages=0
for text in texts:
 tokens=text.split();n=sum(tokens[i:i+3]==phrase for i in range(len(tokens)-2));occurrences+=n;matching_pages+=bool(n)
ck(86,(occurrences,matching_pages),(3,2),'3 kemunculan; 2 hasil halaman')
g={'A':['B'],'B':['A','C'],'C':['D'],'D':[]};todo=collections.deque([('A',0)]);seen=set();distance=None
while todo:
 x,d=todo.popleft()
 if x=='D':distance=d;break
 if x not in seen:seen.add(x);todo.extend((y,d+1) for y in g[x])
ck(87,distance,3,'3 tindakan: A→B→C→D')
pages88={'P':{'akar','pot','gambar'},'Q':{'akar','tanah','harga'},'R':{'akar','pot','harga'},'S':{'daun','pot','gambar'}}
initial88={('akar',True),('tanah',True),('pot',False),('harga',False)};best=99
for removed in subsets(initial88):
 rules=initial88-set(removed);hits88=[k for k,v in pages88.items() if all((w in v)==pos for w,pos in rules)]
 if hits88==['P']:best=min(best,len(removed))
ck(88,best,2,'hapus wajib tanah dan hapus larangan pot')
starts=[(2,7),(4,2),(5,3),(3,4)];counter=[i for i,(a,b) in enumerate(starts) if 10-a>12-b]
ck(90,counter,[0],'A mulai 2 cm dan B 7 cm')
coverageP=[{'bahan'}]*4;coverageQ=[{'bahan'},{'bahan'},{'langkah'},{'pemeriksaan'},set(),set()]
ck(92,(sum(bool(x) for x in coverageP),sum(bool(x) for x in coverageQ),len(set().union(*coverageP)),len(set().union(*coverageQ))),(4,4,1,3),'P/Q sama-sama 4 halaman relevan')
# Any matching set unchanged by adding a requirement is a subset of that word's set.
A=set('PQR');B=set('PQRS');ck(93,(sorted(A&B),B-A),(['P','Q','R'],{'S'}),'P/Q/R masing-masing memuat awan')
ck(94,(7-4,7-6),(3,1),'P/R untuk waktu di Timur, selisih 3 rumah')
# Four possible targets; sequentially opening until the target is read, not merely inferred.
ck(96,max(i+1 for i in range(4)),4,'4 pembukaan')
sources97={'Y':({'A','B'},'same'),'Z':({'B','C'},'independent'),'W':({'A'},'independent')}
ck(97,[k for k,(coverage,origin) in sources97.items() if coverage|{'A','B'}>={'A','B','C'} and 'B' in coverage and origin=='independent'],['Z'],'Z; menambah C')
A=set(range(5));B=set(range(5,9));ck(98,(len(A),len(B),len(A&B)),(5,4,0),'ada bahan masing-masing kata')
ck(99,1+1+1+1,4,'4: buka C, buka D')
# Enumerate all 8- and 7-member subsets of a 10-page closed index.
A=set(range(8));minimum=min(len(A&set(B)) for B in itertools.combinations(range(10),7))
ck(100,minimum,5,'tidak; sedikitnya 5 halaman')
print(json.dumps({'checks':len(checks),'question_numbers':list(checks),'scope':'Bounded model aspects only; remaining statements and relevance judgments require semantic reading.'},ensure_ascii=False))
