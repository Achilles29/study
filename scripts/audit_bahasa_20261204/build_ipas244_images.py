"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-244';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/ipas/04-benda-dan-perubahan-wujud-sehari-hari'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'ipas3-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-ipas3-wujud-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def rr(d,b,c,r=13):d.rounded_rectangle(b,radius=r,fill=c,outline=ink,width=3)
def note(n,title,t,desc,color='white',h=510):
 im,d=base(title,h);rr(d,(135,105,965,h-65),color,22);label(d,550,(h+40)//2,t,35);save(n,im,desc)
def table(n,title,rows,desc,w=1250,z=29):
 h=155+len(rows)*85
 im,d=base(title,h,w)
 cell=(w-100)/len(rows[0])
 for r,row in enumerate(rows):
  for c,t in enumerate(row):
   x=50+c*cell;y=100+r*85
   d.rectangle((x,y,x+cell,y+85),fill=blue if r==0 else 'white',outline=ink,width=3)
   label(d,x+cell/2,y+42,t,z)
 save(n,im,desc)
def arrow(d,a,b,c=ink,width=5):
 d.line((*a,*b),fill=c,width=width);ang=math.atan2(b[1]-a[1],b[0]-a[0])
 d.polygon([b,(b[0]-20*math.cos(ang-.48),b[1]-20*math.sin(ang-.48)),(b[0]-20*math.cos(ang+.48),b[1]-20*math.sin(ang+.48))],fill=c)
def cube(d,x,y,s=1,c='#b9e4f1'):
 a=100*s;h=75*s
 d.rectangle((x-a,y-h,x+a,y+h),fill=c,outline=ink,width=4)
 d.polygon([(x-a,y-h),(x+a,y-h),(x+a+45*s,y-h-35*s),(x-a+45*s,y-h-35*s)],fill='#f5f7d8' if c=='#f1d474' else '#e6f6fb',outline=ink,width=3)
 d.polygon([(x+a,y-h),(x+a+45*s,y-h-35*s),(x+a+45*s,y+h-35*s),(x+a,y+h)],fill=c,outline=ink,width=3)
def puddle(d,x,y,w=150,c='#a1d8e9'):d.ellipse((x-w,y-38,x+w,y+38),fill=c,outline=ink,width=3)
im,d=base('Dua keadaan mentega',470)
cube(d,270,230,.9,'#f1d474');puddle(d,820,245,150,'#f1d474')
arrow(d,(465,238),(615,238));label(d,300,382,'Sebelum',29);label(d,820,382,'Sesudah',29)
save(8,im,'Solid butter block, later liquid puddle.')
im,d=base('Es krim sebelum dan sesudah',500)
for x,t in [(275,'Awal'),(825,'Sesudah')]:
 d.ellipse((x-165,295,x+165,381),fill='white',outline=ink,width=3)
 if x==275:
  d.ellipse((x-97,169,x+97,337),fill='#edb8bb',outline=ink,width=3)
 else:
  d.ellipse((x-133,287,x+133,352),fill='#edb8bb',outline=ink,width=3)
 label(d,x,443,t,29)
arrow(d,(465,248),(635,248))
save(14,im,'Ice cream scoop maintains shape initially, puddle later.')
im,d=base('Dua wujud air',475)
puddle(d,280,230);cube(d,805,230,.8)
arrow(d,(480,232),(640,232),'#296e97');label(d,280,390,'Air cair',28);label(d,820,390,'Es padat',28)
save(22,im,'Air liquid→solid ice.')
im,d=base('Perubahan dua arah',540)
puddle(d,265,247);cube(d,820,247,.8)
arrow(d,(450,158),(650,158),'#296e97');label(d,550,119,'A',33)
arrow(d,(650,344),(450,344),'#a76a38');label(d,550,391,'B',33)
label(d,265,458,'Air cair',30);label(d,820,458,'Es',30)
save(29,im,'A liquid→ice, B ice→liquid.')
im,d=base('Air dalam daur sederhana',620,1260)
for x,y,t,c in [(220,450,'Air cair',blue),(630,190,'Uap air (gas)',green),(1040,450,'Tetesan cair',warm)]:
 rr(d,(x-165,y-75,x+165,y+75),c,22);label(d,x,y,t,29)
arrow(d,(385,416),(465,225),'#356f98');arrow(d,(795,225),(875,416),'#356f98')
save(48,im,'Liquid water→water vapor→liquid droplets; concept only.')
im,d=base('Es dan sendok',540)
for x,t in [(260,'Awal'),(800,'Sesudah')]:
 d.line((x+20,318,x+190,372),fill='#8e9eaa',width=18)
 d.ellipse((x-130,256,x+77,349),fill='#aebcc5',outline=ink,width=3)
 if x==260:cube(d,x-24,230,.58)
 else:puddle(d,x-23,298,80)
 label(d,x,450,t,30)
arrow(d,(455,211),(620,211))
save(52,im,'Same spoon solid, ice cube becomes puddle on spoon.')
im,d=base('Dua tahap dalam model tertutup',560,1250)
for x,m,t in [(310,'40 g','Tahap 1'),(940,'32 g','Tahap 2')]:
 rr(d,(x-240,120,x+240,470),'white',20)
 d.rectangle((x-205,373 if x==310 else 391,x+205,443),fill='#9ed7f1',outline=ink,width=3);label(d,x,419,m,31)
 if x==940:
  for j in range(8):
   xx=x-147+j*42;d.ellipse((xx-9,161,xx+9,191),fill='#7fb9d8',outline=ink,width=2)
  label(d,x,235,'8 g tetesan',30)
 label(d,x,511,t,29)
save(67,im,'Model initial40g below, final32g below +8g droplets at top; nonoperational conceptual panel.')
im,d=base('Dua tampilan air di udara',525,1200)
for x,t,c in [(315,'P: uap air (gas)','white'),(885,'Q: titik air sangat kecil','#deebf2')]:
 rr(d,(x-230,120,x+230,385),c,20)
 label(d,x,428,t,28)
 if x==885:
  for i in range(8):
   for j in range(4):
    xx=x-173+49*i;yy=170+55*j;d.ellipse((xx-8,yy-9,xx+8,yy+9),fill='#a6c7dc',outline='#4d819f',width=2)
 else:label(d,x,250,'Tidak tampak langsung',28)
save(73,im,'P gas invisible, Q illustrated tiny droplets; not depiction of actual vapor particles.')
table(82,'Tiga sampel pada model',[('Kode','Massa awal','Perubahan'),('P','30 g','Cair → padat → cair'),('Q','40 g','Cair → padat'),('R','50 g','Cair → cair (pindah)')],'P30, Q40, R50; final liquid P and R; P2,Q1,R0 changes.',1470,27)
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'ipas3-04.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='244',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='244',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,3*225),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,204));x=(i%3)*400;y=(i//3)*225;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+215,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
