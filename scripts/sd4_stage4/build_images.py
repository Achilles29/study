"""Original code-drawn diagrams for explicit enrichment question data."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
OUT=Path(__file__).resolve().parent/'images';OUT.mkdir(exist_ok=True)
def font(n=24):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
def sheet(title,w=1100,h=560):
 im=Image.new('RGB',(w,h),'#f6f8fc');d=ImageDraw.Draw(im)
 d.rounded_rectangle((15,15,w-15,h-15),18,fill='white',outline='#ccd7e7',width=2)
 d.text((45,35),title,font=font(28),fill='#183052');return im,d
def save(im,name):im.save(OUT/name,optimize=True)
def arrow(d,a,b):
 x,y=a;u,v=b;dx=u-x;dy=v-y;length=(dx*dx+dy*dy)**.5;ex=u-35*dx/length;ey=v-35*dy/length
 d.line((x+35*dx/length,y+35*dy/length,ex,ey),fill='#536c93',width=4)
 d.polygon([(ex,ey),(ex-15*dx/length+8*dy/length,ey-15*dy/length-8*dx/length),(ex-15*dx/length-8*dy/length,ey-15*dy/length+8*dx/length)],fill='#536c93')
im,d=sheet('Jejaring model: makanan menuju pemakan')
pts={'P':(170,180),'Q':(170,365),'A':(535,180),'B':(535,365),'C':(900,270)}
for a,b in [('P','A'),('P','B'),('Q','B'),('A','C'),('B','C')]:arrow(d,pts[a],pts[b])
for n,(x,y)in pts.items():
 d.ellipse((x-31,y-31,x+31,y+31),fill='#dce7fc',outline='#355dc5',width=3);d.text((x-10,y-17),n,font=font(26),fill='#183052')
d.text((50,470),'P dan Q = produsen; hanya lima hubungan ini yang dimodelkan.',font=font(23),fill='#3b4f6c')
save(im,'jejaring-pq.png')

im,d=sheet('Kehilangan air pada tiga ulangan')
for row,(name,vals,color)in enumerate([('P',[3,4,5],'#355dc5'),('Q',[2,4,6],'#a8437d')]):
 y=115+row*175;d.text((60,y+45),name,font=font(27),fill='#183052')
 for i,v in enumerate(vals):
  x=185+i*275;d.rounded_rectangle((x,y,x+200,y+100),12,fill=color)
  d.text((x+85,y+30),str(v),font=font(32),fill='white')
d.text((50,480),'Angka = unit air yang hilang; ulangan 1, 2, 3 dari kiri.',font=font(24),fill='#3b4f6c')
save(im,'ulangan-air.png')

im,d=sheet('Dua grafik memakai skala berbeda')
for name,x,height,scale,col in [('A',170,4,2,'#355dc5'),('B',650,3,3,'#a8437d')]:
 d.text((x,105),'Grafik '+name,font=font(26),fill='#183052')
 for i in range(height):d.rectangle((x,390-50*(i+1),x+140,390-50*i),fill=col,outline='white',width=2)
 d.text((x,410),str(height)+' petak',font=font(24),fill='#183052')
 d.text((x-30,460),'1 petak = '+str(scale)+' unit',font=font(24),fill='#3b4f6c')
save(im,'skala-grafik.png')

im,d=sheet('Grid model: tiap perpindahan sisi = 100 m')
for r in range(3):
 for c in range(3):
  x=350+c*115;y=110+r*115
  d.rectangle((x,y,x+115,y+115),fill='#e3e9f2'if(r,c)==(1,1)else'#f8fbff',outline='#8799b2',width=2)
  if(r,c)==(1,1):d.text((x+45,y+35),'X',font=font(34),fill='#576d86')
d.text((385,370),'S',font=font(30),fill='#214b9a');d.text((615,140),'T',font=font(30),fill='#a8437d')
d.text((50,490),'S kiri bawah, T kanan atas. Hanya kanan/atas; pusat ditutup.',font=font(23),fill='#3b4f6c')
save(im,'peta-grid.png')

im,d=sheet('Tiga rencana pada model keputusan')
for i,(name,save_v,cost)in enumerate([('P',10,4),('Q',10,3),('R',12,5)]):
 x=65+i*345;d.rounded_rectangle((x,135,x+300,400),12,fill='#edf3ff',outline='#a8badd',width=2)
 d.text((x+125,165),name,font=font(30),fill='#183052')
 d.text((x+35,235),'Hemat: '+str(save_v),font=font(26),fill='#183052')
 d.text((x+35,300),'Biaya: '+str(cost),font=font(26),fill='#183052')
d.text((50,470),'Layanan sama: 6 kelompok. Angka memakai unit rekaan.',font=font(24),fill='#3b4f6c')
save(im,'rencana-sumber-daya.png')

im,d=sheet('Hasil uji pada dua kondisi')
for i,(name,n,col)in enumerate([('Terang',8,'#355dc5'),('Redup',2,'#a8437d')]):
 y=135+i*150;d.text((55,y+22),name,font=font(25),fill='#183052')
 for c in range(10):
  x=270+c*72;d.rounded_rectangle((x,y,x+54,y+65),6,fill=col if c<n else'#e6ebf3')
 d.text((275,y+80),str(n)+' benar dari 10',font=font(24),fill='#183052')
d.text((50,490),'Kotak berwarna = benar. Jumlah uji setiap kondisi sama.',font=font(23),fill='#3b4f6c')
save(im,'uji-terang-redup.png')

im,d=sheet('Cuplikan draf keluaran untuk diperiksa')
d.rounded_rectangle((130,130,970,400),16,fill='#fff3db',outline='#c8a660',width=2)
d.text((200,175),'3 + 4 = 7',font=font(36),fill='#183052')
d.text((200,280),'5 + 6 = 12',font=font(36),fill='#183052')
d.text((50,470),'Ini contoh draf, bukan kunci. Periksa setiap hitungan.',font=font(24),fill='#3b4f6c')
save(im,'draf-hitungan.png')

im,d=sheet('Pesan rekaan: apakah permintaannya layak diikuti?')
d.rounded_rectangle((100,140,1000,390),16,fill='#edf3ff',outline='#9bb0d5',width=2)
d.text((150,185),'Hadiah untukmu!',font=font(32),fill='#183052')
d.text((150,270),'Kirim kata sandimu agar hadiah dikirim.',font=font(30),fill='#183052')
d.text((50,475),'Simulasi tanpa tautan atau akun asli.',font=font(24),fill='#3b4f6c')
save(im,'pesan-hadiah.png')
print('8 original diagrams ready.')
