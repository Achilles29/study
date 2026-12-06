"""Original fictional Pancasila activity cards and simple functional diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io,math
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-258';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/seni-musik/02-notasi-sederhana'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#dbeef5';warm='#ffebc9';green='#dfefdb';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=29,c=ink):d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=10)
def base(title,h=570,w=1100):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,39,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'musik3-02.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-musik3-notasi-{n:03}-v{2 if n==88 else 1}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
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
def notation(n,title,rows,desc):
 N=len(rows[0][1]);w=max(1000,220+150*N);h=210+len(rows)*125;im,d=base(title,h,w);x0=180;cw=(w-220)/N
 for k in range(N):label(d,x0+(k+.5)*cw,108,str(k+1),29)
 for i,(name,seq)in enumerate(rows):
  y=145+i*125;label(d,87,y+49,name,26)
  for k,t in enumerate(seq):
   x=x0+k*cw
   col='white' if t=='0'else blue if t=='.'else warm
   d.rectangle((x,y,x+cw,y+99),fill=col,outline=ink,width=3)
   label(d,x+cw/2,y+40 if t=='.' else y+49,t,74 if t=='.' else 51)
 save(n,im,desc)
notation(1,'Potongan not angka',[('Motif',['1','2','1'])],'Three notes 1 2 1, last do.')
notation(11,'Tiga tanda nada',[('Motif',['5','5','5'])],'Three separate sol number signs.')
notation(25,'Pita ketukan',[('Motif',['1','.'])],'One onset and one separated hold dot; duration two.')
notation(29,'Tiga ketukan',[('Motif',['0','1','2'])],'Rest on first, onset 1 second, 2 third.')
notation(44,'Dua pita not angka',[('P',['1','2','0','3']),('Q',['1','.','.','2'])],'P three onsets, Q two.')
notation(65,'Delapan ketukan',[('Motif',['1','.','2','0','3','.','0','1'])],'Onsets1,3,5,8; rests4,7; holds2,6.')
notation(76,'Tujuh ketukan',[('Motif',['1','0','2','.','3','0','1'])],'2 starts3 holds4; 3 starts5.')
notation(95,'Dua pita enam ketukan',[('A',['1','.','2','0','3','.']),('B',['3','0','2','.','1','.'])],'Joint voice at1,3,5,6, joint onset1,3,5.')
assert set(map(int,cards))=={int(l.split('|')[0])for l in(H/'musik3-02.txt').read_text().splitlines()if '[GAMBAR:1]' in l}
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='258',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='258',cards=cards),ensure_ascii=False,indent=2)+'\n')
sheet=Image.new('RGB',(1200,3*250),'white')
for i,c in enumerate(cards.values()):
 im=Image.open(out/c['file']);im.thumbnail((390,228));x=(i%3)*400;y=(i//3)*250;sheet.paste(im,(x+(400-im.width)//2,y));label(ImageDraw.Draw(sheet),x+200,y+239,c['file'].split('-')[-2],17)
sheet.save(S/'contact.jpg')
