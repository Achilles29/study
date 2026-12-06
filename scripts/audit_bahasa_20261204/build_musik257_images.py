"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-257';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/seni-musik/01-unsur-irama-dan-melodi'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'musik3-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-musik3-irama-{n:03}-v{2 if n==88 else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
 d.polygon([b,(b[0]-47*math.cos(ang-.60),b[1]-47*math.sin(ang-.60)),(b[0]-47*math.cos(ang+.60),b[1]-47*math.sin(ang+.60))],fill=c)
im,d=base('Pita tanda ketuk',480)
d.line((180,250,920,250),fill=ink,width=4)
for i,x in enumerate([250,450,650,850],1):
 d.line((x,202,x,298),fill='#4e8eaa',width=8);d.ellipse((x-20,230,x+20,270),fill=warm,outline=ink,width=3);label(d,x,352,str(i),30)
save(1,im,'Four uniformly spaced beat marks; no pitch or loudness data.')
im,d=base('Dua tanda nada',540)
for y in [150,270,390]:d.line((200,y,900,y),fill='#c5d4dc',width=3)
d.ellipse((345,336,455,444),fill=blue,outline=ink,width=4)
d.ellipse((645,96,755,204),fill=warm,outline=ink,width=4)
label(d,400,390,'1',35);label(d,700,150,'2',35)
label(d,140,150,'Tinggi',25);label(d,140,390,'Rendah',25)
save(2,im,'Pitch positions first low and second high, no other variables.')
def bar_grid(n,title,blocks,desc):
 # blocks tuple label, list of (first,end,label,color), each interval inclusive
 w=1300;h=180+len(blocks)*150;im,d=base(title,h,w);x0=260;cw=220
 for i in range(1,5):
  label(d,x0+(i-.5)*cw,94,str(i),29)
 for i,(t,ls) in enumerate(blocks):
  y=140+i*150;label(d,115,y+46,t,28)
  for k in range(4):d.rectangle((x0+k*cw,y,x0+(k+1)*cw,y+95),fill='white',outline=ink,width=3)
  for u,v,txt,color in ls:rr(d,(x0+(u-1)*cw+8,y+10,x0+v*cw-8,y+85),color,12);label(d,x0+(u+v-1)*cw/2,y+46,txt,27)
 save(n,im,desc)
bar_grid(14,'Pita durasi bunyi',[('Urutan',[(1,2,'Bunyi 1',blue),(3,3,'Bunyi 2',warm)])],'First occupies two equal time cells, second one; fourth cell not used.')
table(39,'Gabungan ketukan',[('Ketukan','1','2','3','4'),('Drum','●','—','●','—'),('Tepuk','—','●','—','●')],'Dot indicates onset; dash means silent; all four positions filled in union.',1300,32)
bar_grid(49,'Empat ketukan',[('A',[(1,4,'Satu bunyi ditahan',blue)]),('B',[(k,k,'Bunyi',warm)for k in range(1,5)])],'A one sustained four-beat sound, B four independent one-beat sounds.')
table(74,'Satu putaran lima ketukan',[('Ketukan','1','2','3','4','5'),('Alat A','●','—','—','●','—'),('Alat B','—','●','—','●','—')],'A plays1,4 B2,4; 3 occupied columns per round.',1400,31)
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'musik3-01.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='257',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='257',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,2*250),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,228));x=(i%3)*400;y=(i//3)*250;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+239,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
