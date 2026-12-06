"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-136';assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/pendidikan-pancasila/08-menjaga-simbol-serta-ruang-bersama';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'pancasila2-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pan2-simbol-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
im,d=base(405,'Dua masalah pada papan belajar')
for i,(title,body)in enumerate([('Masalah 1','Kertas lain menutup judul.\nTindakan: pindahkan kertas.'),('Masalah 2','Keterangan terlalu kecil.\nTindakan: perbesar tulisan.')]):
 x=40+i*580;card(d,(x,100,x+500,360),blue);text(d,x+250,145,title,30);text(d,x+250,252,body,25)
save(64,im,'one paper covers title, one text too small; separate actions')
im,d=base(450,'Pilihan posisi kartu keterangan')
for i,(lab,body)in enumerate([('P','Lambang terlihat\nTulisan kartu\ntidak terbaca utuh'),('Q','Tulisan terbaca\nLambang tertutup\nsebagian'),('R','Keduanya terlihat\njika ukuran kartu\ndisesuaikan; tulisan\ntetap dapat dibaca')]):
 x=20+i*385;card(d,(x,100,x+365,412),blue);text(d,x+182,145,lab,35);text(d,x+182,277,body,24)
save(65,im,'P incomplete readability Q covers emblem R both after size adjustment')
im,d=base(485,'Contoh susunan bidang warna')
for i,(lab,red,top)in enumerate([('P',3,True),('Q',2,True),('R',2,False)]):
 x=20+i*385;card(d,(x,100,x+365,445),blue);text(d,x+182,144,lab,33)
 left=x+42;right=x+323;start=196;h=51
 for j in range(4):
  rr=j<red if top else j>=4-red
  d.rectangle((left,start+j*h,right,start+(j+1)*h),fill='#df162c' if rr else 'white',outline='#778895',width=2)
save(67,im,'four equal horizontal model strips: P3 red top Q2 red top R2 white top')
im,d=base(540,'Tiga lembar pemeriksaan')
for i,(lab,body)in enumerate([('P — hari ini','Pajangan utuh\nJudul benar\nMeja: belum dicek'),('Q — hari ini','Meja siap\nJudul: Indonesia Raya\nsebagai nama lambang\nPajangan: belum dicek'),('R — kemarin','Pajangan utuh\nJudul benar\nMeja siap')]):
 x=20+i*385;card(d,(x,101,x+365,495),blue);text(d,x+182,155,lab,27);text(d,x+182,310,body,23)
save(71,im,'P today two of three checks, Q wrong title and unknown display, R yesterday')
im,d=base(420,'Model bidang warna pada tiga kartu')
for i,(lab,red,white)in enumerate([('P',1,1),('Q',2,1),('R',1,1)]):
 x=20+i*385;card(d,(x,100,x+365,375),blue);text(d,x+182,141,lab,32)
 for j in range(red+white):
  y=191+j*47;d.rectangle((x+75,y,x+290,y+42),fill='#df162c' if j<red else 'white',outline='#778895',width=2)
 text(d,x+182,350,f'Merah {red}, putih {white}',24)
save(75,im,'P1 red1 white Q2 red1 white R1 red1 white; pieces equal size')
im,d=base(430,'Catatan pemeriksaan kartu')
for i,(lab,body)in enumerate([('Kelompok P','Bagian depan\nKartu 1, 2, 3'),('Kelompok Q','Bagian belakang\nKartu 3, 4, 5, 6')]):
 x=50+i*580;card(d,(x,100,x+480,385),blue);text(d,x+240,146,lab,31);text(d,x+240,269,body,31)
save(86,im,'P fronts1/2/3 Q backs3/4/5/6')
im,d=base(450,'Pembagian tempat penyimpanan')
for i,(lab,body)in enumerate([('Tempat A','Muat 1 kotak'),('Tempat B','Muat 2 kotak')]):
 x=50+i*580;card(d,(x,100,x+480,250),blue);text(d,x+240,139,lab,31);text(d,x+240,200,body,32)
card(d,(50,280,1110,415),warm);text(d,580,320,'P: hanya A     Q: A atau B     R: hanya B',31)
text(d,580,372,'Semua kotak ringan dengan tempat berizin',25)
save(88,im,'A capacity1 B capacity2, P A Q A/B R B')
im,d=base(500,'Tiga label pengenalan yang tertukar')
for x,t in [(100,'No.'),(413,'Bagian yang seharusnya'),(930,'Label sekarang')]:text(d,x,110,t,26)
for i,row in enumerate([(1,'Bendera','Indonesia Raya'),(2,'Lagu kebangsaan','Garuda Pancasila'),(3,'Lambang negara','Sang Merah Putih')]):
 y=160+i*95;card(d,(25,y,1135,y+82),blue)
 for x,t in zip([100,413,930],row):text(d,x,y+41,str(t),27)
save(95,im,'positions1 flag has anthem2 anthem has emblem3 emblem has flag')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='136',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original cards showing task status, time and evidence.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
