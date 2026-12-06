"""Original color swatches and geometric compositions. Model illustrations, not measured paint experiments."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,json,hashlib,io
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-50';S.mkdir(exist_ok=True)
assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-rupa/02-warna-dasar';out=ROOT/folder/'gambar'
ink='#203851';bg='#f7fafc';white='#ffffff';red='#e43842';yellow='#f3c627';blue='#235ac7';green='#26964d';orange='#ec8a23';purple='#8a48b8';lightblue='#96cfff';darkblue='#173776';pink='#f5a7b3';darkred='#8c2430';muted='#a1b6c8'
font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def canvas(title,h=480):
 im=Image.new('RGB',(1000,h),bg);d=ImageDraw.Draw(im);d.text((30,20),title,font=ImageFont.truetype(font,32),fill=ink);return im,d
def label(d,x,y,s,sz=30):
 d.text((x,y),s,font=ImageFont.truetype(font,sz),fill=ink,anchor='mm')
def tile(d,box,l):
 d.rounded_rectangle(box,radius=13,fill=white,outline=muted,width=3)
 d.text((box[0]+14,box[1]+8),l,font=ImageFont.truetype(font,30),fill=ink)
def swatch(d,box,c,border=ink):
 d.rectangle(box,fill=c,outline=border,width=3)
def equalcards(d,labels,x0=35,x1=965,top=100,bottom=440):
 gap=18;w=(x1-x0-gap*(len(labels)-1))//len(labels)
 boxes=[]
 for i,l in enumerate(labels):
  x=x0+i*(w+gap);box=(x,top,x+w,bottom);tile(d,box,l);boxes.append(box)
 return boxes
def square_swatches(title,n,colors,answer,desc,labels=None):
 im,d=canvas(title);labels=labels or list('PQRS'[:len(colors)])
 for b,c in zip(equalcards(d,labels),colors):
  x=(b[0]+b[2])//2;y=272;r=min(90,(b[2]-b[0])//2-22);swatch(d,(x-r,y-r,x+r,y+r),c)
 save(n,im,desc,answer)
cards={};files={}
def save(n,im,description,answer):
 name=f'revisi-warna-dasar-{n:03}.png';p=out/name;b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue()
 if p.exists():assert p.read_bytes()==data,name
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]={'file':name,'description':description,'answer':answer}
square_swatches('Empat petak warna',4,[red,yellow,blue,green],'Q','P red; Q yellow; R blue; S green')
square_swatches('Tiga kartu warna',8,[red,yellow,orange],'R','P red; Q yellow; R orange')
im,d=canvas('Ilustrasi campuran cat tradisional',420)
for x,c,txt in [(200,yellow,'Kuning'),(500,blue,'Biru'),(800,green,'Contoh hasil')]:
 swatch(d,(x-92,138,x+92,314),c);label(d,x,350,txt,27)
label(d,350,226,'+',45);label(d,650,226,'→',45)
save(12,im,'illustrative yellow+blue -> green (not measured paint)','Hijau')
def star(d,cx,cy,r,c,stroke=ink):
 pts=[]
 for i in range(10):
  a=-math.pi/2+i*math.pi/5;rr=r if i%2==0 else r*.43
  pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
 d.polygon(pts,fill=c,outline=stroke,width=4)
im,d=canvas('Bintang dan latarnya',480)
for b,l,c in zip(equalcards(d,'PQ'),['P','Q'],[yellow,blue]):
 x=(b[0]+b[2])//2;swatch(d,(b[0]+38,169,b[2]-38,413),c);star(d,x,292,99,yellow)
save(16,im,'P yellow star yellow background visible via outline; Q yellow star blue background','Q')
im,d=canvas('Hiasan berulang',450)
for b,c in zip(equalcards(d,'12345',top=102,bottom=408),[red,blue,red,blue,None]):
 x=(b[0]+b[2])//2
 if c:swatch(d,(x-61,185,x+61,307),c)
 else:label(d,x,246,'?',65)
save(20,im,'red blue red blue blank','Merah')
square_swatches('Dua contoh biru',25,[lightblue,darkblue],'P','P light blue; Q dark blue')
im,d=canvas('Ilustrasi perubahan merah',480)
for b,c,txt in zip(equalcards(d,'PQR'),[red,pink,darkred],['Merah','Merah + putih','Merah + hitam']):
 x=(b[0]+b[2])//2;swatch(d,(x-92,168,x+92,332),c);label(d,x,384,txt,24)
save(29,im,'P red; Q red+white example pink; R red+black example dark red, labeled illustrative model','Q')
im,d=canvas('Contoh model campuran cat',690)
names={red:'Merah',yellow:'Kuning',blue:'Biru',orange:'Jingga',purple:'Ungu'}
for i,(a,b,c) in enumerate([(red,yellow,orange),(yellow,blue,None),(red,blue,purple)]):
 y=100+i*190;label(d,70,y+71,str(i+1),31)
 for x,col in [(210,a),(500,b),(790,c)]:
  if col:swatch(d,(x-73,y+15,x+73,y+123),col);label(d,x,y+149,names[col],22)
  else:d.rectangle((x-73,y+15,x+73,y+123),fill=white,outline=ink,width=3);label(d,x,y+69,'?',52)
 label(d,355,y+69,'+',39);label(d,645,y+69,'→',39)
save(34,im,'row1 red+yellow -> orange; row2 yellow+blue -> blank; row3 red+blue -> purple; illustrative','Hijau')
im,d=canvas('Dua rancangan matahari',520)
for b,l in zip(equalcards(d,'PQ',top=105,bottom=490),'PQ'):
 x=(b[0]+b[2])//2;y=302
 swatch(d,(b[0]+18,166,b[2]-18,470),blue)
 # All rays are separated from circle, same yellow P, red Q.
 for i in range(8):
  a=i*math.pi/4
  d.line((x+83*math.cos(a),y+83*math.sin(a),x+109*math.cos(a),y+109*math.sin(a)),fill=yellow if l=='P' else red,width=10)
 d.ellipse((x-68,y-68,x+68,y+68),fill=yellow,outline=ink,width=3)
 if l=='Q':d.rectangle((x+9,y-25,x+95,y+45),fill=green,outline=ink,width=3)
save(43,im,'both yellow sun blue sky; P yellow rays and unobstructed sun, Q red rays and green field covering part of sun','P')
im,d=canvas('Tiga contoh hijau',480)
for b,c in zip(equalcards(d,'PQR'),['#155035','#52a762','#b8e5b2']):
 x=(b[0]+b[2])//2;y=277
 d.ellipse((x-74,y-112,x+74,y+112),fill=c,outline=ink,width=3)
 d.line((x,y-98,x,y+98),fill=ink,width=3)
save(52,im,'same stylized leaf shape P dark green, Q medium, R light green','R-Q-P')
im,d=canvas('Empat pola warna',780)
pats={'P':'MK BM BK'.replace(' ',''),'Q':'KMBKMB','R':'MKBMKM','S':'MKBMKB'}
assert pats['P']=='MKBMBK'
cn={'M':red,'K':yellow,'B':blue};nm={'M':'Merah','K':'Kuning','B':'Biru'}
for i,(l,pat)in enumerate(pats.items()):
 y=88+i*169;d.rounded_rectangle((25,y,975,y+153),radius=14,fill=white,outline=muted,width=3);label(d,65,y+71,l,34)
 for j,k in enumerate(pat):
  x=174+j*145;swatch(d,(x-47,y+19,x+47,y+105),cn[k]);label(d,x,y+128,nm[k],21)
save(64,im,'P M K B M B K; Q K M B K M B; R M K B M K M; S M K B M K B (labels)','S')
im,d=canvas('Empat rancangan rumah',760)
for i,l in enumerate('PQRS'):
 x=30+(i%2)*480;y=88+(i//2)*330;tile(d,(x,y,x+460,y+315),l)
 cx=x+228
 # P window same yellow; Q roof blue; R matches; S window outside.
 d.rectangle((cx-85,y+148,cx+85,y+284),fill=yellow,outline=ink,width=3)
 d.polygon([(cx-105,y+148),(cx,y+63),(cx+105,y+148)],fill=blue if l=='Q' else red,outline=ink,width=3)
 wx=cx+125 if l=='S' else cx
 swatch(d,(wx-28,y+184,wx+28,y+240),yellow if l=='P' else blue)
save(82,im,'P yellow body red roof yellow window inside; Q blue roof; R yellow body red roof blue window inside; S blue window outside','R')
im,d=canvas('Tiga pilihan perbaikan',475)
for b,l in zip(equalcards(d,'PQR',top=93,bottom=440),'PQR'):
 x=(b[0]+b[2])//2;col=white if l=='R' else blue
 swatch(d,(b[0]+16,154,b[2]-16,420),col)
 # Circle red on P, blue with white outline on Q, blue on white on R; triangle remains yellow.
 circ=red if l=='P' else blue
 d.ellipse((x-58,181,x+58,297),fill=circ,outline=white if l=='Q' else ink,width=8 if l=='Q' else 3)
 d.polygon([(x,320),(x-49,398),(x+49,398)],fill=yellow,outline=ink,width=3)
save(96,im,'P changes circle red; Q blue circle on same blue field with white outline; R changes field white; yellow triangle in all','Q')
assert len(cards)==13
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='50',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original digital swatches and geometric compositions, illustrative traditional paint model, not measured pigment results',cards=cards),ensure_ascii=False,indent=2)+'\n')
keys=list(cards)
for part in range(3):
 subset=keys[part*6:part*6+6]
 sheet=Image.new('RGB',(1000,3*355),'white');sd=ImageDraw.Draw(sheet)
 for idx,n in enumerate(subset):
  im=Image.open(out/cards[n]['file']);im.thumbnail((490,330),Image.LANCZOS)
  x=(idx%2)*500;y=(idx//2)*355;sheet.paste(im,(x+(500-im.width)//2,y+20));sd.text((x+8,y+2),n,font=ImageFont.truetype(font,18),fill=ink)
 sheet.save(S/f'kontak-{part+1}.png')
print('13 original color cards')
