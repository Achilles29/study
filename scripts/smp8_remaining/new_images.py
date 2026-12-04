from core import *
from PIL import Image,ImageDraw,ImageFont
OUT=HERE/'images';OUT.mkdir(exist_ok=True)
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def make(s):
 im=Image.new('RGB',(1100,470),'#f6f9fb');d=ImageDraw.Draw(im);f=ImageFont.truetype(FONT,21);big=ImageFont.truetype(FONT,30)
 titles={'prakarya-budi-daya':'Persemaian kangkung — skema wadah','prakarya-kerajinan':'Anyaman kertas — bagian wadah','prakarya-pengolahan':'Pengolahan ubi — alur yang diperiksa guru','prakarya-rekayasa':'Jembatan kertas — model untuk uji kecil'}
 d.text((32,20),titles[s],font=big,fill='#173e55')
 if s=='prakarya-budi-daya':
  for x,label,blocked in [(100,'Keluaran terbuka',False),(620,'Keluaran tertutup',True)]:
   d.polygon([(x,170),(x+320,170),(x+270,350),(x+50,350)],fill='#c09064',outline='#514438',width=3)
   d.rectangle((x+30,185,x+290,220),fill='#70533b')
   for i in range(4):
    xx=x+65+i*60;d.line((xx,180,xx,120),fill='#407b4a',width=5);d.ellipse((xx-23,125,xx+2,142),fill='#60a45f');d.ellipse((xx,113,xx+25,130),fill='#60a45f')
   d.rectangle((x+145,344,x+175,355),fill='#33434b')
   if blocked:d.rectangle((x+130,355,x+190,370),fill='#777777')
   else:
    for y in [367,390]:d.ellipse((x+155,y,x+164,y+13),fill='#569cce')
   d.text((x+20,75),label,font=f,fill='#173e55')
  d.text((35,425),'Skema, bukan ukuran atau petunjuk jumlah penyiraman.',font=f,fill='#344f60')
 elif s=='prakarya-kerajinan':
  for x,label,gap in [(90,'Sudut lebih rapat',0),(620,'Sudut renggang',15)]:
   d.rounded_rectangle((x,135,x+320,365),12,fill='#d8c096',outline='#7e6444',width=3)
   for j in range(7):d.line((x+20+j*44,150,x+20+j*44,350),fill='#a9824f',width=15)
   for j in range(5):d.line((x+10,155+j*43,x+310-(gap if j<2 else 0),155+j*43),fill='#eddbb7',width=13)
   if gap:d.rectangle((x+270,135,x+320,200),fill='#f6f9fb');d.line((x+270,200,x+320,200),fill='#7e6444',width=3)
   d.text((x+15,75),label,font=f,fill='#173e55')
  d.text((35,425),'Ilustrasi bagian anyaman; kekuatan tetap perlu diuji sesuai tujuan.',font=f,fill='#344f60')
 elif s=='prakarya-pengolahan':
  labels=['Bahan layak\ndan air aman','Ukuran potongan\ndicatat','Proses oleh\npihak berwenang','Pemeriksaan\nsesuai prosedur']
  for j,label in enumerate(labels):
   x=25+j*275;d.rounded_rectangle((x,145,x+230,330),14,fill=['#dfeee0','#fff0d8','#e1eaf4','#ede3f4'][j],outline='#375369',width=2)
   for i,line in enumerate(label.splitlines()):d.text((x+12,205+33*i),line,font=f,fill='#173e55')
   if j<3:d.line((x+235,235,x+265,235),fill='#375369',width=4);d.polygon([(x+268,235),(x+258,228),(x+258,242)],fill='#375369')
  d.text((35,425),'Bagan alur belajar; tidak menetapkan waktu pemasakan universal.',font=f,fill='#344f60')
 else:
  for x,label,fold in [(80,'Contoh datar',False),(610,'Contoh berlipat',True)]:
   d.rectangle((x,270,x+65,360),fill='#9ab4c4');d.rectangle((x+295,270,x+360,360),fill='#9ab4c4')
   if not fold:d.line((x+20,260,x+340,260),fill='#647f91',width=8)
   else:
    pts=[(x+20,260)]+[(x+20+i*40,230 if i%2 else 260)for i in range(1,9)];d.line(pts,fill='#647f91',width=7)
   d.rectangle((x+160,190,x+200,225),fill='#d6a35e');d.line((x+180,227,x+180,249),fill='#526775',width=2)
   d.text((x+50,80),label,font=f,fill='#173e55')
  d.text((35,425),'Model ringan dengan bentang dan muatan uji sebanding; bukan untuk orang.',font=f,fill='#344f60')
 path=OUT/(s+'.png');im.save(path);return path
IMAGES={s:make(s)for s in ['prakarya-budi-daya','prakarya-kerajinan','prakarya-pengolahan','prakarya-rekayasa']}
def decorate(s,n,items):
 if s not in IMAGES:return
 q=next(q for q in items if 'existing'not in q);name=f'proyek-{n:02}.png';q['prompt']+='\n\n[GAMBAR: '+name+']';q['new_images']={name:str(IMAGES[s])}
