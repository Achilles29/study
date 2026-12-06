"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-153';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-rupa/01-garis-warna-dan-pola';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'rupa2-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-rupa2-garis-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def foot(d,x,y,t,c):
 d.rounded_rectangle((x-28,y-55,x+28,y+55),radius=22,fill=c,outline=ink,width=3);text(d,x,y,t,27)
def table(title,heads,rows,xs=None,headz=26,z=29):
 if xs is None:xs=[int(1160*(i+.5)/len(heads))for i in range(len(heads))]
 im,d=base(180+len(rows)*91,title)
 for x,t in zip(xs,heads):text(d,x,105,t,headz)
 for i,row in enumerate(rows):
  y=153+i*91;card(d,(25,y,1135,y+81),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),z)
 return im,d









red='#c85151';yellow='#ebc35c';bcolor='#367ca6'
def shape(d,x,y,k,c=blue,r=32):
 if k=='circle':d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
 elif k=='triangle':d.polygon([(x,y-r),(x-r,y+r),(x+r,y+r)],fill=c,outline=ink,width=3)
 elif k=='square':d.rectangle((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
im,d=base(350,'Dua goresan lurus')
for y,lab,w in [(145,'P',7),(265,'Q',24)]:
 card(d,(25,y-48,1135,y+48),blue);text(d,150,y,lab,31);d.line((310,y,975,y),fill=bcolor,width=w)
save(9,im,'P thin Q thick, same endpoints and length')
im,d=base(420,'Empat arah garis')
for i,(lab,ends)in enumerate([('P',(0,-95,0,95)),('Q',(-92,0,92,0)),('R',(-80,75,80,-75)),('S',(-80,-75,80,75))]):
 x=25+i*283;cx=x+130;card(d,(x,100,x+265,385),blue);text(d,cx,140,lab,31)
 x1,y1,x2,y2=ends;d.line((cx+x1,260+y1,cx+x2,260+y2),fill=bcolor,width=9)
save(11,im,'P vertical Q horizontal R slope up S slope down')
def strips(title,rows,cols=6):
 im,d=base(130+len(rows)*115,title)
 for i,(lab,seq)in enumerate(rows):
  y=90+i*115;card(d,(25,y,1135,y+100),blue);text(d,110,y+50,lab,32)
  for k,item in enumerate(seq):
   x=220+k*(850/max(cols-1,1))
   if item is None:continue
   if isinstance(item,str):kind,c=item,'#b5d4df'
   else:kind,c=item
   shape(d,x,y+50,kind,c,31)
 return im,d
im,d=strips('Empat hiasan bentuk',[('P',['circle','triangle','circle','triangle']),('Q',['circle','circle','triangle','triangle']),('R',['triangle','circle','triangle','circle']),('S',['triangle','triangle','circle','circle'])],4)
save(14,im,'P circle triangle circle triangle')
P=[('circle',red),('triangle',yellow),('triangle',yellow)]*2
Q=[('circle',red),('triangle',yellow),('triangle',yellow),('triangle',yellow),('circle',red),('triangle',yellow)]
RR=[('circle',red),('triangle',yellow),('triangle',yellow),('circle',red),('triangle',yellow),('circle',red)]
SS=[('triangle',yellow),('circle',red),('triangle',yellow)]*2
im,d=strips('Empat pilihan hiasan pita',[('P',P),('Q',Q),('R',RR),('S',SS)],6)
save(31,im,'P red circle two yellow triangles repeated twice; other pattern rows differ')
im,d=base(360,'Pita sembilan posisi')
for k in range(9):
 x=28+k*123;card(d,(x,118,x+111,300),blue);text(d,x+55,153,str(k+1),27)
 if k==4:text(d,x+55,225,'?',43)
 else:
  w=44 if k%3==0 else 82;d.line((x+55-w//2,225,x+55+w//2,225),fill=bcolor,width=8)
save(46,im,'SLL S?L SLL, missing 5 long')
im,d=base(340,'Satu bagian motif')
card(d,(220,96,940,295),blue)
for x in [355,505]:d.ellipse((x-18,176,x+18,212),fill=bcolor,outline=ink,width=2)
d.line((670,192,830,192),fill=bcolor,width=9)
save(58,im,'two dots and one line')
im,d=base(420,'Dua lembar bening')
for i,(lab,colors)in enumerate([('P',[red,bcolor]),('Q',[bcolor,red])]):
 x=35+i*560;card(d,(x,100,x+530,385),blue);text(d,x+265,140,lab,31)
 for j,c in enumerate(colors):
  cx=x+135+j*260
  d.line((cx,195,cx,310),fill=c,width=14)
  text(d,cx,346,'Merah'if c==red else'Biru',24)
save(67,im,'P red left blue right; Q blue left red right')
im,d=strips('Pola awal enam keping',[('Awal',['circle','triangle']*3)])
# label each position under strip? numbered directly above in unused area would conflict title; order apparent.
save(75,im,'circle triangle circle triangle circle triangle')
im,d=base(360,'Susunan sebelum disunting')
for k in range(3):card(d,(135+k*320,105,425+k*320,310),blue)
def arrow(d,cx,cy,sgn):
 a=cx-78*sgn;b=cx+65*sgn
 d.line((a,cy,b,cy),fill=bcolor,width=13)
 d.polygon([(b+25*sgn,cy),(b-12*sgn,cy-24),(b-12*sgn,cy+24)],fill=bcolor)
arrow(d,280,206,1);shape(d,600,206,'circle','#b5d4df',40);arrow(d,920,206,-1)
save(82,im,'right arrow, circle, left arrow')
im,d=base(440,'Tiga contoh garis')
for i,(lab,c,w)in enumerate([('A',red,7),('B',bcolor,7),('C',bcolor,22)]):
 y=105+i*105;card(d,(25,y,1135,y+95),blue);text(d,115,y+48,lab,30);d.line((275,y+48,875,y+48),fill=c,width=w)
 text(d,1005,y+48,'Merah'if c==red else'Biru',23)
save(83,im,'A red thin B blue thin C blue thick, same path and background')
im,d=base(520,'Tiga lapisan kertas warna')
for k in range(6):text(d,342+k*134,110,str(k+1),28)
for i,(lab,c,lo,hi)in enumerate([('Merah',red,1,4),('Kuning',yellow,2,5),('Biru',bcolor,3,6)]):
 y=155+i*115;card(d,(25,y,1135,y+96),blue);text(d,145,y+48,lab,28)
 for k in range(1,7):
  x=310+(k-1)*134
  d.rectangle((x,y+18,x+64,y+78),fill=c if lo<=k<=hi else bg,outline='#90a9b9',width=2)
save(85,im,'red covers1–4, yellow2–5, blue3–6')
im,d=base(430,'Dua susunan garis pada posisi berjarak sama')
for k in range(1,7):text(d,318+(k-1)*145,107,str(k),28)
for i,(lab,c,p)in enumerate([('Merah',red,{2,6}),('Biru',bcolor,{1,4})]):
 y=150+i*120;card(d,(25,y,1135,y+100),blue);text(d,155,y+50,lab,29)
 for k in range(1,7):
  x=318+(k-1)*145;d.line((x,y+15,x,y+85),fill=c if k in p else '#c9d6dd',width=12 if k in p else 2)
save(99,im,'red2,6 blue1,4; line positions equally spaced')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='153',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original art diagrams: lines, shapes, color motifs, overlay and spacing, original assets retained.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
