"""Original illustrations and fictional records of ordinary materials, no real-world safety certification."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-98';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/02-pola-dan-pengulangan';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#283d51';blue='#4690b8';yellow='#efc85b';green='#6da781';red='#c9625d';grey='#a0aab0';brown='#b18459';pale='#fffdf6';bg='#eff5f8';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def tx(d,x,y,t,z=24,c=ink):d.multiline_text((x,y),str(t),font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=4)
def rect(d,b,c=pale):d.rounded_rectangle(b,radius=9,fill=c,outline='#a0b7c7',width=3)
def line(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def ellipse(d,b,c):d.ellipse(b,fill=c,outline=ink,width=2)
def base(w,h,t):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);tx(d,w/2,36,t,29);return im,d
def drop(d,x,y,s=1):
 d.polygon([(x,y-31*s),(x-18*s,y-2*s),(x-18*s,y+12*s),(x,y+25*s),(x+18*s,y+12*s),(x+18*s,y-2*s)],fill=blue,outline=ink);d.ellipse((x-18*s,y-8*s,x+18*s,y+28*s),fill=blue,outline=ink,width=2)
def state(d,x,y,k,s=1):
 if k=='round':ellipse(d,(x-43*s,y-43*s,x+43*s,y+43*s),green)
 elif k=='flat':d.rounded_rectangle((x-60*s,y-20*s,x+60*s,y+20*s),radius=int(15*s),fill=green,outline=ink,width=3)
 elif k=='square':rect(d,(x-40*s,y-40*s,x+40*s,y+40*s),green)
 elif k=='oval':ellipse(d,(x-52*s,y-31*s,x+52*s,y+31*s),green)
 elif k=='unknown':tx(d,x,y,'?',38)
 else:raise ValueError(k)
def star(d,x,y,r=50,c=yellow):
 pts=[(x+(r if j%2==0 else r*.45)*math.cos(j*math.pi/5-math.pi/2),y+(r if j%2==0 else r*.45)*math.sin(j*math.pi/5-math.pi/2))for j in range(10)]
 d.polygon(pts,fill=c,outline=ink)
def item(d,x,y,k,s=1):
 def pt(a,b):return(x+a*s,y+b*s)
 def p(v,c):d.polygon([pt(*a)for a in v],fill=c,outline=ink)
 def r(a,b,c,e,fill):d.rectangle((*pt(a,b),*pt(c,e)),fill=fill,outline=ink,width=2)
 def l(v,col=ink,w=3):line(d,[pt(*a)for a in v],col,w)
 if k=='wood':
  p([(-55,-35),(45,-35),(65,-56),(-35,-56)],'#c69d73');r(-55,-35,45,40,brown);p([(45,-35),(65,-56),(65,16),(45,40)],'#966744')
  l([(-42,-13),(26,-13)],'#8c613b',2);l([(-42,3),(26,3)],'#8c613b',2)
 elif k=='sponge':
  rect(d,(*pt(-65,-35),*pt(65,35)),yellow)
  for a,b,radius in [(-40,-17,5),(-14,-20,7),(28,-16,6),(43,10,6),(-45,15,8),(-9,15,5),(17,6,7)]:ellipse(d,(*pt(a-radius,b-radius),*pt(a+radius,b+radius)),'#d69e31')
 elif k=='stone':ellipse(d,(*pt(-56,-32),*pt(56,35)),grey);l([(-30,-15),(-10,-20),(10,-16)],'#d5dadf',4)
 elif k=='ruler':
  r(-85,-17,85,17,blue)
  for i in range(11):l([(-75+15*i,-15),(-75+15*i,4 if i%5==0 else -5)],pale,2)
 elif k=='spoon':
  ellipse(d,(*pt(-35,-54),*pt(35,9)),grey);rect(d,(*pt(-10,0),*pt(10,67)),grey)
 elif k in ('boxplastic','boxcard'):
  c=blue if k=='boxplastic'else brown
  p([(-64,-15),(-30,-42),(64,-42),(30,-15)],'#b6cdd9' if k=='boxplastic' else '#d7b28e')
  p([(-64,-15),(30,-15),(30,45),(-64,45)],c);p([(30,-15),(64,-42),(64,17),(30,45)],'#669eb6' if k=='boxplastic'else '#946b49')
 elif k=='sheet':
  p([(-62,-42),(60,-42),(78,29),(-46,44)],'#d9bc91')
 elif k=='fold':
  p([(-67,-36),(1,-36),(1,44),(-67,44)],'#e8c68b');p([(1,-36),(60,-56),(60,23),(1,44)],'#b38351');l([(1,-36),(1,44)],ink,4)
 elif k=='ball':ellipse(d,(*pt(-46,-46),*pt(46,46)),green)
 elif k=='flat':rect(d,(*pt(-65,-16),*pt(65,16)),yellow)
 else:raise ValueError(k)
names={'wood':'Balok kayu','sponge':'Spons','stone':'Batu','ruler':'Penggaris plastik','spoon':'Sendok logam','boxplastic':'Kotak plastik','boxcard':'Kotak karton','sheet':'Lembar karton','fold':'Kertas terlipat','ball':'Bola','flat':'Busa pipih'}
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'ko1-02.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-koding-ulang-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
 if p.exists():assert p.read_bytes()==data,fn
 else:p.write_bytes(data)
 files[fn]=hashlib.sha256(data).hexdigest();cards[str(n)]={'file':fn,'answer':ans,'description':desc}
def table(n,title,heads,rows,ans,desc,w=1170,widths=None):
 h=74+82*(len(rows)+1)+12;im,d=base(w,h,title);rect(d,(20,76,w-20,h-10));weights=widths or [1]*len(heads);edges=[30]
 for z in weights:edges.append(edges[-1]+(w-60)*z/sum(weights))
 def cell(a,b,y,t,z=23):
  t=str(t);f=ImageFont.truetype(font,z)
  while max(f.getlength(x)for x in t.splitlines())>b-a-16 and z>13:z-=1;f=ImageFont.truetype(font,z)
  tx(d,(a+b)/2,y,t,z)
 for j,t in enumerate(heads):cell(edges[j],edges[j+1],116,t,21)
 for i,row in enumerate(rows):
  y=76+82*(i+1);line(d,[(30,y),(w-30,y)],'#a7bcc9',2)
  for j,t in enumerate(row):cell(edges[j],edges[j+1],y+41,t)
 save(n,im,ans,desc)


def shp(d,x,y,k,r=36):
 if k=='circle':ellipse(d,(x-r,y-r,x+r,y+r),blue)
 elif k=='square':d.rectangle((x-r,y-r,x+r,y+r),fill=green,outline=ink,width=3)
 elif k=='triangle':d.polygon([(x,y-r),(x+r,y+r),(x-r,y+r)],fill=red,outline=ink)
 elif k=='star':
  pts=[(x+(r if j%2==0 else .43*r)*math.cos(j*math.pi/5-math.pi/2),y+(r if j%2==0 else .43*r)*math.sin(j*math.pi/5-math.pi/2))for j in range(10)];d.polygon(pts,fill=yellow,outline=ink)
 else:raise ValueError(k)
def grid(n,title,rows,cols,marks,ans,desc,footer=None):
 cell=118;w=max(700,cols*cell+100);h=80+rows*cell+65+(35 if footer else 0);im,d=base(w,h,title);x=(w-cols*cell)/2;y=78
 for r in range(rows):
  for c in range(cols):
   a=x+c*cell;b=y+r*cell;k=marks.get((c,r),'')
   fill='#f2f5f6' if not k else ('#f4dddd' if k=='X'else '#d9efda'if k.startswith('MULAI') else pale)
   d.rectangle((a,b,a+cell,b+cell),fill=fill,outline='#7392a9',width=3)
   center=(a+cell/2,b+cell/2)
   if k in ('circle','square','triangle','star'):shp(d,*center,k,34)
   elif k=='bluecircle':shp(d,*center,'circle',34)
   elif k:tx(d,*center,k,21 if len(k)>1 else 38)
 tx(d,w/2,78+rows*cell+28,'Satu panah = satu petak; arah mengikuti halaman.',20)
 if footer:tx(d,w/2,78+rows*cell+58,footer,19)
 save(n,im,ans,desc)

def shp2(d,x,y,k,r=35):
 if k=='moon':
  d.ellipse((x-r,y-r,x+r,y+r),fill='#96a5d0',outline=ink,width=2);d.ellipse((x-r*.1,y-r-2,x+r*1.25,y+r*.5),fill=pale)
 elif k=='sun':
  ellipse(d,(x-r*.61,y-r*.61,x+r*.61,y+r*.61),yellow)
  for j in range(8):
   a=j*math.pi/4;line(d,[(x+math.cos(a)*r*.76,y+math.sin(a)*r*.76),(x+math.cos(a)*r,y+math.sin(a)*r)],'#b58120',3)
 elif k=='big':shp(d,x,y,'square',r)
 elif k=='small':shp(d,x,y,'square',r*.55)
 elif k=='?':tx(d,x,y,'?',38)
 elif k in ['star','circle','triangle','square']:shp(d,x,y,k,r)
 else:tx(d,x,y,k,27)
def rows(n,title,seqs,ans,desc,number=False):
 w=1220;rh=104 if not number else 122;h=80+rh*len(seqs)+15;im,d=base(w,h,title)
 for i,(lab,seq)in enumerate(seqs):
  y=78+i*rh;tx(d,74,y+40,lab,22)
  gap=min(100,1050/len(seq));x=155+(1050-gap*len(seq))/2
  for j,k in enumerate(seq):
   a=x+j*gap;rect(d,(a,y+4,a+gap-9,y+85));shp2(d,a+(gap-9)/2,y+44,k,min(31,(gap-16)/2))
   if number:tx(d,a+(gap-9)/2,y+102,j+1,17)
 save(n,im,ans,desc)
def loopbox(d,box,count,seq,sz=37):
 x,y,X,Y=box;rect(d,box,'#e1eddc');tx(d,(x+X)/2,y+27,'ULANG '+str(count)+' KALI',23)
 gap=(X-x-34)/len(seq)
 for i,k in enumerate(seq):
  cx=x+17+(i+.5)*gap;rect(d,(cx-gap*.43,y+55,cx+gap*.43,Y-12));shp2(d,cx,(y+55+Y-12)/2,k,min(sz,gap*.35))
def group(n,title,groups,ans,desc):
 w=1220;im,d=base(w,345,title)
 gap=(w-50)/len(groups)
 for i,seq in enumerate(groups):
  x=25+i*gap;rect(d,(x,90,x+gap-15,298),'#dce8d8');tx(d,x+(gap-15)/2,116,'Blok '+str(i+1),23)
  cg=(gap-25)/len(seq)
  for j,k in enumerate(seq):
   a=x+5+j*cg;rect(d,(a,155,a+cg-7,277));shp2(d,a+(cg-7)/2,214,k,min(40,cg*.35))
 save(n,im,ans,desc)
group(3,'Dua blok bentuk',[['star','square','circle'],['star','square','?']],'lingkaran','star square circle')
rows(7,'Empat pita bentuk',[('P',['square','square','circle','circle']),('Q',['square','circle','square','circle']),('R',['circle','square','circle','square']),('S',['square','circle','circle','square'])],'Q','square circle repeated twice')
group(11,'Pita dengan batas blok',[['triangle','circle'],['triangle','circle'],['triangle','circle']],'tiga blok','three enclosed blocks')
group(15,'Pola ukuran',[['big','small','small'],['?','small','small']],'kotak besar','first position per block large')
im,d=base(850,325,'Program bentuk');loopbox(d,(120,85,730,296),2,['star','circle'])
save(21,im,'bintang dan lingkaran','one each per block times2')
grid(26,'Token pada satu baris',1,5,{(0,0):'MULAI',(1,0):'P',(2,0):'Q',(3,0):'R',(4,0):'S'},'R','right3')
def patt(d,x,y,shape,pat):
 a=Image.new('L',(92,92));q=ImageDraw.Draw(a)
 if shape=='C':q.ellipse((3,3,88,88),fill=255)
 else:q.polygon([(46,3),(88,88),(3,88)],fill=255)
 t=Image.new('RGB',(92,92),'#a5c4d8');q=ImageDraw.Draw(t)
 if pat=='G':
  for i in range(-92,100,16):q.line([(i,0),(i+92,92)],fill=ink,width=4)
 else:
  for i in range(12,92,18):
   for j in range(12,92,18):q.ellipse((i-3,j-3,i+3,j+3),fill=ink)
 d._image.paste(t,(int(x-46),int(y-46)),a)
 if shape=='C':d.ellipse((x-43,y-43,x+42,y+42),outline=ink,width=2)
 else:d.polygon([(x,y-43),(x+42,y+42),(x-43,y+42)],outline=ink,width=3)
im,d=base(1040,330,'Pola bentuk dan isi')
for i,(sh,pa)in enumerate([('C','G'),('T','G'),('C','D'),('?',None),('C','G'),('T','G')]):
 x=30+i*165;rect(d,(x,89,x+153,277))
 if sh=='?':tx(d,x+76,166,'?',48)
 else:patt(d,x+76,166,sh,pa)
 tx(d,x+76,249,i+1,23)
save(32,im,'segitiga berbintik','alternating shape, pair-fill')
rows(35,'Pita target dan empat blok',[('Target',['square','star','star','square','star','star']),('P',['square','star','circle']),('Q',['star','square','star']),('R',['square','star','star']),('S',['square','square','star'])],'R','square star star')
im,d=base(1100,350,'Program satu awal dan satu akhir')
rect(d,(35,100,220,300));shp2(d,128,190,'triangle');tx(d,128,262,'Awal',22)
loopbox(d,(255,88,845,307),3,['star','circle'])
rect(d,(880,100,1065,300));shp2(d,973,190,'square');tx(d,973,262,'Akhir',22)
save(38,im,'tiga bintang','3 loops one star each')
grid(41,'Papan pengulangan',4,4,{(0,3):'MULAI',(2,1):'S',(1,2):'P',(2,2):'Q',(1,1):'R'},'S','right up twice')
rows(44,'Satu blok kartu',[('Blok',['square','star','square'])],'enam kartu','two squares per block')
rows(47,'Pita empat blok',[('Pita',['sun','moon','star','sun','moon','star','sun','?','star','sun','moon','star'])],'bulan','period3 index8',number=True)
# program and result options shown on the same figure
def progrows(n,title,prefix_k,count,body,suffix_k,opts,ans,desc):
 w=1220;h=815;im,d=base(w,h,title)
 rect(d,(22,78,200,262));shp2(d,111,154,prefix_k);tx(d,111,235,'Awal',22)
 loopbox(d,(225,78,995,262),count,body)
 rect(d,(1020,78,1198,262));shp2(d,1109,154,suffix_k);tx(d,1109,235,'Akhir',22)
 for i,seq in enumerate(opts):
  y=290+i*123;tx(d,70,y+47,'PQRS'[i],24);gap=min(125,1070/len(seq));x=135+(1050-gap*len(seq))/2
  for j,k in enumerate(seq):
   a=x+j*gap;rect(d,(a,y,a+gap-9,y+96));shp2(d,a+(gap-9)/2,y+48,k,min(34,(gap-16)/2))
 save(n,im,ans,desc)
progrows(50,'Program dan empat hasil','triangle',2,['star','circle'],'square',[
 ['triangle','star','circle','star','circle','square'],['triangle','star','circle','square','star','circle'],['triangle','star','star','circle','circle','square'],['triangle','circle','star','circle','star','square']],'P','prefix triangle then SC twice and square')
rows(53,'Empat pita yang sama jumlahnya',[('P',['circle','circle','triangle','triangle']),('Q',['circle','triangle','circle','triangle']),('R',['triangle','circle','triangle','circle']),('S',['triangle','triangle','circle','circle'])],'Q','CTCT')
im,d=base(1100,365,'Dua program dengan jumlah ulang sama')
tx(d,116,183,'P',30);tx(d,660,183,'Q',30)
loopbox(d,(150,85,525,325),2,['star','star','circle'],28)
loopbox(d,(695,85,1070,325),2,['star','circle','circle'],28)
save(56,im,'P','four stars vs two')
rows(59,'Blok dan empat pita hasil',[('Blok',['circle','star','square']),('P',['circle','star','square','circle','star','square']),('Q',['star','star','square','circle','circle','square']),('R',['star','square','square','circle','star','circle']),('S',['circle','star','square','circle','triangle','square'])],'S','mismatches P0 Q2 R3 S1',number=True)
im,d=base(1100,365,'Dua kotak Ulang dan satu pemisah')
loopbox(d,(30,90,430,316),2,['A']);rect(d,(460,90,625,316));tx(d,542,204,'X',45)
loopbox(d,(655,90,1070,316),2,['B','C'])
save(62,im,'A-A-X-B-C-B-C','AA X BCBC')
im,d=base(980,485,'Pengulangan di dalam pengulangan')
rect(d,(85,82,895,447),'#e4eddb');tx(d,490,110,'ULANG 2 KALI',27)
rect(d,(145,147,835,247));shp2(d,300,196,'star');tx(d,555,196,'Buat 1 bintang',24)
loopbox(d,(145,268,835,420),3,['circle'],28)
save(67,im,'2 bintang, 6 lingkaran','outer2 inner3')
im,d=base(1060,480,'Dua pola untuk satu kartu')
rect(d,(40,88,1020,228));tx(d,200,156,'Bentuk berulang',23)
shp2(d,540,156,'circle');shp2(d,745,156,'triangle')
rect(d,(40,250,1020,430));tx(d,200,335,'Isi berulang',23)
for x,p in [(480,'G'),(675,'D'),(870,'D')]:patt(d,x,331,'C',p)
save(70,im,'segitiga berbintik','shape cycle C,T; fill G,D,D')
grid(73,'Papan token pengulangan',4,4,{(1,0):'MULAI →',(1,2):'R',(2,1):'P',(2,2):'Q',(1,1):'S'},'R','right/down then down/left => (1,2)')
# Target plus tabular programs
def program_options(n,title,seq,choices,ans,desc):
 w=1250;h=640;im,d=base(w,h,title)
 rect(d,(20,78,w-20,205));tx(d,120,140,'Target',23);gap=min(105,1000/len(seq));start=210+(1000-gap*len(seq))/2
 for j,k in enumerate(seq):shp2(d,start+(j+.5)*gap,142,k,min(33,gap*.33))
 rect(d,(20,226,w-20,h-18))
 for i,(k,t)in enumerate(choices):
  y=230+91*i;tx(d,72,y+41,k,25);tx(d,675,y+41,t,25);line(d,[(33,y+85),(w-33,y+85)],'#a7bcc9',2)
 save(n,im,ans,desc)
program_options(76,'Pita target dan empat program',['star','square','star','square','star','square','triangle'],[
 ('P','Ulang 3 kali (bintang, kotak, segitiga)'),
 ('Q','Ulang 3 kali (bintang, kotak), lalu segitiga'),
 ('R','Ulang 2 kali (bintang, kotak), lalu segitiga'),
 ('S','Ulang 3 kali (kotak, bintang), lalu segitiga')],'Q','BS BS BS T')
rows(79,'Dua pola diteruskan ke kanan',[('Angka',['1','2','3','1','2','3']),('Bentuk',['star','circle','star','circle','star','circle'])],'angka 2 dan bintang','index11: cycle3 slot2, odd star')
rows(82,'Blok dan pita hasil',[('Blok',['circle','triangle','star']),('Hasil',['circle','triangle','star','circle','triangle','star','circle','square','star'])],'posisi 8; segitiga','mismatch8',number=True)
im,d=base(1100,365,'Program dengan angka Ulang kosong')
rect(d,(35,90,245,320));shp2(d,140,180,'triangle');tx(d,140,270,'Awal',22)
loopbox(d,(280,90,1060,320),'?',['circle','star','star'])
save(85,im,'empat','12 other /3')
table(87,'Empat program pola',['Kode','Isi satu blok','Jumlah ulang'],[['P','Kotak, segitiga, segitiga','2'],['Q','Segitiga, segitiga, kotak','3'],['R','Segitiga, kotak, kotak','2'],['S','Segitiga, segitiga, kotak','2']],'S','only S counts and ends square',widths=[.5,2.5,1])
im,d=base(1160,365,'Program yang memiliki STOP')
loopbox(d,(35,90,465,315),2,['A','B']);rect(d,(495,90,650,315),'#f1d2ce');tx(d,572,199,'STOP',32)
loopbox(d,(680,90,1125,315),3,['C'])
save(90,im,'A-B-A-B','do only first block')
table(93,'Dua program dengan blok sama',['Program','Jumlah pengulangan'],[['P','3'],['Q','2']],'enam bintang','9 /3*2')
program_options(97,'Pita target dan pilihan program',['circle','star','square','circle','star','square','✓'],[
 ('P','Ulang 3 kali (lingkaran, bintang, kotak), lalu ✓'),
 ('Q','Ulang 2 kali (bintang, lingkaran, kotak), lalu ✓'),
 ('R','Ulang 2 kali (lingkaran, bintang, kotak), lalu ✓'),
 ('S','Ulang 2 kali (lingkaran, bintang, kotak, ✓)')],'R','CSB CSB check')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'ko1-02.txt').read_text().splitlines()if '[GAMBAR:1]'in x}-{63}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'98','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original fictional loop blocks and pattern illustrations; old #63 retained.','cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
