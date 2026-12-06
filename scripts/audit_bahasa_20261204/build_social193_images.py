"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-193';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/pengayaan-sosial-olimpiade-ips/01-keluarga-besar-dan-hubungan-sosial';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'social2-01.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sosial2-keluarga-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)



def table(title,headers,data):
 im,d=base(165+len(data)*100,title);xs=[int(1160*(i+.5)/len(headers))for i in range(len(headers))]
 for x,h in zip(xs,headers):text(d,x,108,h,24)
 for i,row in enumerate(data):
  y=145+i*100;card(d,(25,y,1135,y+85),blue)
  for x,val in zip(xs,row):text(d,x,y+43,str(val),26)
 return im
save(65,table('Pilihan tokoh dalam cerita',['Tokoh','Peran yang disetujui'],[['Nisa','Ilustrator'],['Rudi','Belum bersedia'],['Sari','Pembaca atau ilustrator']]),'Nisa illustrator, Rudi declined, Sari can be reader or illustrator.')
im,d=base(520,'Tiga kartu topik')
for i,(lab,contents)in enumerate([('P','Kakek dan nenek\nSaling membantu'),('Q','Saling membantu\nMenghargai kebiasaan berbeda'),('R','Menghargai kebiasaan berbeda')]):
 y=104+i*125;card(d,(45,y,1115,y+109),blue);text(d,170,y+55,lab,31);text(d,690,y+54,contents,25)
save(86,im,'P grandparents/helping; Q helping/respect different habits; R respect different habits.')
im,d=base(570,'Enam kartu nama rekaan')
for x,lab,color in [(110,'P',blue),(110,'Q',green)]:pass
for i,(lab,n,col)in enumerate([('P',4,blue),('Q',2,green)]):
 y=110+i*137;text(d,115,y+48,'Cabang '+lab,24)
 for j in range(n):
  x=270+j*220;card(d,(x-80,y,x+104,y+100),col);text(d,x+12,y+50,lab+str(j+1),29)
text(d,580,470,'Dua halaman • masing-masing tiga kartu',28)
save(91,im,'P1-P4 four cards, Q1-Q2 two cards, two pages capacity three each.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='193',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='193',cards=cards),ensure_ascii=False,indent=2)+'\n')
