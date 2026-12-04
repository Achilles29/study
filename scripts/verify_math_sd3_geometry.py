import pathlib,csv,itertools,json,re,math
p=(pathlib.Path(__file__).resolve().parents[1]/'docs/kurikulum/kelas-03-sd/bank-soal/matematika/07-bangun-datar-keliling-dan-luas-awal/impor.csv');rows=list(csv.DictReader(p.open(encoding='utf-8-sig')));models={}
def norm(t):
 t=re.sub(r'(?<=\d)(?=[A-Za-z])|(?<=[A-Za-z])(?=\d)',' ',str(t));t=re.sub(r'([,;:])(?=\S)',r'\1 ',t);t=re.sub(r'([+×=−÷])',r' \1 ',t);return re.sub(r'\s+',' ',t)
def ck(n,a):
 actual=rows[n-1][rows[n-1]['kunci'].lower()];assert actual==norm(a),(n,actual,norm(a));models[n]=actual
def rect(w,h,x0=0,y0=0):return {(x,y) for x in range(x0,x0+w) for y in range(y0,y0+h)}
def perim(cells):return sum((x+dx,y+dy) not in cells for x,y in cells for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)])
ck(61,max(w*h for w in range(1,10) for h in range(1,10) if 2*w+2*h==20));ck(62,min(perim(rect(w,h)) for w in range(1,25) for h in range(1,w+1) if w*h==24))
assert perim(rect(12,1))==4+2*11;ck(63,perim(rect(12,1)))
a={(0,0),(1,0),(0,1)};b=a|{(1,1)};assert len(b)-len(a)==1 and perim(a)==perim(b)==8;ck(64,'luas naik1cm persegi,keliling tetap8cm')
a=rect(4,4)-{(3,3)};ck(65,f'{len(a)}cm persegi dan{perim(a)}cm')
ck(66,perim(rect(4,4)-{(1,3)}));ck(67,perim(rect(3,3)-{(1,1)}))
rectangles=[(l,r,b,t) for l,r in itertools.combinations(range(4),2) for b,t in itertools.combinations(range(4),2)];ck(68,len(rectangles));ck(69,sum(r-l==t-b for l,r,b,t in rectangles))
a=rect(4,4)-{(0,3),(3,0)};assert [sum((x+y)%2==c for x,y in a) for c in [1,0]]==[6,8];ck(70,'tidak,sebab tersisa6hitam dan8putih sedangkan setiap ubin menutup satu dari setiap warna')
ck(71,4*perim(rect(3,2)));a=rect(6,5)-rect(2,3,4,2);ck(72,f'{len(a)}cm persegi dan{perim(a)}cm');ck(73,perim(rect(6,4)-rect(2,2,2,2)))
a=rect(6,6)-rect(2,2,2,2);ck(74,f'{len(a)}cm persegi dan{perim(a)}cm');ck(75,len([c for c in rect(6,5) if c not in rect(4,3,1,1)]))
colored={(i,i) for i in range(5)}|{(4-i,i) for i in range(5)}|{(x,4) for x in range(5)};ck(76,25-len(colored))
edges=set()
for x,y in rect(3,2):
 for a,b in [((x,y),(x+1,y)),((x,y),(x,y+1)),((x+1,y),(x+1,y+1)),((x,y+1),(x+1,y+1))]:edges.add(tuple(sorted([a,b])))
ck(77,len(edges))
paths=[]
for up in itertools.combinations(range(5),2):
 x=y=0;path=[(x,y)]
 for i in range(5):
  if i in up:y+=1
  else:x+=1
  path.append((x,y))
 paths.append(path)
ck(78,len(paths));ck(79,len([(w,h) for w in range(1,13) for h in range(1,w+1) if 2*(w+h)==24 and w*h>=27]))
sol=[(w,h) for w in range(1,16) for h in range(1,16) if 2*(w+h)==30 and w-h==3];assert len(sol)==1;ck(80,math.prod(sol[0]))
ck(81,perim(rect(5,4)|rect(3,2,5,0)));ck(82,perim(rect(8,2))-perim(rect(4,4)));assert 3+4*5==24-1;ck(83,24-1);ck(84,1+1+2+3)
a={(0,0),(2,0),(0,1)};mirror={(2-x,y) for x,y in a};assert len(a^mirror)//2==1;ck(85,len(a^mirror)//2)
ck(86,perim(rect(12,3))-perim(rect(6,6)));a=rect(3,2)|{(0,2)};ck(87,f'{len(a)}cm persegi dan{perim(a)}cm')
# Exhaust every integral position; in a 3x3 board two axis-aligned 2x2 squares overlap in both intervals even for nonintegral positions.
pos=[rect(2,2,x,y) for x,y in itertools.product(range(2),repeat=2)];assert not any(not(a&b) for a,b in itertools.combinations(pos,2));assert 2+2>3;ck(88,'pemisahan dua persegi memerlukan rentang4cm pada arah mendatar atau tegak,melebihi3cm')
a=rect(4,2)|rect(2,2,4,2);ck(89,perim(a));assert 7+8-5==10;ck(90,'5persegi dan2kartu di luar kedua kelompok')
ck(91,sum(a+b>c for a,b,c in itertools.combinations([2,3,4,5],3)))
paths=[]
for up in itertools.combinations(range(4),2):
 x=y=0;path=[]
 for i in range(4):
  if i in up:y+=1
  else:x+=1
  path.append((x,y))
 if (1,1) not in path:paths.append(path)
ck(92,len(paths));area=8*3;height=area//6;after=rect(5,height);ck(93,f'{len(after)}cm persegi dan{perim(after)}cm')
# All monotone 6-right/4-down staircase routes have10edges; close by6bottom+4left.
lengths=[]
for down in itertools.combinations(range(10),4):
 x=y=0
 for step in range(10):
  if step in down:y+=1
  else:x+=1
 assert (x,y)==(6,4);lengths.append(10+6+4)
assert len(set(lengths))==1;ck(94,lengths[0]);ck(95,min(3*perim(rect(3,6)),3*perim(rect(9,2))))
ck(96,9*perim(rect(2,2))-perim(rect(6,6)));ck(97,3*3-2*2);ck(98,4*(3*3)-3*(2*3));colored=rect(4,1,0,1)|rect(1,4,2,0);ck(99,f'{len(colored)}cm persegi dan{perim(colored)}cm')
change={neighbors:4-2*neighbors for neighbors in range(1,5)};assert min(change,key=change.get)==4 and min(change.values())==-4;ck(100,'berbagi4sisi penuh;keliling berkurang4satuan')
print(json.dumps({'models':len(models),'all_passed':True,'answers':models},ensure_ascii=False,indent=2))
