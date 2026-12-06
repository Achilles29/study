"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-194';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/pengayaan-sosial-olimpiade-ips/02-aturan-hak-dan-tanggung-jawab';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'social2-02.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sosial2-aturan-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)




def rows(title,data,h=120):
 im,d=base(145+len(data)*h,title)
 for i,(lab,cap) in enumerate(data):
  y=98+i*h;card(d,(40,y,1120,y+h-14),blue)
  text(d,160,y+(h-14)//2,lab,31);text(d,680,y+(h-14)//2,cap,25)
 return im
save(65,rows('Empat usul aturan ruang belajar',[('P','Menjaga ketenangan\ndan memberi kesempatan bertanya'),('Q','Menjaga ketenangan saja'),('R','Memberi kesempatan bertanya saja'),('S','Melarang semua permintaan bantuan')]),'P both calm and questions; Q calm only; R questions only; S refuses help.')
save(79,rows('Usul aturan diskusi',[('P','Setiap anak boleh menyampaikan alasan\nsebelum keputusan'),('Q','Hanya anak dengan nilai tinggi\nboleh menyampaikan alasan'),('R','Anak boleh menyampaikan alasan sendiri\natau dengan bantuan guru')],135),'P and R do not restrict voice by grade; Q does.')
im,d=base(400,'Hasil latihan memahami petunjuk')
for x,t in [(138,'Kelompok'),(420,'Benar mandiri'),(735,'Benar dibantu'),(1010,'Belum benar')]:text(d,x,112,t,22)
for i,(lab,a,b,c)in enumerate([('X',4,0,2),('Y',4,2,0)]):
 y=155+i*108;card(d,(25,y,1135,y+90),blue)
 for x,t in [(138,lab),(420,str(a)),(735,str(b)),(1010,str(c))]:text(d,x,y+45,t,30)
save(83,im,'Both four independently correct; Y two with assistance, X two not yet correct.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='194',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='194',cards=cards),ensure_ascii=False,indent=2)+'\n')
