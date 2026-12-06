"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-168';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-tari/08-menanggapi-penampilan';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'tari2-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-tari2-tanggapan-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)

def table(title,heads,rows,xs=None,headz=26,z=29):
 if xs is None:xs=[int(1160*(i+.5)/len(heads))for i in range(len(heads))]
 im,d=base(190+len(rows)*93,title)
 for x,t in zip(xs,heads):text(d,x,106,t,headz)
 for i,row in enumerate(rows):
  y=155+i*93;card(d,(25,y,1135,y+80),blue)
  for x,t in zip(xs,row):
   c={'✓':'#247858','×':'#b14d4d','?':'#7d651e'}.get(t,ink);text(d,x,y+40,str(t),z,c)
 return im
save(61,table('Catatan unsur gerak',['Bagian','Tenaga','Tempo'],[('Pembuka','Lembut','Lambat'),('Penutup','Tegas','Lambat')]),'Opening soft/slow, closing firm/slow.')
save(72,table('Tinjauan dua percobaan',['Catatan','Tema','Motif','Akhir'],[('A','✓','✓','?'),('B','✓','×','✓')]),'A theme yes motif yes ending unknown; B theme yes motif no ending yes.')
save(95,table('Tinjauan motif karya',['Percobaan','Tema jelas','Motif jelas','Tempo'],[('A','✓','×','?'),('B','✓','✓','?')]),'Theme yes both, motif no→yes, tempo unknown both.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='168',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='168',cards=cards),ensure_ascii=False,indent=2)+'\n')
