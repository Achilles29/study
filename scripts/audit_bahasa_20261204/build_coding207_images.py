"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-207';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/koding-dan-kecerdasan-artifisial-pradasar/07-contoh-yang-adil-dan-beragam';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'coding2-07.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-koding2-adil-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)










def table(title,rows):
 im,d=base(170+116*len(rows),title);left=420;w=690/4
 for i in range(4):
  x=int(left+(i+.5)*w);text(d,x,99,str(i+1),27)
 for j,(lab,vals) in enumerate(rows):
  y=168+j*116;text(d,200,y,lab,26)
  for i,v in enumerate(vals):
   x=int(left+(i+.5)*w);card(d,(int(x-w/2+8),y-41,int(x+w/2-8),y+41),green if v else '#f9e1e0')
   text(d,x,y,'✓' if v else '×',42,'#246a40' if v else '#ae3838')
 return im
save(75,table('Hasil pengenalan jenis tulisan',[('Cetak — bagian 1',[1,1,0,1]),('Cetak — bagian 2',[1,0,1,1]),('Tulisan sambung',[0,1,1,1])]),'Three correct from each four-example section; print 6/8, cursive 3/4.')
save(89,table('Hasil pengenalan per kelompok',[('Kelompok A',[1,1,1,1]),('Kelompok B',[1,0,1,0])]),'A four correct, B two correct and two wrong, total six.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='207',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='207',cards=cards),ensure_ascii=False,indent=2)+'\n')
