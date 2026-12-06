"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-171';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/logika-dan-berpikir-kritis/03-pola-dan-aturan-alternatif';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'logika2-03.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-logika2-pola-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)


red='#c75757'; azure='#468bad'; yellow='#eaba5d';leaf='#74a76f'
def circle(d,x,y,r=46,c=azure):d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
def square(d,x,y,r=46,c=red):d.rectangle((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
def tri(d,x,y,r=46,c=yellow):d.polygon([(x,y-r),(x-r,y+r),(x+r,y+r)],fill=c,outline=ink,width=3)
def flower(d,x,y,r=45):
 for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
  a=x+dx*r*.55;b=y+dy*r*.55;circle(d,a,b,int(r*.45),yellow)
 circle(d,x,y,int(r*.29),red);d.line((x,y+r,x,y+r*2),fill=leaf,width=8)
 d.ellipse((x-45,y+r*1.4,x,y+r*1.7),fill=leaf,outline=ink,width=2)


import math
def star(d,x,y,r=42,c=yellow):
 pts=[(x+math.cos(-math.pi/2+k*math.pi/5)*(r if k%2==0 else r*.43),y+math.sin(-math.pi/2+k*math.pi/5)*(r if k%2==0 else r*.43))for k in range(10)]
 d.polygon(pts,fill=c,outline=ink,width=3)
def icon(d,x,y,k,r=38):
 if k=='L':
  d.ellipse((x-r,y-r*.55,x+r,y+r*.55),fill=leaf,outline=ink,width=3);d.line((x-r,y+r*.7,x+r,y-r*.7),fill=ink,width=3)
 elif k=='B':d.rounded_rectangle((x-r,y-r*.65,x+r,y+r*.65),radius=18,fill='#a6aeb9',outline=ink,width=3)
 elif k=='*':star(d,x,y,r)
 elif k=='O':circle(d,x,y,r,azure)
 elif k=='T':tri(d,x,y,r,red)
 else:text(d,x,y,k,30)
def strip(title,seq):
 im,d=base(335,title);w=1060/len(seq);r=int(min(39,w*.30))
 for i,k in enumerate(seq):
  cx=int(50+(i+.5)*w);text(d,cx,105,str(i+1),23)
  card(d,(int(cx-w/2+6),140,int(cx+w/2-6),270),'#d4d8db' if k=='_' else '#ffffff')
  if k!='_':icon(d,cx,204,k,r)
 return im
save(1,strip('Pita daun dan batu',['L','?','L','B','L']),'Leaf, blank, leaf, stone, leaf.')
save(5,strip('Dua motif bentuk',['*','O','?','*','O','T']),'Star circle blank star circle triangle.')
def rows(title,counts,kind='dot'):
 im,d=base(155+len(counts)*115,title)
 for i,n in enumerate(counts):
  y=135+i*115;text(d,95,y,f'Baris {i+1}',23)
  for j in range(n):
   x=230+j*80
   if kind=='dot':circle(d,x,y,17,azure)
   elif kind=='tile':square(d,x,y,30,azure)
   else:star(d,x,y,29)
 return im
save(13,rows('Pola bertambah satu titik',[1,2,3]),'Rows of 1,2,3 dots.')
save(27,rows('Empat baris ubin',[4,6,8,10],'tile'),'Four rows 4,6,8,10 tiles.')
save(34,strip('Periksa dua motif',['O','*','T','O','T','T']),'Circle/star/triangle, circle/triangle/triangle; slot5 intentionally wrong.')
save(38,rows('Dua tahap pertama',[2,4],'star'),'First stage2 stars, second4 stars; next6 per rule.')
save(40,strip('Kotak tertutup dan isi yang dicari',['_','_','_','_','?','?','?']),'Positions1–4 concealed, 5–7 to infer from stated ABC cycle.')
# Text on symbolic cards needs distinct B glyph, not stone icon.
def letter_strip(title,seq):
 im,d=base(315,title);w=1060/len(seq)
 for i,k in enumerate(seq):
  cx=int(50+(i+.5)*w);text(d,cx,102,str(i+1),22);card(d,(int(cx-w/2+5),136,int(cx+w/2-5),266),'#d4d8db' if k=='_' else '#ffffff')
  if k!='_':text(d,cx,200,k,30)
 return im
save(67,letter_strip('Pita dengan empat kotak tertutup',list('BC____??')),'B,C then four hidden, two unknown.')
save(88,letter_strip('Dua belas kotak awal',list('AB'*6)),'Twelve alternating A and B labels, not modified yet.')
im,d=base(345,'Dua pita bertanda')
for j in range(10):text(d,195+j*94+45,103,str(j+1),22)
for i,(k,marks) in enumerate([('P',{1,3,5,7,9}),('Q',{1,4,7,10})]):
 y=143+i*95;text(d,100,y+34,k,29)
 for j in range(10):
  x=195+j*94;card(d,(x,y,x+88,y+70),green if j+1 in marks else '#ffffff')
  if j+1 in marks:text(d,x+44,y+35,'✓',31)
save(96,im,'P marked1,3,5,7,9 Q1,4,7,10; common1,7.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='171',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='171',cards=cards),ensure_ascii=False,indent=2)+'\n')
