"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-199';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/pengayaan-sosial-olimpiade-ips/07-lingkungan-alam-dan-cara-hidup';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'social2-07.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sosial2-lingkungan-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)





im,d=base(485,'Catatan cuaca rekaan')
for i,name in enumerate(['Hari','Senin','Selasa','Rabu','Kamis']):
 x=125+225*i;card(d,(x-108,105,x+108,175),blue);text(d,x,140,name,24)
for j,(name,vals) in enumerate([('Desa A',['Hujan','Cerah','Hujan','Cerah']),('Desa B',['Cerah','Hujan','Cerah','?'])]):
 y=248+j*130
 for i,val in enumerate([name]+vals):
  x=125+225*i;card(d,(x-108,y-48,x+108,y+48),green if val!='?' else warm);text(d,x,y,val,25)
save(84,im,'Two fictional four-day rows; A two rain, B one rain and one unknown.')
im,d=base(510,'Tiga kode simbol cuaca')
for i,(code,labels)in enumerate([('A',['Awan','Payung']),('B',['Awan','Topi']),('C',['Matahari','Payung'])]):
 x=210+i*370;card(d,(x-168,106,x+168,472),'white');text(d,x,143,code,32)
 for j,t in enumerate(labels):
  y=239+j*128;card(d,(x-135,y-48,x+135,y+48),blue if j==0 else warm)
  cx=x-89
  if t=='Awan':
   for dx,dy,r in [(0,0,17),(18,0,19),(-15,4,14),(4,-12,16)]:d.ellipse((cx+dx-r,y+dy-r,cx+dx+r,y+dy+r),fill='#738c9e',outline=ink)
  elif t=='Matahari':
   d.ellipse((cx-21,y-21,cx+21,y+21),fill='#e5ac38',outline=ink,width=2)
  elif t=='Payung':
   d.pieslice((cx-25,y-28,cx+25,y+22),180,360,fill='#7ebbc5',outline=ink,width=2);d.line((cx,y-3,cx,y+21),fill=ink,width=3)
  else:
   d.ellipse((cx-15,y-18,cx+15,y+10),fill='#e1b767',outline=ink,width=2);d.ellipse((cx-29,y+1,cx+29,y+14),fill='#e1b767',outline=ink,width=2)
  text(d,x+32,y,t,25)
save(98,im,'A cloud umbrella; B cloud hat; C sun umbrella, matching label substitution.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='199',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='199',cards=cards),ensure_ascii=False,indent=2)+'\n')
