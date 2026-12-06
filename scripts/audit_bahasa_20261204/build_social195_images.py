"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-195';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/pengayaan-sosial-olimpiade-ips/03-waktu-kenangan-dan-sumber-cerita';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'social2-03.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sosial2-waktu-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)




def table(title,headers,data):
 im,d=base(165+len(data)*100,title);xs=[int(1160*(i+.5)/len(headers))for i in range(len(headers))]
 for x,h in zip(xs,headers):text(d,x,108,h,24)
 for i,row in enumerate(data):
  y=145+i*100;card(d,(25,y,1135,y+85),blue)
  for x,val in zip(xs,row):text(d,x,y+43,str(val),24)
 return im
save(79,table('Keterangan isi setiap edisi',['Edisi','Bab cerita rakyat','Ilustrasi tambahan'],[['Senin','Belum ada','Belum ada'],['Rabu','Ada','Belum ada'],['Jumat','Ada','Ada']]),'Only Wednesday has folk tale chapter but no additional illustration.')
save(81,table('Keterangan pada empat kartu',['Kartu','Jenis informasi'],[['P','Jenis sumber dan judul'],['Q','Tanggal'],['R','Judul'],['S','Tanggal dan jenis sumber']]),'Q/R misses source type; other named pairs cover all three.')
save(98,table('Ciri empat edisi album',['Edisi','Judul baru','Ilustrasi lama'],[['A','Belum ada','Ada'],['B','Belum ada','Ada'],['C','Ada','Ada'],['D','Ada','Sudah dihapus']]),'Only C has new title and old illustration.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='195',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='195',cards=cards),ensure_ascii=False,indent=2)+'\n')
