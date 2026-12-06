from pathlib import Path
import hashlib,json,itertools
S=Path(__file__).resolve().parent/'stage-82';f=S/'PLAN.json';p=json.loads(f.read_text());e={q['number']:q for q in p['entries']};checks={}
def ck(n,a,proof):
 q=e[n];assert q['new_options'][q['correct']]==a,(n,a,q['new_options'][q['correct']]);checks[str(n)]={'answer':a,'proof':proof}
def only(rows,test):
 v=[r[0]for r in rows if test(r[1:])];assert len(v)==1,v;return v[0]
ck(2,'Q','ear')
ck(5,only([('P','C','Y'),('Q','T','R'),('R','T','Y'),('S','S','Y')],lambda x:x==('T','Y')),'triangle yellow')
ck(8,'empat','four marks')
ck(11,'P','parallel stripes only')
ck(14,'S','heard clap')
rs={'P':'RBRGBY','Q':'RRBRRG'}
ck(17,max(rs,key=lambda k:rs[k].count('R')),'2 vs 4 red dots')
ck(20,'S','tongue')
ck(23,'Q','texture tactile')
ck(26,'letak bola berubah','left then right versus same box position')
ck(28,'tiga',str(1+2))
ck(29,'R','round not taste')
rs={'P':('C','B'),'Q':('T','B'),'R':('S','R'),'S':('C','R')}
v=[a for a,b in rs.items() if b[0]=='C'];assert len({rs[k][1]for k in v})==2
ck(31,' dan '.join(v),'two circles distinct colors')
ck(34,only([('P','visual','sound'),('Q','touch','smell'),('R','sound','sound'),('S','smell','visual')],lambda x:x[0]==x[1]),'correct modality')
ck(37,', '.join({'H':'kuat','L':'pelan'}[x]for x in 'HLLH'),'HLLH')
ck(40,only([('P',1,1),('Q',1,0),('R',0,1),('S',0,0)],lambda x:x==(1,0)),'seen, not recorded sound')
ck(43,only([('P','G','smooth'),('Q','R','rough'),('R','Y','smooth'),('S','G','rough')],lambda x:x==('G','rough')),'green and rough')
ck(46,'P','blue + aroma')
ck(49,only([('P','CCT'),('Q','CCCTS'),('R','CCCT'),('S','CCCTT')],lambda x:x[0].count('C')==3 and x[0].count('T')==1 and 'S'not in x[0]),'3C1T no S')
ck(52,'P','no nonvisual claims')
ck(55,only([('P','GGBBB'),('Q','GBGBB'),('R','BGGBB'),('S','GBBGB')],lambda x:x[0]=='GBGBB'),'eye ear eye ear ear')
ck(58,only([('P',1,1),('Q',0,1),('R',1,0),('S',0,0)],lambda x:x==(1,0)),'smell yes/no')
ck(61,only([('P',['CB','CB','CB','TY']),('Q',['CB','CR','TY']),('R',['CB','CB','TB']),('S',['CB','CB','TY'])],lambda x:x[0].count('CB')==2 and x[0].count('TY')==1 and not any(t.endswith('R')for t in x[0])),'2 blue C, 1 yellow T, no red')
ck(63,only([('P','B',0),('Q','B',1),('R','Y',1),('S','G',1)],lambda x:x[0]in{'B','Y'} and x[0]!='Y' and x[1]==1),'blue and not smooth')
ck(65,only([('P','HHLLL'),('Q','HLHL'),('R','LHLHL'),('S','HLHLH')],lambda x:len(x[0])==5 and x[0].count('H')==2 and 'HH'not in x[0]),'5, 2H nonadjacent')
ck(67,only([('P','B','B',1,1),('Q','B','B',1,0),('R','R','B',1,0),('S','B','B',0,1)],lambda x:x[0]==x[1] and x[2:]==(1,0)),'color same, sound yes then no')
rows=[('P','red','A'),('Q','red','B'),('R','blue','A'),('S','blue','C')]
v=[(a[0],b[0])for a,b in itertools.combinations(rows,2)if a[1]!=b[1]and a[2]==b[2]];assert v==[('P','R')]
ck(69,' dan '.join(v[0]),'different colors, same illumination')
ck(71,only([('P','BGGBB'),('Q','GBGBB'),('R','BGBGB'),('S','BGGBG')],lambda x:len(x[0])==5 and x[0][0]=='B'and 'GG'in x[0]and x[0][-1]=='B'),'5 symbols, B first, GG consecutive, B last')
ck(73,'P','both red and differing line count2/3')
ck(75,only([('P',1,0,1),('Q',0,1,1),('R',1,1,0),('S',1,1,1)],lambda x:x==(1,1,1)),'all 3 reported')
ck(77,only([('P','VVV'),('Q','VAS'),('R','VVA'),('S','VAT')],lambda x:set(x[0])=={'V','A'}),'only visual and audio, both')
s='BG?GB';missing=[a for a in 'BG'if s.replace('?',a).count('B')==3 and s.replace('?',a).count('G')==2];assert missing==['B']
ck(79,missing[0],'2B2G known, need3B2G')
ck(80,'tiga warna dan tiga bentuk',str((2+1,2+1)))
ck(81,only([('P','L','L','B'),('Q','L','LB','B'),('R','B','LB','B'),('S','L','LB','L')],lambda x:x==('L','LB','B')),'light; both; sound')
ck(83,only([('P','R','rough',0),('Q','B','smooth',0),('R','R','smooth',0),('S','R','smooth',1)],lambda x:x==('R','smooth',0)),'red smooth unaware sound')
ck(85,only([('P','R','R',1,1),('Q','R','G',1,0),('R','R','G',0,0),('S','R','G',1,1)],lambda x:x[0]!=x[1]and x[2:]==(1,1)),'color changed sound both')
ck(86,'foto kedua memiliki satu lingkaran lebih banyak, satu persegi lebih sedikit; penyebab perubahan tidak diketahui',str((4-3,1-2)))
ck(87,only([('P','round','B','smooth'),('Q','round','B','rough'),('R','square','B','rough')],lambda x:x==('round','B','rough')),'three criteria')
a,b='HHLHL','LHLHL';assert len(a)==len(b)==5 and a.count('H')-b.count('H')==1
ck(89,'P memiliki satu bunyi kuat lebih banyak daripada Q','3H vs2H')
rows=[('P','A',1),('Q','B',1),('R','C',2),('S','A',2)]
v=[(a[0],b[0])for a,b in itertools.combinations(rows,2)if a[1]==b[1]and a[2]!=b[2]];assert v==[('P','S')]
ck(91,' dan '.join(v[0]),'same paper A distinct illumination')
ck(93,only([('P','V','I'),('Q','V','A'),('R','V','V'),('S','A','I')],lambda x:set(x)=={'V','A'}),'one visual one auditory no inference')
ck(95,only([('P',1,1,'unknown'),('Q',0,1,'unknown'),('R',1,0,'unknown'),('S',1,1,'guess')],lambda x:x==(1,1,'unknown')),'known color and sound, no texture claim')
ck(96,'lima',str(4+3-2))
ck(97,only([('P','BBGBB'),('Q','BGGBBB'),('R','BGBGB'),('S','BGBBBG')],lambda x:x[0].count('B')==4 and x[0].count('G')==2 and x[0].endswith('G')),'4B,2G,lastG')
ck(100,only([('P',0,1,0,'unknown'),('Q',1,1,1,'unknown'),('R',1,1,0,'unknown'),('S',1,1,0,'guess')],lambda x:x==(1,1,0,'unknown')),'form/color recorded, sound and taste unknown')
(S/'UJI-INDRA.json').write_text(json.dumps({'status':'passed','count':len(checks),'plan_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'scope':'Selected visual, modality, sequence and logic reference checks; no audio perception or medical tests.','checks':checks},ensure_ascii=False,indent=2)+'\n')
print(len(checks),'reference checks')
