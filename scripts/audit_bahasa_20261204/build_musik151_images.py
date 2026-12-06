"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-151';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-musik/07-membuat-pola-bunyi';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'musik2-07.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-musik2-pola-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
  y=151+i*91;card(d,(25,y,1135,y+81),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),z)
 return im,d








def patterns(title,rows,ons=False):
 n=len(rows[0][1]);im,d=base(175+len(rows)*115,title)
 w=920/n
 for k in range(n):text(d,200+w*(k+.5),105,str(k+1),30)
 for i,(lab,vs) in enumerate(rows):
  y=145+i*115;text(d,100,y+50,lab,32)
  for k,v in enumerate(vs):
   x=int(200+k*w);card(d,(x,y,x+int(w)-15,y+100),blue)
   if ons:
    # Vertical marker for onset start and mid-count
    l=x+20;m=x+int(w)//2
    for px in [l,m]:d.line((px,y+8,px,y+94),fill='#90a9b9',width=3)
    if v:
     for px in ([l] if v==1 else [l,m]):d.ellipse((px-12,y+38,px+12,y+62),fill='#397f6b',outline=ink,width=2)
   elif v:
    for j in range(v):
     px=x+(w-15)/2+ (j-(v-1)/2)*42
     d.ellipse((px-14,y+36,px+14,y+64),fill='#397f6b',outline=ink,width=2)
   else:text(d,x+(w-15)/2,y+50,'—',33)
 return im,d
im,d=patterns('Dua pola pendek',[('P',[1,2,0,1]),('Q',[0,1,1,2])])
save(33,im,'P1211 with third 0 =1201; Q0112; both four beats/four sounds, rests 3 and1')
def symbol(d,x,y,shape,c='#397f6b'):
 if shape=='square':d.rectangle((x-26,y-26,x+26,y+26),fill=c,outline=ink,width=3)
 elif shape=='circle':d.ellipse((x-29,y-29,x+29,y+29),fill=c,outline=ink,width=3)
 elif shape=='triangle':d.polygon([(x,y-32),(x-32,y+25),(x+32,y+25)],fill=c,outline=ink,width=3)
 elif shape=='star':
  import math
  points=[(x+(35 if k%2==0 else 16)*math.cos(math.pi*k/5-math.pi/2),y+(35 if k%2==0 else 16)*math.sin(math.pi*k/5-math.pi/2))for k in range(10)]
  d.polygon(points,fill=c,outline=ink)
im,d=base(360,'Kartu tiga ketukan')
for k,s in enumerate(['square','star','square']):
 x=175+k*280;card(d,(x,105,x+240,310),blue);text(d,x+120,143,str(k+1),29);symbol(d,x+120,228,s)
save(57,im,'square,star,square 1,2,1')
im,d=patterns('Catatan awal bunyi',[('Nara',[2,0,2,1])],ons=True)
save(63,im,'2,0,2,1; first markers start, second mid')
im,d=patterns('Dua pola dimainkan bersama',[('P',[2,0,2,0]),('Q',[1,1,1,1])],ons=True)
save(70,im,'P starts and middles 1&3; Q starts all four')
im,d=patterns('Dua versi pola Lala',[('P',[0,1,2,1]),('Q',[1,1,1,1])])
save(75,im,'P 0121 and Q1111; only P rest')
im,d=patterns('Tiga kartu yang mungkin dipilih',[('P',[1,2,0,1]),('Q',[1,0,2,1]),('R',[2,1,0,1])])
save(83,im,'P1201 Q1021 R2101')
im,d=patterns('Kartu sebelum dibalik',[('P',[1,2,1,0]),('Q',[1,1,2,0])])
save(84,im,'P1210 Q1120')
im,d=base(565,'Tiga kartu dan legendanya')
for i,(lab,seq,legend) in enumerate([('P',['circle','triangle','circle'],[('circle','Tepuk'),('triangle','Ketuk paha')]),('Q',['square','star','square'],[('star','Tepuk'),('square','Ketuk paha')]),('R',['square','star','square'],[('star','Ketuk paha'),('square','Tepuk')])]):
 y=110+i*145;card(d,(25,y,1135,y+135),blue);text(d,95,y+65,lab,31)
 for k,s in enumerate(seq):
  x=210+k*130;d.rounded_rectangle((x-52,y+20,x+52,y+115),radius=8,fill=bg,outline=ink,width=2);symbol(d,x,y+65,s)
 d.line((595,y+15,595,y+120),fill='#90a9b9',width=3)
 for j,(s,name) in enumerate(legend):
  yy=y+35+j*64;symbol(d,675,yy,s);text(d,930,yy,name,24)
save(87,im,'P circle T triangle paha; Q star T square paha; R star paha square T')
im,d=base(430,'Legenda untuk dua pemain')
for i,(lab,c,t)in enumerate([('Nia','Dua bunyi','Diam'),('Oki','Diam','Dua bunyi')]):
 x=30+i*565;card(d,(x,95,x+535,390),blue);text(d,x+267,140,lab,31)
 symbol(d,x+92,220,'circle');text(d,x+315,220,c,27)
 symbol(d,x+92,320,'triangle');text(d,x+315,320,t,27)
save(95,im,'Nia circle 2 triangle 0; Oki reverse')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='151',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original rhythmic pattern and onset diagrams with local symbol legends; no audio claims.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
