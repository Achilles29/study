"""Trace literal commands independently of the author; no database mutation."""
import csv,pathlib,itertools,collections,json
ROOT=pathlib.Path(__file__).resolve().parents[1] if pathlib.Path(__file__).parent.name=='scripts' else pathlib.Path('/www/wwwroot/study')
P=ROOT/'docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/02-algoritma-urutan-dan-pengulangan/impor.csv';rows=list(csv.DictReader(P.open(encoding='utf-8-sig')));checks=[]
def answer(n):r=rows[n-1];return r[r['kunci'].lower()]
def test(n,expected):assert answer(n)==expected,(n,answer(n),expected);checks.append(n)
def robot(commands,heading=0):
 x=y=0;d=heading;trace=[(x,y,d)]
 for op in commands:
  if op=='R':d=(d+1)%4
  elif op=='L':d=(d-1)%4
  else:
   step=1 if op=='F' else -1;dx,dy=[(0,1),(1,0),(0,-1),(-1,0)][d];x+=step*dx;y+=step*dy
  trace.append((x,y,d))
 return trace
vec={'R':(1,0),'L':(-1,0),'U':(0,1),'D':(0,-1)}
def moves(ops,start=(0,0)):
 x,y=start;trace=[(x,y)]
 for op in ops:dx,dy=vec[op];x+=dx;y+=dy;trace.append((x,y))
 return trace
assert robot('FFR'*3)[-1]==(2,0,3);test(61,'dua petak timur dari awal, menghadap barat')
ops='FRFL'*3;assert robot(ops)[-1]==(3,3,0) and ops.count('F')==6;test(62,'tiga petak utara dan tiga petak timur dari awal; enam perpindahan')
s=('S'*3+'.')*2+'S';test(63,f'{s.count("S")} bintang dan {s.count(".")} titik')
s=('ABC'*6)[:17];test(64,f'{s.count("B")} B dan {s.count("C")} C')
s='AB'*4+'BA'*3;assert sum(a==b for a,b in zip(s,s[1:]))==1;test(65,'1 pasangan, pada sambungan kedua bagian')
# pen up suppresses only segment R, not motion
path=moves('RRRUULLLDDR UU'.replace(' ',''));ink=[True]*10+[False]+[True]*2;assert len(path)==14 and sum(ink)==12 and path[-1]==(1,2);test(66,'12 petak goresan; satu petak kanan dan dua petak atas dari awal')
routes=set(itertools.permutations('RRUU'));legal=[r for r in routes if (1,1) not in moves(r)];test(67,str(len(legal)))
candidates=['URRRU','RRRUU','RRURU','RURDRUU'];legal=[ops for ops in candidates if len(ops)==5 and moves(ops)[-1]==(3,2) and (2,0) not in moves(ops)];assert legal==['URRRU'];test(68,'atas–kanan–kanan–kanan–atas')
original='UURURR';inverse=''.join({'U':'D','D':'U','R':'L','L':'R'}[op] for op in original[::-1]);assert inverse=='LLDLDD' and moves(inverse,moves(original)[-1])[-1]==(0,0);test(69,'kiri–kiri–bawah–kiri–bawah–bawah')
assert robot('FFR'*2+'F',1)[-1]==(1,-2,3);test(70,'satu petak timur dan dua petak selatan dari awal; menghadap barat')
s='AABAABAA';valid=[]
for k in range(1,5):
 unit=s[:k];repeat=0
 while s.startswith(unit*(repeat+1)):repeat+=1
 if repeat>=2 and len(s[k*repeat:])<k:valid.append((k,unit,repeat,s[k*repeat:]))
assert valid[0]==(3,'AAB',2,'AA');test(71,'Ulangi 2 kali [A; A; B]; A; A')
a='BM'*3;b='BBBMMM';assert a[-1]==b[-1] and a!=b;test(72,'warna teratas akhirnya sama, tetapi urutan lapisan di bawahnya berbeda')
costs=[1+1,1+2,1+4,1+(1+1)];assert costs.index(min(costs))==0;test(73,'Ulangi 12 kali [tepuk]')
p='ABB'*2+'A';q='A'+'BA'*2+'BB';first=next(i for i,(a,b) in enumerate(zip(p,q),1) if a!=b);assert len(p)==len(q)==7 and first==3;test(74,f'keduanya {len(p)} huruf; perbedaan pertama pada posisi {first}')
pos=3;stopped=None
for group in range(1,4):
 for d in [1,1,1,-1,-1]:
  if not 1<=pos+d<=7:stopped=(group,pos);break
  pos+=d
 if stopped:break
assert stopped==(3,7);test(75,'berhenti di 7 saat kelompok ketiga, sebelum langkah kanan berikutnya')
s=('A'+'BB')*3+'A';test(76,f'{s.count("A")} A, {s.count("B")} B; terakhir {s[-1]}')
p=moves('RULD');q=moves('URDL');assert p[-1]==q[-1]==(0,0) and set(p)==set(q) and p!=q;test(77,'keduanya kembali ke awal dan mengunjungi petak yang sama, tetapi urutannya berbeda')
assert 'ABC'*3!='AB'*3+'C' and ('AB'*3+'C')=='ABABABC';test(78,'pindahkan C ke sesudah kurung pengulangan')
p=robot('FRF')[-1];q=robot('RFLF')[-1];s=robot('FFR')[-1];assert p[:2]==q[:2] and p[2]!=q[2] and p[:2]!=s[:2];test(79,'P dan Q sama posisi, tetapi hadapnya berbeda')
p=robot('FFLFF',1);q=robot('LFFRFF',1);assert p[-1][:2]==q[-1][:2]==(2,2) and all(t[:2]!=(1,1) for t in p+q);test(80,f'keduanya sah; P {len(p)-1} tindakan dan Q {len(q)-1}')
p=moves('URR'*2);q=moves('RUR'*2);assert p[-1]==q[-1] and p[1]!=q[1];test(81,'petak setelah tindakan pertama')
p='GGS'*3;q='GG'+'SGG'*2;draw=lambda ops:[i for i,x in enumerate(ops) if x=='G'];assert draw(p)==draw(q)==[0,1,3,4,6,7] and len(p)==9 and len(q)==8;test(82,'hanya Q memenuhi seluruh target; P membuat tiga goresan tepat tetapi berakhir satu petak sesudah ujung terakhir')
s='B'+'AAB'*4;indexes=[str(i) for i,c in enumerate(s,1) if c=='B'];test(83,', '.join(indexes))
ops='FFR'*5;trace=robot(ops);distinct=len({t[:2] for t in trace});test(84,f'{distinct} petak berbeda dan {ops.count(chr(70))} perpindahan')
s='ABBA'*3;test(85,str(sum(a==b for a,b in zip(s,s[1:]))))
paths=set(itertools.permutations('RRRU'));valid=[moves(p) for p in paths if (2,0) not in moves(p)];assert len(valid)==2 and (2,1) in set(valid[0])&set(valid[1]) and not all((1,0) in p for p in valid);test(86,'2 urutan; petak (2,1) pasti dilalui')
p=moves('RRU');q=moves('URR');assert (1,0) in p and (1,0) not in q and p[-1]==q[-1];test(87,'P terhalang sejak perpindahan pertama, sedangkan Q dapat mencapai tujuan')
s=('ABC'*4)[:-1].replace('B','');test(88,'–'.join(s))
s='TT_'*4+'K_'*3;test(89,f'{len(s)-s.count("_")} bunyi dan {s.count("_")} diam')
s='A'+('B'+'CC'+'B')*2+'A';test(90,f'{len(s)} huruf; A terakhir pada posisi {s.rfind("A")+1}')
assert robot('FFB'*3+'LFF',1)[-1]==(3,2,0);test(91,'tiga petak timur dan dua petak utara dari awal; menghadap utara')
a='RB'*3;b='R'+'BR'*2+'B';assert a==b and len(a)==6;test(92,'sama persis enam warna, meski batas pengulangannya berbeda')
solutions=[p for p in set(itertools.permutations('FFRR')) if robot(p)[-1]==(1,1,2)];assert solutions==[tuple('FRFR')];test(93,'M–K–M–K')
for start in range(1,4):
 p=moves('RRLRRL',(start,0));q=moves('RR',(start,0));assert p[-1]==q[-1] and all(1<=x<=10 for x,y in p) and len(p)!=len(q)
test(94,'posisi akhirnya sama pada ketiga awal, tetapi jejak dan banyak langkahnya tidak sama')
s=('A'+'BC'*3)*2;first=s.index('A');second=s.index('A',first+1);assert s[first+1:second]=='BC'*3;test(95,'6 huruf, yaitu tiga pasangan B–C')
solutions=[n for n in range(20) if n+1==5 and 2*n==8];assert solutions==[4];test(96,'4 kali; kedua catatan cocok')
assert robot('RF'*2)[-1][:2]==(1,-1) and robot('FR'*2)[-1][:2]==(1,1);test(97,'P satu timur dan satu selatan; Q satu utara dan satu timur')
s='ABA'*4;near=[i for i,c in enumerate(s) if c=='A' and ((i>0 and s[i-1]=='A') or(i+1<len(s) and s[i+1]=='A'))];test(98,f'{len(near)} huruf A')
candidates=['ABABABC','ABABACB','AABAABC','ABABABAC'];valid=[s for s in candidates if len(s)==7 and s[:2]*3==s[:6]];assert valid==['ABABABC'];test(99,'–'.join(valid[0]))
trace=moves('RUR'*2+'D');assert trace[-1]==(4,1) and len(trace)-1==7 and min(y for x,y in trace)==0;test(100,'ketiga syarat terpenuhi')
assert checks==list(range(61,101));print(json.dumps({'independent_models':len(checks),'question_numbers':checks,'result':'pass'}))
