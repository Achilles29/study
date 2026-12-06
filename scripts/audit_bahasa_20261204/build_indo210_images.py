"""Original description diagrams; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-210';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/bahasa-indonesia/02-membaca-dan-menulis-teks-deskripsi';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'indo3-02.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-indo3-deskripsi-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)













im,d=base(530,'Kartu benda')
# Handle behind cup; thick blue ring near rim.
d.ellipse((700,193,906,367),fill='white',outline=ink,width=10)
d.ellipse((738,225,866,337),fill=bg,outline=ink,width=4)
d.rounded_rectangle((313,143,737,450),radius=47,fill='white',outline=ink,width=4)
d.rectangle((318,201,732,238),fill='#3379b7')
d.ellipse((313,118,737,183),fill='#f6f9f9',outline=ink,width=4)
save(22,im,'White cup, single handle, blue stripe near the top.')
im,d=base(530,'Kartu mainan')
d.rounded_rectangle((302,207,850,453),radius=16,fill='#f5ce55',outline=ink,width=4)
d.rounded_rectangle((279,147,873,245),radius=12,fill='#377ebd',outline=ink,width=4)
# Red decorative bow on visible front
d.polygon([(570,332),(484,289),(461,353),(570,348)],fill='#d64b48',outline=ink)
d.polygon([(585,332),(671,289),(694,353),(585,348)],fill='#d64b48',outline=ink)
d.polygon([(565,344),(539,415),(570,401),(580,354)],fill='#d64b48',outline=ink)
d.polygon([(588,344),(614,415),(583,401),(576,354)],fill='#d64b48',outline=ink)
d.ellipse((559,324,594,359),fill='#d64b48',outline=ink,width=3)
save(49,im,'Yellow box with blue lid and red bow on the front.')
im,d=base(530,'Tiga benda pada kartu')
d.rounded_rectangle((84,221,323,432),radius=12,fill='#efc87c',outline=ink,width=5)
d.line((84,264,323,264),fill=ink,width=5)
# Toy doll in green outfit
d.ellipse((531,130,629,228),fill='#eec3a3',outline=ink,width=4)
d.ellipse((562,166,570,174),fill=ink);d.ellipse((590,166,598,174),fill=ink)
d.arc((565,175,595,198),0,180,fill=ink,width=3)
d.polygon([(540,227),(620,227),(663,339),(631,349),(618,313),(642,401),(518,401),(542,313),(529,349),(497,339)],fill='#5caa6d',outline=ink,width=4)
d.rounded_rectangle((541,401,574,455),radius=8,fill='#7d5b4b',outline=ink,width=3)
d.rounded_rectangle((586,401,619,455),radius=8,fill='#7d5b4b',outline=ink,width=3)
d.ellipse((832,235,1034,437),fill='#f49b83',outline=ink,width=4)
d.arc((868,235,1000,437),75,290,fill='#c46a59',width=5)
save(63,im,'Left-to-right box, green-clothed doll, ball.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='210',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='210',cards=cards),ensure_ascii=False,indent=2)+'\n')
