"""Independent finite cases; these checks do not certify all language semantics."""
from itertools import permutations, combinations, product
checks=[]
def ok(n,condition):
 assert condition,n
 checks.append(n)
# Permission components: creator/person, all required.
q={'P':(1,0),'Q':(0,1),'R':(1,1)}
ok(61,[x for x,v in q.items() if all(v)]==['R'])
files={'A','B','C','D'};files.remove('A');ok(63,files=={'B','C','D'} and len(files)==3)
orders=[x for x in permutations('IPKS') if x.index('I')<x.index('P')<x.index('K') and x.index('S')==x.index('P')+1]
ok(64,orders==[('I','P','S','K')])
ok(65,{'Senin','Rabu','Jumat'}&{'Selasa','Rabu','Kamis'}&{'Rabu','Kamis'}=={'Rabu'})
permitted={'P':True,'Q':False,'R':True,'S':False};themes={'P':'H','Q':'T','R':'T','S':'H'}
ok(66,[x for x in combinations(permitted,2) if all(permitted[z] for z in x) and {themes[z] for z in x}=={'H','T'}]==[('P','R')])
worlds=[]
for c in combinations(range(6),4):
 for h in combinations(range(6),3):
  if len(set(c)&set(h))==2:worlds.append(len(set(c)-set(h)))
ok(67,set(worlds)=={2})
plans={'P':('kelas',False),'Q':('kelas',True),'R':('umum',False)}
ok(68,[x for x,(purpose,changed) in plans.items() if purpose=='kelas' and not changed]==['P'])
permissions={'P':({'kelas'},{'kelas','umum'}),'Q':({'kelas','umum'},{'kelas'}),'R':({'umum'},{'umum'})}
ok(69,[x for x,(a,b) in permissions.items() if 'umum' in a&b]==['R'])
events=[(8,'send'),(9,'B-view-copy'),(10,'A-delete')];b_copy=False;b_view=False
for t,e in events:
 if e=='B-view-copy':b_view=True;b_copy=True
ok(70,b_copy and b_view)
required={'guru','Lala','Edi','pendampingL','pendampingE'};given=required-{'Edi'};ok(71,required-given=={'Edi'})
intervals=[(a,b) for a in range(1,5) for b in range(a,5) if not ({1,4}&set(range(a,b+1)))];m=max(b-a+1 for a,b in intervals)
ok(74,[z for z in intervals if z[1]-z[0]+1==m]==[(2,3)])
ok(75,[z for z in combinations('PQRS',2) if 'S' not in z]==[('P','Q'),('P','R'),('Q','R')])
worlds=[(pi,pp,qi,qp) for pi,pp,qi,qp in product([False,True],repeat=4) if pi and pp]
ok(76,all(pi and pp for pi,pp,qi,qp in worlds) and {qi for pi,pp,qi,qp in worlds}=={False,True} and {qp for pi,pp,qi,qp in worlds}=={False,True})
ok(78,len({'Ina','Uli'}|{'Uli','Raka'})==3)
perm={'P':{'kelas','umum'},'Q':{'kelas'}}
ok(80,[(x,y) for x,y in permutations('PQ') if 'kelas' in perm[x] and 'umum' in perm[y]]==[('Q','P')])
ok(81,[(x,y) for x,y in product('AB','XYZ') if x=='A' and y in 'XY']==[('A','X'),('A','Y')])
files={'B','C'};files.add('D');files.remove('B');ok(83,files=={'C','D'})
assign=[x for x in permutations(['kelas','rumah','keduanya']) if x[0]=='kelas' and x[1]=='rumah'];ok(85,assign==[('kelas','rumah','keduanya')])
worlds=[len(set(a)|set(n)) for a in combinations(range(8),3) for n in combinations(range(8),4) if len(set(a)&set(n))==2];ok(86,set(worlds)=={5})
ok(87,{1+b+c for b,c in product([0,1],repeat=2)}=={1,2,3})
ok(91,{'A','B'}&{'B','C'}=={'B'})
perm={'P':{'kelas'},'Q':{'rumah'},'R':{'kelas','rumah'}};assign=[(x,y) for x,y in permutations('PQR',2) if 'kelas' in perm[x] and 'rumah' in perm[y]];ok(94,assign==[('P','Q'),('P','R'),('R','Q')])
files={'original','Aphoto','Bphoto'};files.remove('original');ok(95,len(files)==2)
permission={'guru'}
for day,update in [('Selasa',{'guru','kelas'}),('Rabu',{'guru'})]:permission=update
ok(96,permission=={'guru'})
ok(97,len(set(['A','A','B','B','B','C']))==3)
labels=('kelas','rumah','keduanya');assign=[x for x in permutations(labels) if all(a!=b for a,b in zip(x,labels)) and x[0]=='rumah'];ok(98,assign==[('rumah','keduanya','kelas')])
worlds=[len(set(a)|set(b)) for a in combinations(range(10),7) for b in combinations(range(10),6) if len(set(a)&set(b))==4];ok(99,set(worlds)=={9})
# One permissible listed repair: remove external address, or restore attribution.
issues={'P':{'address'},'Q':{'credit'},'R':{'purpose'}};repairs={'address','credit'};ok(100,[x for x,v in issues.items() if v<=repairs]==['P','Q'])
print(f'{len(checks)} finite aspects passed: '+','.join(map(str,checks)))
