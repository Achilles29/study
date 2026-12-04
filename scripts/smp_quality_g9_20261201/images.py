from core import *
from PIL import Image,ImageDraw,ImageFont
OUT=HERE/'images';OUT.mkdir(exist_ok=True);FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def make(name,title,kind):
 im=Image.new('RGB',(1050,560),'#f6f9fb');d=ImageDraw.Draw(im);f=ImageFont.truetype(FONT,25);small=ImageFont.truetype(FONT,20);d.text((25,20),title,font=f,fill='#153e55')
 if kind=='cube':
  A=(220,390);B=(600,390);C=(600,160);D=(220,160);shift=(170,-70)
  up=lambda p:(p[0]+shift[0],p[1]+shift[1]);U=[A,B,C,D]
  for i in range(4):d.line([U[i],U[(i+1)%4]],fill='#377187',width=4);d.line([up(U[i]),up(U[(i+1)%4])],fill='#377187',width=4);d.line([U[i],up(U[i])],fill='#377187',width=4)
  d.line([A,up(C)],fill='#bd6f43',width=4);d.text((380,410),'rusuk pertama',font=small,fill='#153e55');d.text((630,300),'rusuk kedua',font=small,fill='#153e55');d.text((235,100),'rusuk ketiga',font=small,fill='#153e55')
 elif kind=='triangle':
  A=(525,100);B=(180,430);C=(870,430);D=(410,210);E=(640,210)
  d.line([A,B,C,A],fill='#377187',width=4);d.line([D,E],fill='#bd6f43',width=4)
  for p,label in[(A,'A'),(B,'B'),(C,'C'),(D,'D'),(E,'E')]:d.text((p[0]-12,p[1]-30),label,font=f,fill='#153e55')
  d.text((740,260),'DE sejajar BC',font=small,fill='#153e55')
 elif kind=='cylinder':
  d.rectangle((330,180,710,390),fill='#dfebf1');d.ellipse((330,120,710,240),fill='#d0e5ee',outline='#377187',width=4);d.arc((330,330,710,450),0,180,fill='#377187',width=4);d.line([(330,180),(330,390)],fill='#377187',width=4);d.line([(710,180),(710,390)],fill='#377187',width=4)
  d.line([(520,180),(710,180)],fill='#bd6f43',width=4);d.text((600,140),'r',font=f,fill='#153e55');d.text((740,280),'h',font=f,fill='#153e55')
 else:
  d.line([(120,160),(310,160),(460,160),(460,280),(760,280),(760,420),(120,420),(120,160)],fill='#377187',width=4)
  d.rectangle((250,130,390,190),fill='#fff0d9',outline='#377187',width=3);d.text((302,145),'R',font=f,fill='#153e55')
  d.line([(460,160),(460,80),(760,80),(760,280)],fill='#377187',width=4)
  for y in[80,280]:d.rectangle((540,y-30,670,y+30),fill='#dcecdf',outline='#377187',width=3);d.text((583,y-15),'2R',font=f,fill='#153e55')
  for x,y in[(460,160),(760,280)]:d.ellipse((x-7,y-7,x+7,y+7),fill='#153e55')
  d.rectangle((90,250,150,330),fill='#f6f9fb');d.line([(95,270),(145,270)],fill='#153e55',width=4);d.line([(107,300),(133,300)],fill='#153e55',width=4);d.text((45,350),'sumber',font=small,fill='#153e55')
 d.text((25,510),'Skema tidak berskala; gunakan ukuran dan asumsi pada soal.',font=small,fill='#34546a');p=OUT/(name+'.png');im.save(p);return p
ASSETS={'cube':make('balok','Diagonal ruang balok','cube'),'triangle':make('segitiga','Segitiga dan garis sejajar','triangle'),'cylinder':make('tabung','Tabung: jari-jari dan tinggi','cylinder'),'circuit':make('rangkaian','Rangkaian virtual: seri dan paralel','circuit')}
TARGETS={(8,'matematika',5):('diagonal-ruang-0','cube'),(9,'matematika',4):('sejajar-0','triangle'),(9,'matematika',5):('tabung-volume-0','cylinder'),(9,'ipa',3):('campuran-0','circuit')}
def decorate(g,s,n,items):
 if(g,s,n)not in TARGETS:return
 design,key=TARGETS[g,s,n];q=next((x for x in items if'existing'not in x and x['source']['design']==design),None)
 if q:
  name=key+'.png';q['prompt']+='\n\n[GAMBAR: '+name+']';q['new_images']={name:str(ASSETS[key])}
