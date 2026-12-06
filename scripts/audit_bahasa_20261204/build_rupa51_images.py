"""Original 2D texture-pattern diagrams, not photos or claims of tactile surface."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,json,hashlib,io
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-51';S.mkdir(exist_ok=True)
assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-rupa/03-tekstur-benda';out=ROOT/folder/'gambar'
ink='#203851';bg='#f7fafc';white='#ffffff';pale='#e1edf2';green='#a7d4aa';brown='#e6bd8c';muted='#a1b6c8';stroke='#294d62';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def canvas(title,h=480):
 im=Image.new('RGB',(1000,h),bg);d=ImageDraw.Draw(im);d.text((30,20),title,font=ImageFont.truetype(font,32),fill=ink);return im,d
def label(d,x,y,s,sz=30):d.text((x,y),s,font=ImageFont.truetype(font,sz),fill=ink,anchor='mm')
def tile(d,box,l):
 d.rounded_rectangle(box,radius=13,fill=white,outline=muted,width=3);d.text((box[0]+14,box[1]+8),l,font=ImageFont.truetype(font,30),fill=ink)
def cards_h(d,labels,top=96,bottom=440):
 gap=18;w=(930-gap*(len(labels)-1))//len(labels)
 b=[]
 for i,l in enumerate(labels):
  x=35+i*(w+gap);box=(x,top,x+w,bottom);tile(d,box,l);b.append(box)
 return b
def pattern(im,box,kind,shape='rect',base=pale):
 x0,y0,x1,y1=map(int,box);w=x1-x0+1;h=y1-y0+1
 lay=Image.new('RGB',(w,h),base);d=ImageDraw.Draw(lay);mask=Image.new('L',(w,h),0);m=ImageDraw.Draw(mask)
 if shape=='rect':m.rectangle((0,0,w-1,h-1),fill=255)
 elif shape=='oval':m.ellipse((0,0,w-1,h-1),fill=255)
 elif shape=='triangle':m.polygon([(0,h//2),(w-1,0),(w-1,h-1)],fill=255)
 else:raise ValueError(shape)
 if kind=='dots':
  for y in range(16,h,28):
   for x in range(15+(y//28%2)*10,w,29):d.ellipse((x-4,y-4,x+4,y+4),fill=stroke)
 elif kind in ('lines','cross'):
  for y in range(12,h,24):d.line((0,y,w,y),fill=stroke,width=4)
  if kind=='cross':
   for x in range(12,w,24):d.line((x,0,x,h),fill=stroke,width=4)
 elif kind=='wood':
  for j in range(-1,8):
   pts=[(x,int(14+j*30+8*math.sin(x/37+j*.85)+4*math.sin(x/15+j)))for x in range(w)]
   d.line(pts,fill=stroke,width=4)
 elif kind=='checker':
  for j,y in enumerate(range(0,h,31)):
   for i,x in enumerate(range(0,w,31)):
    if (i+j)%2==0:d.rectangle((x,y,x+30,y+30),fill=stroke)
 elif kind=='circles':
  for y in range(18,h,37):
   for x in range(18,w,37):d.ellipse((x-8,y-8,x+8,y+8),outline=stroke,width=3)
 elif kind in ('short','sparse','dense'):
  sep=44 if kind=='sparse' else 24
  for y in range(18,h,26):
   for x in range(14,w,sep):d.line((x,y,x+11,y-8),fill=stroke,width=3)
 elif kind in ('pebbles_sparse','pebbles_dense'):
  sep=62 if kind=='pebbles_sparse' else 34
  for j,y in enumerate(range(18,h,sep)):
   for i,x in enumerate(range(18+(j%2)*10,w,sep)):
    if x+10<w and y+9<h:d.ellipse((x-10,y-7,x+10,y+7),fill='#b7c5cb',outline=stroke,width=2)
 elif kind=='scales':
  for j,y in enumerate(range(-8,h,21)):
   for x in range(-18+(j%2)*18,w,36):d.arc((x,y,x+36,y+32),0,180,fill=stroke,width=3)
 elif kind=='vertical':
  for x in range(10,w,14):d.line((x,0,x,h),fill=stroke,width=3)
 elif kind=='plain':pass
 else:raise ValueError(kind)
 im.paste(lay,(x0,y0),mask)
 d=ImageDraw.Draw(im)
 if shape=='rect':d.rectangle(box,outline=ink,width=3)
 elif shape=='oval':d.ellipse(box,outline=ink,width=3)
 else:d.polygon([(x0,y0+h//2),(x1,y0),(x1,y1)],outline=ink,width=3)
files={};records={}
def save(n,im,description,answer):
 name=f'revisi-tekstur-{n:03}.png';p=out/name;b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue()
 if p.exists():assert p.read_bytes()==data,name
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();records[str(n)]={'file':name,'description':description,'answer':answer}
def showcase(n,title,patterns,ans,desc,shape='rect'):
 im,d=canvas(title)
 for b,k in zip(cards_h(d,'PQRS'[:len(patterns)]),patterns):
  cx=(b[0]+b[2])//2;r=min(120,(b[2]-b[0]-38)//2)
  pattern(im,(cx-r,270-r,cx+r,270+r),k,shape=shape)
 save(n,im,desc,ans)
showcase(4,'Pola permukaan rekaan',['plain','dots'],'Q','P blank; Q dots')
showcase(8,'Empat pola permukaan',['plain','dots','lines','cross'],'R','P blank; Q dots; R closely spaced horizontal lines; S crossing grid')
showcase(12,'Pola pada bidang',['wood','circles','checker'],'P','P curved irregular long lines like woodgrain; Q rings; R checker')
showcase(16,'Dua bidang lingkaran',['plain','short'],'Q','equal circles P blank Q repeated short strokes',shape='oval')
showcase(20,'Tiga pola goresan',['cross','lines','dots'],'P','P intersecting horizontal / vertical lines; Q parallel; R dots')
showcase(25,'Dua gambar butiran',['pebbles_sparse','pebbles_dense'],'Q','same size fields and pebbles; Q more densely spaced')
showcase(29,'Jarak goresan',['sparse','dense'],'Garis renggang','P same short strokes farther apart; Q closer rows')
showcase(34,'Pilih pola sisik',['lines','dots','cross','scales'],'S','P parallel strokes; Q dots; R grid; S staggered arcs like scales')
im,d=canvas('Dua gambar daun',520)
for b,l in zip(cards_h(d,'PQ',top=96,bottom=477),'PQ'):
 cx=(b[0]+b[2])//2
 pattern(im,(cx-112,169,cx+112,438),'plain' if l=='P' else 'dots',shape='oval',base=green)
 d.line((cx,185,cx,421),fill=ink,width=5)
 for y in (240,275,310,345):
  d.line((cx,y,cx-66,y-31),fill=ink,width=4);d.line((cx,y,cx+66,y-31),fill=ink,width=4)
save(43,im,'P leaf central vein and branches only; Q also dotted field','P')
im,d=canvas('Empat rancangan pohon',780)
for i,l in enumerate('PQRS'):
 x=35+(i%2)*470;y=90+(i//2)*330;tile(d,(x,y,x+450,y+310),l);cx=x+225
 if l=='R':pattern(im,(x+39,y+64,x+410,y+296),'cross',base=white)
 trunk='dots' if l=='P' else 'vertical'
 crown='vertical' if l in 'PS' else 'dots'
 pattern(im,(cx-39,y+170,cx+39,y+282),trunk,base=brown)
 pattern(im,(cx-113,y+60,cx+113,y+191),crown,shape='oval',base=green)
save(52,im,'P dots trunk and vertical crown; Q vertical trunk dotted crown blank background; R correct tree but crosshatch background; S vertical patterns both','Q')
im,d=canvas('Empat pilihan pola enam petak',780)
pats={'P':'LDTLTD','Q':'DLTDLT','R':'LDTLDL','S':'LDTLDT'};kind={'L':'lines','D':'dots','T':'cross'}
for i,(l,seq) in enumerate(pats.items()):
 y=90+i*165;d.rounded_rectangle((25,y,975,y+151),radius=14,fill=white,outline=muted,width=3);label(d,65,y+75,l,32)
 for j,k in enumerate(seq):
  cx=174+j*145;pattern(im,(cx-45,y+28,cx+45,y+120),kind[k])
save(64,im,'P L D T L T D; Q D L T D L T; R L D T L D L; S L D T L D T. L parallel, D dots, T cross','S')
im,d=canvas('Empat gambar ikan',780)
for i,l in enumerate('PQRS'):
 x=35+(i%2)*470;y=90+(i//2)*330;tile(d,(x,y,x+450,y+310),l)
 if l=='S':pattern(im,(x+23,y+62,x+426,y+291),'lines',base=white)
 # Tail starts at body right; body overlaps tail tip slightly (like fish silhouette).
 tail='scales' if l=='P' else 'plain' if l=='Q' else 'dots'
 body='dots' if l=='P' else 'scales'
 pattern(im,(x+275,y+111,x+416,y+253),tail,shape='triangle',base=green)
 pattern(im,(x+38,y+95,x+286,y+267),body,shape='oval',base=pale)
 d.ellipse((x+79,y+154,x+92,y+167),fill=ink)
save(82,im,'P dotted body scales tail; Q scale body blank tail; R scale body dotted tail and blank background; S same as R with lined background','R')
im,d=canvas('Tiga pilihan perbaikan',490)
for b,l in zip(cards_h(d,'PQR',top=94,bottom=450),'PQR'):
 cx=(b[0]+b[2])//2
 if l=='R':pattern(im,(b[0]+15,156,b[2]-15,430),'dots',base=white)
 d.line((cx,243,cx,416),fill=ink,width=6)
 # Stylized leaf, same size each; P changes leaf to dots.
 pattern(im,(cx+10,312,cx+90,371),'dots' if l=='P' else 'lines',shape='oval',base=green)
 for dx,dy in [(0,-49),(-45,-16),(45,-16),(-29,36),(29,36)]:
  pattern(im,(cx+dx-32,249+dy-32,cx+dx+32,249+dy+32),'dots',shape='oval',base='#f2bc78')
 pattern(im,(cx-20,229,cx+20,269),'dots',shape='oval',base='#f1d77f')
save(96,im,'All flowers have dots added; P changes leaf to dots; Q retains lined leaf and plain background; R dots background','Q')
assert len(records)==13
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='51',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Locally drawn original 2D texture patterns and compositions; no assertion of real physical surface from diagrams',cards=records),ensure_ascii=False,indent=2)+'\n')
keys=list(records)
for part in range(3):
 sheet=Image.new('RGB',(1000,1065),'white');sd=ImageDraw.Draw(sheet)
 for idx,n in enumerate(keys[part*6:part*6+6]):
  im=Image.open(out/records[n]['file']);im.thumbnail((490,330),Image.LANCZOS);x=(idx%2)*500;y=(idx//2)*355;sheet.paste(im,(x+(500-im.width)//2,y+20));sd.text((x+8,y+2),n,font=ImageFont.truetype(font,18),fill=ink)
 sheet.save(S/f'kontak-{part+1}.png')
print('13 original schematic pattern cards')
