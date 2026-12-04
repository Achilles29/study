"""Original labelled diagrams for grade-5 science reasoning."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math
HERE=Path(__file__).resolve().parent;OUT=HERE/'images'
def ft(n=25,b=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold'if b else'')+'.ttf',n)
def canvas(title,subtitle):
 im=Image.new('RGB',(1120,680),'#f4f7fb');d=ImageDraw.Draw(im);d.text((35,25),title,font=ft(31,True),fill='#15334e');d.text((35,80),subtitle,font=ft(22),fill='#304b64');return im,d
def box(d,xy,lines,fill='white',size=25):
 d.rounded_rectangle(xy,14,fill=fill,outline='#42647f',width=3);x0,y0,x1,y1=xy;h=size+12;y=y0+((y1-y0)-len(lines)*h)/2
 for line in lines:
  w=d.textlength(line,font=ft(size));d.text(((x0+x1-w)/2,y),line,font=ft(size),fill='#15334e');y+=h
def arrow(d,a,b,color='#24618b'):
 d.line([a,b],fill=color,width=6);t=math.atan2(b[1]-a[1],b[0]-a[0]);pts=[b]+[(b[0]-20*math.cos(t+s*.5),b[1]-20*math.sin(t+s*.5))for s in[-1,1]];d.polygon(pts,fill=color)
def save(im,name):OUT.mkdir(exist_ok=True);im.save(OUT/name)
def make():
 im,d=canvas('Dua batang pada skala yang sama','Bacaan menunjukkan posisi ujung. Panjang perlu memperhitungkan titik awal.')
 ox,scale=70,65
 for y,name,a,b in[(240,'P',3.2,11.7),(450,'Q',5.0,13.2)]:
  d.text((35,y-45),name,font=ft(30,True),fill='#15334e');d.line((ox,y+60,ox+15*scale,y+60),fill='#42647f',width=3)
  for k in range(16):d.line((ox+k*scale,y+60,ox+k*scale,y+75),fill='#42647f',width=2);d.text((ox+k*scale-10,y+82),str(k),font=ft(18),fill='#15334e')
  d.rectangle((ox+a*scale,y,ox+b*scale,y+35),fill='#306ab1'if name=='P'else'#4b9270');d.text((ox+a*scale-25,y-40),str(a).replace('.',','),font=ft(23),fill='#15334e');d.text((ox+b*scale-25,y-40),str(b).replace('.',','),font=ft(23),fill='#15334e')
 d.text((840,615),'Satuan: cm',font=ft(24),fill='#304b64');save(im,'ujung-batang.png')
 im,d=canvas('Denyut pada tiga waktu pengamatan','Data rekaan satu anak; satuan denyut per menit, bukan batas diagnosis.')
 vals=[80,116,92];names=['Sebelum','Sesudah','Istirahat']
 d.line((120,160,120,555),fill='#42647f',width=3);d.line((120,555,1050,555),fill='#42647f',width=3)
 for val in range(0,121,20):
  y=555-val*3;d.line((115,y,1050,y),fill='#c9d5df',width=1);d.text((55,y-15),str(val),font=ft(21),fill='#15334e')
 for i,(val,name)in enumerate(zip(vals,names)):
  x=230+i*290;d.rectangle((x,555-val*3,x+140,555),fill=['#306ab1','#5b8b63','#7b62a6'][i]);d.text((x+36,515-val*3),str(val),font=ft(27,True),fill='#15334e');d.text((x-5,585),name,font=ft(25),fill='#15334e')
 save(im,'tiga-waktu-denyut.png')
 im,d=canvas('Jejaring makanan latihan','Panah: makanan menuju pemakan. Bagan hanya memuat hubungan yang disebut.')
 pts={'Rumput':(180,350),'Belalang':(485,210),'Kelinci':(485,500),'Katak':(790,210),'Ular':(930,490)}
 for a,b in[('Rumput','Belalang'),('Rumput','Kelinci'),('Belalang','Katak'),('Katak','Ular'),('Kelinci','Ular')]:
  ax,ay=pts[a];bx,by=pts[b];vx,vy=bx-ax,by-ay;ln=(vx*vx+vy*vy)**.5;arrow(d,(ax+vx/ln*88,ay+vy/ln*48),(bx-vx/ln*90,by-vy/ln*50))
 for name,(x,y)in pts.items():box(d,(x-90,y-45,x+90,y+45),[name],'#ddf1e4'if name=='Rumput'else'white',24)
 save(im,'jejaring-lima.png')
 im,d=canvas('Dua proses pada tumbuhan hidup','Fotosintesis memerlukan cahaya yang sesuai; respirasi berlangsung siang dan malam.')
 box(d,(60,185,520,390),['Fotosintesis','dapat menambah oksigen','pada ruang uji terang'],'#deecfa',26)
 box(d,(600,185,1060,390),['Respirasi','menggunakan oksigen','pada siang dan malam'],'#ddf1e4',26)
 box(d,(200,470,920,605),['Perubahan bersih gas','perlu mempertimbangkan kedua proses'],'white',25)
 arrow(d,(290,395),(380,460));arrow(d,(830,395),(740,460));save(im,'dua-proses-tumbuhan.png')
 im,d=canvas('Ukuran butir dan ayakan model','Semua ukuran adalah diameter pada kondisi kering sebelum garam dilarutkan.')
 for x,label,v in[(55,'Kerikil','4 mm'),(405,'Pasir','0,5 mm'),(755,'Garam','0,3 mm')]:box(d,(x,190,x+300,355),[label,v],'#deecfa',29)
 for x in range(100,1020,80):d.rectangle((x,440,x+45,485),fill='white',outline='#42647f',width=3)
 d.text((220,555),'Lubang ayakan: 2 mm',font=ft(32,True),fill='#15334e');save(im,'ukuran-butir.png')
 im,d=canvas('Jalur pada alat pandang dua cermin','Panah menunjukkan perjalanan cahaya: kanan, bawah, lalu kiri menuju mata.')
 box(d,(40,170,300,270),['Benda tersinari'],'#ddf1e4',24);box(d,(40,490,300,590),['Mata'],'#deecfa',26)
 box(d,(750,170,1010,270),['Cermin A'],'white',25);box(d,(750,490,1010,590),['Cermin B'],'white',25)
 arrow(d,(310,220),(740,220));arrow(d,(880,280),(880,480));arrow(d,(740,540),(310,540))
 box(d,(70,325,315,420),['Penghalang buram'],'#eee6fa',21)
 d.text((370,365),'Jalur lurus benda–mata terhalang.',font=ft(23),fill='#304b64');save(im,'dua-cermin.png')
 im,d=canvas('Dua cabang dengan sakelar utama','Model hubungan jalur; setiap cabang kembali ke kutub lain baterai.')
 box(d,(45,290,320,425),['U: tertutup'],'#deecfa',26)
 box(d,(530,160,1045,290),['A: terbuka','Lampu A'],'white',25);box(d,(530,410,1045,540),['B: tertutup','Lampu B'],'white',25)
 arrow(d,(330,325),(520,225));arrow(d,(330,390),(520,475))
 d.text((55,600),'Kondisi gambar sama dengan pertanyaan pertama pada kasus.',font=ft(24),fill='#304b64');save(im,'dua-cabang.png')
 im,d=canvas('Dua penakar pada hujan yang sama','Tegak dan terbuka; angka volume perlu dikaitkan dengan luas mulut.')
 box(d,(70,170,510,550),['Penakar A','Luas 100 cm²','Volume 120 mL'],'#deecfa',31)
 box(d,(610,170,1050,550),['Penakar B','Luas 200 cm²','Volume 240 mL'],'#ddf1e4',31)
 d.text((110,610),'Model: tinggi hujan = volume ÷ luas mulut; 1 mL = 1 cm³.',font=ft(24),fill='#304b64');save(im,'dua-penakar.png')
FILES={1:(1,'ujung-batang.png'),2:(2,'tiga-waktu-denyut.png'),3:(1,'jejaring-lima.png'),4:(3,'dua-proses-tumbuhan.png'),5:(4,'ukuran-butir.png'),6:(2,'dua-cermin.png'),7:(2,'dua-cabang.png'),8:(1,'dua-penakar.png')}
def decorate(n,items):
 case,name=FILES[n];q=next(q for q in items if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case)
 q['prompt']+='\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/name)}
if __name__=='__main__':make()
