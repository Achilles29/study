"""Original schematic diagrams for dance reasoning, not demonstrations of risky moves."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math
HERE=Path(__file__).resolve().parent;OUT=HERE/'images'
LINKS={1:(1,'rentang-gerak.png'),2:(1,'bagian-pembelajaran.png'),3:(2,'lintasan-t.png'),4:(1,'waktu-dua-penari.png'),5:(6,'peta-perpindahan.png'),6:(3,'jangkauan-properti.png'),7:(3,'waktu-panggung.png'),8:(1,'catatan-dua-sasaran.png')}
INK='#17384f';BLUE='#276a8e';LIGHT='#bdd4e1';font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
def base(title,h=520):
 im=Image.new('RGB',(1200,h),'#f3f7fa');d=ImageDraw.Draw(im);d.text((25,20),title,font=font(28),fill=INK);d.text((25,h-30),'Skema Project Pintar — baca acuan, legenda, dan konteks soal.',font=font(18),fill=INK);return im,d
def arrow(d,a,b,color=BLUE):
 d.line([a,b],fill=color,width=4);dx=b[0]-a[0];dy=b[1]-a[1];length=math.hypot(dx,dy);ux=dx/length;uy=dy/length
 d.polygon([b,(b[0]-15*ux+6*uy,b[1]-15*uy-6*ux),(b[0]-15*ux-6*uy,b[1]-15*uy+6*ux)],fill=color)
def make():
 OUT.mkdir(exist_ok=True)
 im,d=base('Dua rancangan jangkauan — waktu dan kualitas tetap')
 for i,(span,label)in enumerate([(58,'Awal: ruang kecil'),(145,'Revisi: lebih luas')]):
  x=30+i*590;cx=x+275;d.rounded_rectangle((x,85,x+550,420),radius=14,fill='white',outline=BLUE,width=2)
  d.text((cx,120),label,font=font(25),anchor='mm',fill=INK);d.ellipse((cx-23,153,cx+23,199),outline=INK,width=4)
  d.line((cx,200,cx,300),fill=INK,width=5);d.line((cx-span,224,cx,217,cx+span,224),fill=BLUE,width=5)
  d.line((cx,300,cx-45,354),fill=INK,width=5);d.line((cx,300,cx+45,354),fill=INK,width=5)
  d.text((cx,385),'4 hitungan; ringan dan mengalir',font=font(22),anchor='mm',fill=INK)
 d.text((30,454),'Bagan membandingkan ruang gerak, bukan urutan demonstrasi tubuh.',font=font(23),fill=INK);im.save(OUT/LINKS[1][1])
 im,d=base('Lima bagian rujukan — cuplikan kelas memilih 1, 2, dan 5')
 for i in range(5):
  x=30+i*230;chosen=i in[0,1,4];d.rounded_rectangle((x,145,x+210,330),radius=12,fill=LIGHT if chosen else 'white',outline=BLUE,width=2)
  d.text((x+105,205),str(i+1),font=font(42),anchor='mm',fill=INK);d.text((x+105,279),'Dipilih'if chosen else'Tidak dipilih',font=font(23),anchor='mm',fill=INK)
 d.text((32,382),'Kelompok menambah sambungan baru; hasil disebut cuplikan pembelajaran.',font=font(23),fill=INK)
 d.text((32,425),'Skema rekaan ini tidak menetapkan susunan semua tari tradisi.',font=font(22),fill=INK);im.save(OUT/LINKS[2][1])
 im,d=base('Model pertemuan titik T — waktu harus dibaca bersama jalur')
 arrow(d,(200,270),(850,270));arrow(d,(530,100),(530,415),'#98693c')
 d.ellipse((510,250,550,290),fill='white',outline=INK,width=3);d.text((530,270),'T',font=font(22),anchor='mm',fill=INK)
 d.text((115,218),'A: melintas pada 3',font=font(24),fill=BLUE);d.text((580,150),'B: revisi melintas pada 5',font=font(24),fill='#80532d')
 d.text((32,455),'Titik tidak mewakili seluruh jangkauan tubuh atau properti nyata.',font=font(23),fill=INK);im.save(OUT/LINKS[3][1])
 im,d=base('Rancangan sepuluh hitungan — gerak dan pose dibedakan')
 for i in range(10):d.text((228+i*92,112),str(i+1),font=font(24),anchor='mm',fill=INK)
 for row,(label,values)in enumerate([('Penari A',['M']*5+['H']*5),('Penari B',['H']*2+['M']*5+['H']*3)]):
  y=150+row*105;d.text((25,y+30),label,font=font(25),fill=INK)
  for i,v in enumerate(values):
   x=187+i*92;d.rectangle((x,y,x+82,y+75),fill=LIGHT if v=='M'else'white',outline=BLUE,width=2);d.text((x+41,y+38),v,font=font(27),anchor='mm',fill=INK)
 d.text((32,396),'M = menjalankan gerak motif; H = menahan pose sesuai rancangan.',font=font(23),fill=INK)
 d.text((32,438),'Tanda akhir diberikan sesudah hitungan 10 selesai.',font=font(23),fill=INK);im.save(OUT/LINKS[4][1])
 im,d=base('Denah dari atas — baris A belakang, E depan',h=640)
 x0=140;y0=110;size=75
 for i in range(5):
  d.text((x0+i*size+size/2,y0-25),str(i+1),font=font(24),anchor='mm',fill=INK);d.text((x0-35,y0+i*size+size/2),'ABCDE'[i],font=font(24),anchor='mm',fill=INK)
  for j in range(5):d.rectangle((x0+i*size,y0+j*size,x0+(i+1)*size,y0+(j+1)*size),fill='white',outline='#8caabd',width=2)
 center=lambda row,col:(x0+(col-.5)*size,y0+(row+.5)*size)
 start=center(2,2);turn=center(0,2);end=center(0,4)
 arrow(d,start,(turn[0],turn[1]+15));arrow(d,(turn[0]+12,turn[1]),(end[0]-15,end[1]))
 for p,label in [(start,'C2'),(end,'A4')]:
  d.ellipse((p[0]-14,p[1]-14,p[0]+14,p[1]+14),fill=BLUE);d.text((p[0]+23,p[1]+15),label,font=font(21),fill=INK)
 d.text((328,525),'PENONTON',font=font(27),anchor='mm',fill=INK)
 d.text((610,185),'Rute: belakang dua baris,',font=font(25),fill=INK);d.text((610,225),'kanan penonton dua kolom.',font=font(25),fill=INK)
 d.text((610,300),'Panah menunjukkan perjalanan,',font=font(24),fill=INK);d.text((610,340),'bukan perintah arah hadap.',font=font(24),fill=INK);im.save(OUT/LINKS[5][1])
 im,d=base('Model garis — jarak pusat lima petak',h=560)
 x0=200;scale=145;y=250;centers=[x0,x0+5*scale]
 d.line((x0-40,y,x0+5*scale+40,y),fill='#b2c4d0',width=2)
 for i in range(6):
  x=x0+i*scale;d.line((x,y-12,x,y+12),fill=INK,width=2);d.text((x,y+48),str(i),font=font(24),anchor='mm',fill=INK)
 for x,label in zip(centers,['Pusat A','Pusat B']):d.ellipse((x-16,y-16,x+16,y+16),fill=INK);d.text((x,150),label,font=font(24),anchor='mm',fill=INK)
 d.line((x0,y-48,x0+scale,y-48),fill=BLUE,width=10);d.line((x0+scale,y-48,x0+2*scale,y-48),fill='#bd8c4a',width=10)
 d.line((x0+3*scale,y-48,x0+4*scale,y-48),fill='#bd8c4a',width=10);d.line((x0+4*scale,y-48,x0+5*scale,y-48),fill=BLUE,width=10)
 d.text((42,365),'Biru: tangan 1 petak; cokelat: properti 1 petak. Keduanya menuju teman.',font=font(23),fill=INK)
 d.text((42,412),'Ujung A pada 2; ujung B pada 3. Petak bukan ukuran aman universal.',font=font(23),fill=INK)
 d.text((42,459),'Bagan hanya untuk membaca jangkauan pada model satu garis.',font=font(22),fill=INK);im.save(OUT/LINKS[6][1])
 im,d=base('Susunan awal jatah panggung — semua bagian ikut dihitung')
 labels=[('Pengantar',1),('Tari',4),('Keluar',1)];x=50
 for name,w in labels:
  width=w*175;d.rectangle((x,150,x+width,330),fill=LIGHT if name=='Tari'else'white',outline=BLUE,width=3);d.text((x+width/2,212),name,font=font(27),anchor='mm',fill=INK);d.text((x+width/2,277),str(w)+' menit',font=font(24),anchor='mm',fill=INK);x+=width
 d.text((38,395),'Jatah awal 6 menit; permintaan tambahan dibaca pada konteks soal.',font=font(23),fill=INK);im.save(OUT/LINKS[7][1])
 im,d=base('Catatan dua sasaran — kesempatan dinilai terpisah')
 headers=['Versi','Arah hadap','Perpindahan'];xs=[40,290,700,1160]
 for r,vals in enumerate([headers,['P','4 dari 4','2 dari 3'],['Q','3 dari 4','3 dari 3']]):
  y=110+r*95
  for c,v in enumerate(vals):d.rectangle((xs[c],y,xs[c+1],y+95),fill=LIGHT if r==0 else'white',outline=BLUE,width=2);d.text(((xs[c]+xs[c+1])/2,y+47),v,font=font(27),anchor='mm',fill=INK)
 d.text((36,438),'Jumlah kesempatan sesuai tidak mewakili semua unsur artistik karya.',font=font(23),fill=INK);im.save(OUT/LINKS[8][1])
def decorate(n,items):
 case,name=LINKS[n];q=next(it for it in items if'existing'not in it and it['difficulty']=='sulit'and it['source']['case']==case)
 q['prompt']+='\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/name)}
if __name__=='__main__':make()
