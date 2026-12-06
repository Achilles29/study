"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-206';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/06-apa-yang-dapat-dan-tak-dapat-dilakukan-ai';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'coding2-06.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-koding2-batas-ai-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)









def table(title,cols,rows):
 im,d=base(465,title);left=275;w=850/len(cols)
 for i,col in enumerate(cols):
  x=int(left+(i+.5)*w);card(d,(int(x-w/2+4),97,int(x+w/2-4),169),blue);text(d,x,133,col,30)
 for j,(lab,vals)in enumerate(rows):
  y=243+j*130;text(d,142,y,lab,25)
  for i,v in enumerate(vals):
   x=int(left+(i+.5)*w);card(d,(int(x-w/2+4),y-49,int(x+w/2-4),y+49),green if v else '#f9e1e0')
   text(d,x,y,'✓' if v else '×',47,'#246a40' if v else '#ae3838')
 return im
save(84,table('Hasil pengujian dua model','PQRSTU',[('Model X',[1,1,1,1,0,0]),('Model Y',[0,0,1,1,1,1])]),'X true PQRS, Y true RSTU, shared R S.')
save(90,table('Hasil model sebelum dan sesudah revisi','PQRS',[('Versi lama',[1,1,1,0]),('Versi baru',[1,1,0,1])]),'Older P Q R correct, newer P Q S correct; R regresses S improves.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='206',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='206',cards=cards),ensure_ascii=False,indent=2)+'\n')
