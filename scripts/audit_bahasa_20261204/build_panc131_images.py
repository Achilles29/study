"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-131';assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/pendidikan-pancasila/03-hak-serta-kewajiban-di-rumah';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'pancasila2-03.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pan2-hak-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
im,d=base(440,'Dua set kartu membaca')
for i,(lab,z,col)in enumerate([('P: huruf kecil',29,blue),('Q: huruf besar',65,green)]):
 x=40+580*i;card(d,(x,100,x+500,392),col);text(d,x+250,142,lab,28)
 for j,c in enumerate('bda'):
  left=x+35+j*148;card(d,(left,195,left+130,345),'#ffffff');text(d,left+65,270,c,z)
save(68,im,'P small type, Q large type, same letters')
im,d=base(400,'Pilihan tempat membaca bersama')
for i,(lab,body,col) in enumerate([('P','Dapat dicapai semua\nSedang dipakai tidur',blue),('Q','Kosong\nBelum dapat dicapai\noleh semua',warm),('R','Dapat dicapai semua\nPendamping dapat\nmenata alat ringan\n(Izin sudah ada)',green)]):
 x=20+i*385;card(d,(x,101,x+365,360),col);text(d,x+182,145,lab,34);text(d,x+182,252,body,24)
save(83,im,'P accessible but sleeping, Q vacant but inaccessible to one, R accessible after permitted adult tidying')
im,d=base(440,'Tiga lembar kertas yang tersedia')
for i,(name,back) in enumerate([('Lembar 1',False),('Lembar 2',False),('Lembar 3',True)]):
 x=20+i*385;card(d,(x,100,x+365,405),[blue,green,warm][i]);text(d,x+182,143,name,28)
 for j,lab in enumerate(['Depan','Belakang']):
  xp=x+30+j*160;d.rectangle((xp,200,xp+145,350),fill='white',outline=ink,width=3);text(d,xp+72,377,lab,24)
  if back and j==0:
   for y in (225,255,285,315):d.line((xp+18,y,xp+125,y),fill='#446678',width=4)
save(86,im,'two clean sheets both sides, third used front clean back')
im,d=base(370,'Pilihan tugas ringan')
for i,(lab,t)in enumerate([('A: Susun kartu','3 menit'),('B: Lipat kain','4 menit'),('C: Tata serbet','5 menit')]):
 x=20+i*385;card(d,(x,105,x+365,330),[blue,green,warm][i]);text(d,x+182,157,lab,27);text(d,x+182,247,t,38)
save(90,im,'A3 B4 C5 minutes')
im,d=base(405,'Ketersediaan sesi penggunaan alat')
for x,t in [(175,'Nama'),(485,'Sesi 1'),(770,'Sesi 2'),(1030,'Sesi 3')]: text(d,x,110,t,28)
for i,(name,slots)in enumerate([('Nala',['Bisa','Tidak bisa','Bisa']),('Damar',['Bisa','Bisa','Bisa'])]):
 y=162+i*110;card(d,(25,y,1135,y+92),[blue,green][i])
 for x,t in zip([175,485,770,1030],[name,*slots]):text(d,x,y+46,t,27)
save(94,im,'Nala sessions 1 and 3, Damar all three')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='131',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original cards showing task status, time and evidence.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
