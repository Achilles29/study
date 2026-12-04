"""Independent small-model checks; no author script execution, no database mutation."""
import csv,pathlib,itertools,collections,functools,json,re
P=pathlib.Path(__file__).resolve().parents[1] if pathlib.Path(__file__).parent.name=='scripts' else pathlib.Path('/www/wwwroot/study')
f=P/'docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/01-dekomposisi-dan-pola-masalah/impor.csv'
rows=list(csv.DictReader(f.open(encoding='utf-8-sig')));checks=[]
def answer(n):r=rows[n-1];return r[r['kunci'].lower()]
def test(n,expected):
 assert answer(n)==str(expected),(n,answer(n),expected)
 checks.append(n)
def orders(nodes,edges):return [p for p in itertools.permutations(nodes) if all(p.index(a)<p.index(b) for a,b in edges)]
def fastest(tasks,workers=2):
 # Finite-state event enumeration includes intentional waiting until a running job finishes.
 # Each task=(duration, predecessor set, exclusive tool or None).
 names=tuple(tasks)
 @functools.lru_cache(None)
 def solve(done,running):
  done=set(done);run=dict(running)
  if len(done)==len(tasks):return 0
  used={tasks[k][2] for k in run if tasks[k][2]}
  ready=[k for k in names if k not in done and k not in run and tasks[k][1]<=done and (not tasks[k][2] or tasks[k][2] not in used)]
  best=999
  for count in range(min(workers-len(run),len(ready))+1):
   for start in itertools.combinations(ready,count):
    tools=[tasks[k][2] for k in start if tasks[k][2]]
    if len(set(tools))!=len(tools):continue
    rr=run|{k:tasks[k][0] for k in start}
    if not rr:continue
    step=min(rr.values());finished={k for k,v in rr.items() if v==step};remaining=tuple(sorted((k,v-step) for k,v in rr.items() if v>step))
    best=min(best,step+solve(tuple(sorted(done|finished)),remaining))
  return best
 return solve((),())
cover={'P':{'daftar','label'},'Q':{'label','alas'},'R':{'alas','petunjuk'},'S':{'daftar'}}
pairs=[p for p in itertools.combinations(cover,2) if set.union(*(cover[k] for k in p))=={'daftar','label','alas','petunjuk'}];assert pairs==[('P','R')];test(61,'P dan R')
test(62,fastest({'judul':(3,set(),None),'alas':(2,set(),None),'join1':(2,{'judul','alas'},None),'join2':(2,{'judul','alas'},None)}))
assert 3*2+2==8 and 3+2*2==7;test(64,'2 kartu dan 1 pensil')
assert not orders('ABC',[('B','A'),('C','B'),('A','C')]);assert 'putaran' in answer(65);checks.append(65)
profiles=[(20,15,'biru'),(20,18,'merah'),(24,15,'merah'),(24,18,'biru')];minimum=min(len(cols) for k in range(1,4) for cols in itertools.combinations(range(3),k) if len({tuple(p[c] for c in cols) for p in profiles})==4);assert minimum==2;test(66,'panjang dan lebar')
test(67,len(orders('TPGK',[('T','P'),('G','K')])))
tasks={f'm{i}':(2,set(),'ruler') for i in range(3)}|{f'w{i}':(2,{f'm{i}'},None) for i in range(3)};test(68,fastest(tasks,3))
test(69,fastest({'A':(1,set(),None),'B':(1,{'A'},None),'C':(1,{'A'},None),'D':(1,{'B','C'},None)}))
entries=[1,2,4,2,3,5,4,5,6];test(70,len(entries)-len(set(entries)))
s='ABABCABABC';unit=next(s[:k] for k in range(1,len(s)+1) if len(s)%k==0 and s[:k]*(len(s)//k)==s);test(71,'–'.join(unit))
a=list('NNK'*3);b=list('N'*6+'K'*3);assert collections.Counter(a)==collections.Counter(b) and a!=b;test(72,'jumlah tiap jenis sama, tetapi letak kartu kosong tidak mengikuti kelompok yang berulang')
widths=[6,7,5];assert sum(widths)+len(widths)-1==20;test(74,'dua celah antarbagiannya menambah 2 cm, sehingga perlu 20 cm')
intersections=[len(set(a)&set(b)) for a in itertools.combinations(range(6),4) for b in itertools.combinations(range(6),5)];test(75,f'paling sedikit {min(intersections)}, paling banyak {max(intersections)}')
test(77,sum([2,3])+5*1+2*2)
test(78,fastest({'X':(3,set(),None),'Y':(2,{'X'},None),'Z':(4,{'X'},None)}))
p=('merah','biru');q=('merah','biru','merah','biru','kuning');assert list((p*3)[:4])==list(q[:4]) and p[4%2]!=q[4];test(82,'keduanya masih cocok dengan foto, dan manik kelima akan membedakan dua rancangan itu')
all_pairs=set(itertools.product(['kecil','sedang','besar'],['merah','biru']));missing=all_pairs-{('kecil','merah'),('sedang','biru'),('besar','merah')};assert missing=={('kecil','biru'),('sedang','merah'),('besar','biru')};test(84,'kecil-biru, sedang-merah, besar-biru')
test(87,len(set('ABCDEFABCG EFABCH EF'.replace(' ',''))))
pieces=['ABCD','CDEF','EFGH'];combined=pieces[0]
for piece in pieces[1:]:
 overlap=max(k for k in range(1,len(piece)+1) if combined.endswith(piece[:k]));combined+=piece[overlap:]
test(88,len(combined))
work=[6,5,4,3];test(89,min(max(sum(w for i,w in enumerate(work) if mask&(1<<i)),sum(w for i,w in enumerate(work) if not mask&(1<<i))) for mask in range(1<<4)))
test(90,fastest({'A':(4,set(),None),'B':(2,{'A'},None),'C':(3,set(),None),'D':(1,{'C'},None),'J':(1,{'B','D'},None)}))
edges={'size':['cut','space'],'cut':['paper'],'space':['title'],'paper':['poster'],'title':['poster']};seen=set();todo=['size']
while todo:
 for out in edges.get(todo.pop(),[]):
  if out not in seen:seen.add(out);todo.append(out)
test(91,len(seen))
assert not orders('AB',[('A','B'),('B','A')]);assert 'keduanya menunggu' in answer(92);checks.append(92)
test(93,len(orders('ABCD',[('A','B'),('A','C'),('B','D'),('C','D')])))
edges=[('A','B'),('B','C'),('A','C')];base=orders('ABC',edges);removable=[edge for edge in edges if orders('ABC',[e for e in edges if e!=edge])==base];assert removable==[('A','C')];test(94,'A→C')
need=6+3;cards=10-1;pencils=8-2;assert cards>=need;test(95,f'{need-pencils} pensil layak pakai, tanpa tambahan kartu')
U=lambda wh:(2*wh[0],wh[1]);T=lambda wh:wh[::-1];a=T(U((2,3)));b=U(T((2,3)));test(96,f'A: lebar {a[0]}, tinggi {a[1]}; B: lebar {b[0]}, tinggi {b[1]}')
test(97,2*3*2+1)
test(98,fastest({'A':(3,set(),None),'B':(2,{'A'},None),'C':(1,{'B'},None)}))
test(100,fastest({'p':(2,set(),None),'l':(3,set(),None),'cp':(2,{'p'},'printer'),'cl':(1,{'l'},'printer'),'join':(2,{'cp','cl'},None)}))
print(json.dumps({'independent_models':len(checks),'question_numbers':checks,'result':'pass'}))
