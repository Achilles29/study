"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-132';assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/pendidikan-pancasila/04-hak-serta-kewajiban-di-sekolah';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'pancasila2-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pan2-sekolah-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
im,d=base(490,'Catatan pinjam alat')
for i,(name,col)in enumerate([('Ayu',blue),('Ayu',blue),('Beni',green),('Nama belum terbaca',warm)]):
 y=100+i*88;card(d,(130,y,1030,y+75),col);text(d,215,y+37,str(i+1),28);text(d,600,y+37,name,31)
save(68,im,'four transactions, Ayu twice Beni once unknown once')
im,d=base(450,'Tiga pilihan kegiatan')
for x,t in [(120,'Usul'),(415,'Jumlah peserta'),(745,'Biaya (kartu)'),(1010,'Disukai')]:text(d,x,105,t,25)
for i,row in enumerate([('P',5,7,4),('Q',4,5,5),('R',5,6,3)]):
 y=155+i*92;card(d,(25,y,1135,y+80),[blue,warm,green][i])
 for x,t in zip([120,415,745,1010],row):text(d,x,y+40,str(t),32)
save(70,im,'P5/7/4 Q4/5/5 R5/6/3 capacity cost likes')
im,d=base(425,'Dua bahan yang tersedia')
for i,(lab,body,z,col)in enumerate([('Buku kecil','Kucing tidur.',22,blue),('Salinan tulisan besar','Kucing tidur.',43,green)]):
 x=40+i*580;card(d,(x,100,x+500,380),col);text(d,x+250,143,lab,29);card(d,(x+48,195,x+452,345),'white');text(d,x+250,270,body,z)
save(83,im,'one small book and one large print copy')
im,d=base(480,'Pilihan bahan petunjuk')
for i,(lab,body,col)in enumerate([('P','Tulisan biasa\nVersi lama',blue),('Q','Tulisan besar\nVersi lama',warm),('R','Tulisan besar\nVersi akhir',green),('S','Rekaman suara\nVersi akhir',blue)]):
 x=25+(i%2)*580;y=100+(i//2)*178;card(d,(x,y,x+535,y+158),col);text(d,x+75,y+79,lab,35);text(d,x+325,y+79,body,28)
save(95,im,'P normal old Q large old R large updated S audio updated')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='132',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original cards showing task status, time and evidence.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
