"""Original teaching diagrams rendered from code; no copied photographs or missing audio."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import textwrap,math
HERE=Path(__file__).resolve().parent;OUT=HERE/'images'
LINKS={1:(1,'dukungan-umpan.png'),2:(1,'koreksi-arah.png'),3:(6,'gulir-sasaran.png'),4:(7,'hasil-lompat.png'),5:(8,'jalur-matras.png'),6:(1,'pola-delapan.png'),7:(1,'data-nadi.png'),8:(2,'label-minuman.png')}
font=lambda size:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',size)
INK='#173650';BLUE='#2e6b91';RED='#a13d37'
def canvas(title,width=1160,height=440):
 im=Image.new('RGB',(width,height),'#f2f7fb');d=ImageDraw.Draw(im);d.text((25,18),title,font=font(28),fill=INK)
 d.text((25,height-32),'Ilustrasi Project Pintar — baca bersama keterangan soal.',font=font(17),fill='#466278');return im,d
def arrow(d,a,b,fill=BLUE,width=4):
 d.line([a,b],fill=fill,width=width);dx=b[0]-a[0];dy=b[1]-a[1];length=math.hypot(dx,dy);ux=dx/length;uy=dy/length
 d.polygon([b,(b[0]-16*ux+7*uy,b[1]-16*uy-7*ux),(b[0]-16*ux-7*uy,b[1]-16*uy+7*ux)],fill=fill)
def cards(n,title,entries):
 im,d=canvas(title);w=1100/len(entries)
 for i,(label,body)in enumerate(entries):
  x=25+i*w;d.rounded_rectangle((x,92,x+w-15,360),radius=14,fill='white',outline='#7195b2',width=2)
  d.text((x+16,112),label,font=font(25),fill=BLUE)
  for j,line in enumerate(textwrap.wrap(body,width=int((w-40)/12))):
   assert j<6;d.text((x+16,162+j*30),line,font=font(22),fill=INK)
 im.save(OUT/LINKS[n][1])
def make():
 OUT.mkdir(exist_ok=True)
 im,d=canvas('Dukungan dalam permainan empat lawan dua',height=500)
 d.rounded_rectangle((25,70,1135,445),radius=12,fill='white',outline='#7195b2',width=2)
 points={'P':(115,245),'A':(480,120),'B':(340,355),'C':(990,210),'J1':(285,187),'J2':(760,365)}
 def connect(a,b,color):
  dx=b[0]-a[0];dy=b[1]-a[1];length=math.hypot(dx,dy);ux=dx/length;uy=dy/length
  arrow(d,(a[0]+30*ux,a[1]+30*uy),(b[0]-32*ux,b[1]-32*uy),color)
 connect(points['P'],points['A'],RED);connect(points['P'],points['B'],BLUE)
 for label,(x,y)in points.items():
  color=RED if label.startswith('J')else BLUE;d.ellipse((x-24,y-24,x+24,y+24),fill=color)
  d.text((x,y),label,font=font(22),anchor='mm',fill='white')
 d.text((62,282),'Pembawa bola',font=font(19),fill=INK);d.text((435,75),'A tanpa penjaga langsung',font=font(18),fill=INK)
 d.text((283,391),'B siap; jalur terbuka',font=font(18),fill=INK);d.text((770,245),'C di luar jangkauan latihan',font=font(18),fill=INK)
 d.text((264,226),'J1 menutup jalur ke A',font=font(18),fill=RED)
 d.text((770,91),'J1 dan J2 = penjaga',font=font(18),fill=INK)
 im.save(OUT/LINKS[1][1])
 cards(2,'Arah umpan kaki — hasil pengamatan',[('Hasil bola','Sering melewati sisi kanan sasaran'),('Arah gerak','Kaki tumpu dan bidang sentuh belum mengarah ke jalur tujuan'),('Jarak','Masih sesuai kemampuan')])
 im,d=canvas('Guliran bola menuju sasaran')
 d.rectangle((75,100,1080,355),fill='white',outline='#7195b2',width=2)
 d.ellipse((110,210,150,250),fill=BLUE);d.rectangle((880,180,960,280),outline=INK,width=4)
 arrow(d,(160,230),(860,230),BLUE);arrow(d,(160,230),(850,335),RED)
 d.text((560,190),'Jalur ke sasaran',font=font(22),fill=BLUE);d.text((470,318),'Hasil menyimpang dari jalur',font=font(21),fill=RED)
 d.text((866,136),'Sasaran',font=font(23),fill=INK);im.save(OUT/LINKS[3][1])
 cards(4,'Catatan lompat — aturan latihan rekaan',[('Percobaan 1','2,8 m — sah'),('Percobaan 2','3,1 m — melewati garis'),('Percobaan 3','3,0 m — sah')])
 im,d=canvas('Pengaturan satu matras — pergantian sesuai arahan')
 d.rounded_rectangle((370,100,790,300),radius=20,fill='#b7dce6',outline=BLUE,width=3)
 d.text((580,180),'MATRAS',font=font(30),anchor='mm',fill=INK);d.text((580,230),'Area gerak satu peserta',font=font(21),anchor='mm',fill=INK)
 arrow(d,(110,180),(350,180));arrow(d,(810,180),(1050,180))
 d.text((100,126),'Jalur masuk',font=font(22),fill=INK);d.text((865,126),'Jalur keluar',font=font(22),fill=INK)
 d.rounded_rectangle((75,278,305,376),radius=10,fill='white',outline=BLUE,width=2)
 d.text((190,310),'TEMPAT TUNGGU',font=font(20),anchor='mm',fill=INK);d.text((190,347),'Di luar jalur gerak',font=font(18),anchor='mm',fill=INK)
 d.text((430,344),'Masuk setelah area siap',font=font(22),fill=INK);im.save(OUT/LINKS[5][1])
 im,d=canvas('Pola langkah delapan hitungan')
 labels=['Kanan','Rapat kiri','Kiri','Rapat kanan']*2
 for i,label in enumerate(labels):
  x=25+i*140;d.rounded_rectangle((x,120,x+130,315),radius=10,fill='white',outline=BLUE,width=2)
  d.text((x+65,157),str(i+1),font=font(30),anchor='mm',fill=INK)
  for j,line in enumerate(textwrap.wrap(label,width=9)):d.text((x+65,218+j*30),line,font=font(20),anchor='mm',fill=INK)
 d.text((140,83),'Pengulangan pertama',font=font(23),fill=INK);d.text((700,83),'Pengulangan kedua',font=font(23),fill=INK)
 d.text((28,355),'Kanan/kiri mengikuti tubuh peserta; lihat urutan lengkap pada teks.',font=font(21),fill=INK);im.save(OUT/LINKS[6][1])
 cards(7,'Data rekaan untuk belajar membaca laju',[('Catatan P','24 denyut dihitung selama 20 detik'),('Catatan Q','24 denyut dihitung selama 30 detik'),('Tujuan','Bandingkan laju; bukan diagnosis atau peringkat kesehatan')])
 cards(8,'Label rekaan — bandingkan volume yang sama',[('Minuman A','Gula total 6 g per 150 mL'),('Minuman B','Gula total 4 g per 100 mL'),('Latihan membaca','Bandingkan 300 mL masing-masing; bukan anjuran porsi')])
def decorate(n,items):
 case,name=LINKS[n]
 q=next(it for it in items if'existing'not in it and it['difficulty']=='sulit'and it['source']['case']==case)
 q['prompt']+='\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/name)}
