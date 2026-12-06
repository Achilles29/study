"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-144';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/pjok/08-keselamatan-serta-sikap-sportif';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'pjok2-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pjok2-sportif-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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
  y=147+i*91;card(d,(25,y,1135,y+81),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),z)
 return im,d


im,d=base(450,'Dua ruang kegiatan pada contoh')
for i,lab in enumerate(['Regu A','Regu B']):
 x=45+575*i;d.rounded_rectangle((x,105,x+500,390),radius=24,outline='#307498',width=7,fill='#e7f1f2');text(d,x+250,158,lab,34)
 for j in range(3):
  cx=x+145+j*105;d.ellipse((cx-21,242,cx+21,284),fill='#ccaa76',outline=ink,width=2)
text(d,580,420,'Garis = batas ruang yang disepakati',25)
save(13,im,'abstract group spaces labeled, no routes')
im,d=base(375,'Dua hasil pemeriksaan')
for i,(lab,body,c)in enumerate([('Ruang','Sudah dinyatakan aman',green),('Alat','Belum diperiksa',warm)]):
 x=40+i*575;card(d,(x,105,x+505,325),c);text(d,x+252,155,lab,35);text(d,x+252,245,body,30)
save(35,im,'room safe, equipment not checked')
im,d=base(500,'Delapan alat hasil pemeriksaan')
for i in range(8):
 x=28+(i%4)*285;y=100+(i//4)*185;card(d,(x,y,x+260,y+165),green if i<6 else warm)
 d.ellipse((x+110,y+22,x+150,y+62),fill='#81adbe',outline=ink,width=3)
 text(d,x+130,y+112,'Layak'if i<6 else 'Pisahkan: rusak',24)
save(39,im,'6 usable and 2 damaged')
im,d=table('Tiga syarat sebelum mulai',['Kartu','Ruang sesuai','Penerima siap','Izin mulai'],[('A','Ya','Ya','Ya'),('B','Ya','Ya','Belum'),('C','Ya','Belum','Ya'),('D','Belum diperiksa','Ya','Ya')],[90,390,705,1000],25,23)
save(47,im,'A all criteria')
im,d=table('Kesiapan dua regu',['Regu','Peserta siap','Alat layak','Ruang sesuai'],[('P','Ya','Ya','Ya'),('Q','Ya','Ya','Belum diperiksa')],[95,375,685,970],25,24)
save(72,im,'P ready Q room not checked')
im,d=base(510,'Pemakaian alat menurut tahap waktu')
for y,lab,start,end,num in [(174,'P',0,3,4),(290,'Q',2,4,3),(406,'R',4,6,5)]:
 text(d,65,y,lab,35);x=lambda k:175+k*150
 card(d,(x(start),y-40,x(end),y+40),blue);text(d,(x(start)+x(end))//2,y,f'{num} alat',29)
for t in range(7):text(d,175+t*150,110,str(t),25)
save(80,im,'P 0-3 4 Q 2-4 3 R4-6 5')
im,d=table('Empat rencana permainan',['Rencana','Ruang dan alat\ndiperiksa','Kesempatan\nsemua','Catatan\nsesuai aturan','Boleh minta\nbantuan/jeda'],[('P','Ya','Ya','Belum','Ya'),('Q','Ya','Belum','Ya','Ya'),('R','Ya','Ya','Ya','Ya'),('S','Belum','Ya','Ya','Belum')],[100,330,570,805,1030],21,25)
save(100,im,'R all four')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='144',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original PJOK fair play and safety diagrams; labels, equipment and evidence, no route optimization.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
