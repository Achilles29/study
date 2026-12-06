"""Original data visualization diagrams; all values follow reviewed stimuli."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,io
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-224';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-03-sd/bank-soal/matematika/08-data-tabel-dan-diagram-batang'
out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#263e4f';bg='#f4f7f9';blue='#5595b8';pale='#dbeef5';orange='#e6ab6f';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def label(d,x,y,t,z=25,c=ink):d.text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm')
def base(title,h=580,w=1000):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);label(d,w//2,37,title,30);return im,d
files={};cards={};ans={int(l.split('|')[0]):l.split('|')[3]for l in(H/'math3-08.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-math3-data-{n:03}-v1.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/name
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def circle(d,x,y,r=22,half=False):
 if half:d.pieslice((x-r,y-r,x+r,y+r),90,270,fill=blue,outline=ink,width=2)
 else:d.ellipse((x-r,y-r,x+r,y+r),fill=blue,outline=ink,width=2)
def basket(d,x,y):
 d.rounded_rectangle((x-32,y-30,x+32,y+24),radius=10,fill='#f1d49a',outline=ink,width=2)
 d.arc((x-21,y-47,x+21,y-6),180,360,fill=ink,width=4)
 d.line((x-28,y-5,x+28,y-5),fill=ink,width=2)
def pic(n,title,rows,legend,desc,symbol='circle'):
 im,d=base(title,245+len(rows)*99)
 for i,(name,num) in enumerate(rows):
  y=138+i*99;d.rounded_rectangle((35,y-40,965,y+40),radius=10,fill='white',outline='#c8d8e0',width=2)
  label(d,154,y,name,25)
  for v in range(int(num)):
   x=310+v*105
   if symbol=='basket':basket(d,x,y)
   else:circle(d,x,y)
  if num%1:circle(d,310+int(num)*105,y,half=True)
 if legend:label(d,500,im.height-46,legend,23)
 save(n,im,desc)
pic(3,'Pilihan kegiatan',[('Membaca',4),('Menggambar',3),('Bermain',2)],'1 lingkaran = 1 anak','Reading4 drawing3 playing2.')
pic(32,'Jumlah apel',[('A',5),('B',3)],'1 keranjang = 2 apel','A5 and B3 basket icons.',symbol='basket')
pic(40,'Buku pada dua rak',[('A',4),('B',2)],'1 lingkaran = 3 buku','A4 and B2 symbols.')
pic(63,'Kartu terkumpul',[('A',3.5),('B',2.5)],'Lingkaran penuh = 4 kartu; setengah = 2 kartu','A3.5 and B2.5; full4 and half2.')
pic(72,'Piktogram tanpa legenda',[('A',4),('B',2.5)],'Legenda belum diketahui','A4 and B2.5 circles, no scale answer.')
def chart(d,box,cats,vals,start,end,unit,step=1):
 left,top,right,bottom=box;label(d,(left+right)//2,top-24,unit,21)
 height=bottom-top;dy=height/(end-start)
 for k in range(start,end+1,step):
  y=bottom-(k-start)*dy
  d.line((left,y,right,y),fill='#cedce3',width=2);label(d,left-29,y,str(k),20)
 width=(right-left)/len(cats)
 for i,(c,v) in enumerate(zip(cats,vals)):
  x=left+(i+.5)*width;bar=width*.45;y=bottom-(v-start)*dy
  d.rectangle((x-bar/2,y,x+bar/2,bottom),fill=blue if i%2==0 else orange,outline=ink,width=2)
  label(d,x,bottom+30,c,22)
 d.line((left,top,left,bottom,right,bottom),fill=ink,width=3)
def bars(n,title,cats,vals,start,end,unit,desc):
 im,d=base(title,610);chart(d,(150,125,900,520),cats,vals,start,end,unit)
 save(n,im,desc)
bars(7,'Pengunjung pameran buku',['Senin','Selasa','Rabu'],[4,7,5],0,8,'Jumlah pengunjung','Day labels on horizontal axis, visitor count vertical axis.')
bars(10,'Jumlah benda',['A','B','C'],[6,3,5],0,7,'Jumlah benda','A6, B3, C5, unit axis.')
bars(36,'Kartu dua kelompok',['A','B'],[5,9],0,10,'Jumlah kartu','A5 B9 unit ticks.')
bars(43,'Jumlah buah per keranjang',['Apel','Jeruk','Pisang'],[7,11,9],0,12,'Jumlah buah','Apples7 oranges11 bananas9.')
bars(59,'Diagram dengan awal sumbu 5',['A','B'],[10,7],5,11,'Jumlah benda (sumbu mulai dari 5)','Truncated scale 5 to11, A10 B7.')
im,d=base('Pinjaman buku dua kelas',500)
cols=['Kelas','Pagi','Sore','Total'];rows=[cols,['A','?','7','16'],['B','?','?','14'],['Total','17','?','?']]
x0,y0,w,h=70,105,215,81
for r,row in enumerate(rows):
 for c,t in enumerate(row):
  x=x0+c*w;y=y0+r*h
  d.rectangle((x,y,x+w,y+h),fill=pale if r==0 or c==0 else 'white',outline=ink,width=2);label(d,x+w//2,y+h//2,t,28)
save(77,im,'Cross-table header class, morning, afternoon, total; A ?,7,16; B ?,?,14; morning total17.')
im,d=base('Tiga diagram dengan titik awal berbeda',620,1320)
for i,(cat,start,v) in enumerate([('A',5,9),('B',0,6),('C',10,12)]):
 left=i*440
 chart(d,(left+95,135,left+385,500),[cat],[v],start,start+6,f'Sumbu mulai {start}')
label(d,660,584,'Baca nilai pada ujung batang, bukan panjang tampaknya.',24)
save(81,im,'Three single-category graphs same increments, starting 5,0,10, endpoints9,6,12.')
im,d=base('Catatan turus tiga kelompok',540)
def tally(d,x,y,n):
 k=0
 while n:
  q=min(n,5)
  for t in range(min(q,4)):
   xx=x+k*165+t*28;d.line((xx,y-29,xx,y+29),fill=ink,width=5)
  if q==5:d.line((x+k*165-13,y+24,x+k*165+100,y-24),fill='#b66b35',width=5)
  n-=q;k+=1
for i,(name,num)in enumerate([('P',8),('Q',10),('R',6)]):
 y=139+124*i;d.rounded_rectangle((40,y-51,960,y+51),radius=12,fill='white',outline='#b7cbd5',width=2)
 label(d,130,y,name,33);tally(d,320,y,num)
save(97,im,'P five plus3; Q two groups5; R five plus1, each slash is fifth tally mark.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='224',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='224',cards=cards),ensure_ascii=False,indent=2)+'\n')
print(len(files))
