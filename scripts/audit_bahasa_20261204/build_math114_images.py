"""Original SD2 addition and subtraction diagrams."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-114';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/matematika/02-penjumlahan-dan-pengurangan-sampai-100';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
ink='#283d51';blue='#4690b8';yellow='#efc85b';green='#6da781';red='#c9625d';pale='#fffdf6';bg='#eff5f8';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def tx(d,x,y,t,z=24,c=ink):d.multiline_text((x,y),str(t),font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=4)
def rect(d,b,c=pale):d.rounded_rectangle(b,radius=9,fill=c,outline='#a0b7c7',width=3)
def line(d,p,c=ink,w=4):d.line(p,fill=c,width=w,joint='curve')
def base(w,h,t):
 im=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(im);tx(d,w/2,36,t,29);return im,d
def shape(d,x,y,k,r=36):
 if k=='c':d.ellipse((x-r,y-r,x+r,y+r),fill=blue,outline=ink,width=2)
 elif k=='q':d.rectangle((x-r,y-r,x+r,y+r),fill=green,outline=ink,width=3)
 elif k=='t':d.polygon([(x,y-r),(x+r,y+r),(x-r,y+r)],fill=red,outline=ink)
 elif k=='s':
  pts=[(x+(r if j%2==0 else .43*r)*math.cos(j*math.pi/5-math.pi/2),y+(r if j%2==0 else .43*r)*math.sin(j*math.pi/5-math.pi/2))for j in range(10)]
  d.polygon(pts,fill=yellow,outline=ink)
 else:tx(d,x,y,k,42)
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'math2-02.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-mat2-tambah-kurang-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
 if p.exists():assert p.read_bytes()==data,fn
 else:p.write_bytes(data)
 files[fn]=hashlib.sha256(data).hexdigest();cards[str(n)]={'file':fn,'answer':ans,'description':desc}
def table(n,title,heads,rows,ans,desc,w=1170,widths=None):
 h=74+82*(len(rows)+1)+12;im,d=base(w,h,title);rect(d,(20,76,w-20,h-10));weights=widths or [1]*len(heads);edges=[30]
 for z in weights:edges.append(edges[-1]+(w-60)*z/sum(weights))
 def cell(a,b,y,t,z=23):
  t=str(t);f=ImageFont.truetype(font,z)
  while max(f.getlength(x)for x in t.splitlines())>b-a-16 and z>13:z-=1;f=ImageFont.truetype(font,z)
  tx(d,(a+b)/2,y,t,z)
 for j,t in enumerate(heads):cell(edges[j],edges[j+1],116,t,21)
 for i,row in enumerate(rows):
  y=76+82*(i+1);line(d,[(30,y),(w-30,y)],'#a7bcc9',2)
  for j,t in enumerate(row):cell(edges[j],edges[j+1],y+41,t)
 save(n,im,ans,desc)
def compare(n,title,rows,ans,desc):
 cols=max(len(seq)for _,seq in rows);w=1160;h=100+len(rows)*132;im,d=base(w,h,title);gap=(w-215)/cols
 for i in range(cols):tx(d,195+(i+.5)*gap,78,str(i+1),22)
 for j,(lab,seq)in enumerate(rows):
  y=92+j*132;tx(d,94,y+53,lab,23)
  for i,k in enumerate(seq):
   x=195+i*gap;rect(d,(x,y,x+gap-12,y+107));shape(d,x+(gap-12)/2,y+53,k,35)
 save(n,im,ans,desc)

def rod(d,x,y,w=55,h=198):
 d.rectangle((x,y,x+w,y+h),fill='#81b0cc',outline=ink,width=2)
 for i in range(1,10):line(d,[(x,y+h*i/10),(x+w,y+h*i/10)],ink,1)
def rods(n,title,nrod,nunit,desc):
 w=1160;im,d=base(w,440,title);cut=765 if nunit else w-30;rect(d,(20,85,cut,410));tx(d,(20+cut)/2,119,'Batang puluhan (10)',26)
 gap=(cut-65)/max(nrod,1);rw=min(54,gap-17)
 for i in range(nrod):rod(d,43+(i+.5)*gap-rw/2,179,rw,190)
 if nunit:
  rect(d,(785,85,1140,410));tx(d,962,119,'Kotak satuan (1)',24)
  for i in range(nunit):
   x=815+(i%5)*60;y=175+(i//5)*56;d.rectangle((x,y,x+42,y+42),fill=yellow,outline=ink,width=2)
 save(n,im,author[n],desc)
def numline(n,title,labels,desc,highlight=None):
 w=1160;im,d=base(w,275,title);x1=100;x2=1060;y=160;line(d,[(x1-30,y),(x2+25,y)],ink,4);d.polygon([(x2+38,y),(x2+15,y-11),(x2+15,y+11)],fill=ink)
 gap=(x2-x1)/(len(labels)-1)
 for i,lab in enumerate(labels):
  x=x1+i*gap;line(d,[(x,y-17),(x,y+17)],ink,4);tx(d,x,208,lab,35,red if highlight==i else ink)
 save(n,im,author[n],desc)
def cardsrow(n,title,nums,desc):
 w=1160;im,d=base(w,285,title);gap=(w-60)/len(nums)
 for i,num in enumerate(nums):
  x=30+i*gap;rect(d,(x,93,x+gap-17,250));tx(d,x+(gap-17)/2,170,num,54)
 save(n,im,author[n],desc)

im,d=base(1160,320,'Papan skor');rect(d,(50,90,550,290));rect(d,(610,90,1110,290));tx(d,300,132,'Skor awal',27);tx(d,300,215,'92',58);tx(d,860,132,'Perubahan',27);tx(d,860,215,'−30',58,red);save(6,im,author[6],'92 minus30')
im,d=base(1160,400,'Lompatan kelinci');x0=130;gap=220;y=235;line(d,[(90,y),(1090,y)],ink,4)
for i,n in enumerate([18,19,20,21,22]):
 x=x0+i*gap;line(d,[(x,y-14),(x,y+14)],ink,3);tx(d,x,285,n,37)
x=x0+gap;cy=150;d.ellipse((x-32,cy-30,x+32,cy+25),fill='#e4d7c7',outline=ink,width=3);d.ellipse((x-27,cy-75,x-7,cy-25),fill='#e4d7c7',outline=ink);d.ellipse((x+7,cy-75,x+27,cy-25),fill='#e4d7c7',outline=ink);d.ellipse((x+8,cy-3,x+16,cy+5),fill=ink)
line(d,[(x+74,155),(x+gap-25,155)],green,5);d.polygon([(x+gap-25,155),(x+gap-45,142),(x+gap-45,168)],fill=green);save(7,im,author[7],'rabbit starts 19, one step right to20')
im,d=base(1160,390,'Tambahan dua ikat');rect(d,(40,86,555,360));rect(d,(605,86,1120,360));tx(d,297,128,'Kotak P',32);tx(d,297,235,'56 kartu',45);tx(d,862,128,'Tambahan dari Q',30)
for i in range(2):
 x=675+i*190;rect(d,(x,185,x+158,311),'#c6e1ef');tx(d,x+79,246,'10',38)
save(8,im,author[8],'56 plus two packs10')
im,d=base(1160,470,'Tambahkan manik lepas');rect(d,(25,85,780,440));rect(d,(800,85,1135,440));tx(d,402,120,'Awal',28);tx(d,967,120,'Tambahan',28)
for j in range(2):
 x=58+j*170;rect(d,(x,165,x+150,370),'#dceaf3')
 for i in range(10):
  a=x+32+(i%2)*82;b=189+(i//2)*40;d.ellipse((a-13,b-13,a+13,b+13),fill=blue,outline=ink)
for i in range(7):
 x=433+(i%4)*75;y=200+(i//4)*95;d.ellipse((x-23,y-23,x+23,y+23),fill=yellow,outline=ink,width=2)
for i in range(3):
 x=864+i*100;y=255;d.ellipse((x-26,y-26,x+26,y+26),fill=yellow,outline=ink,width=2)
save(11,im,author[11],'two tens7 loose plus3')
im,d=base(1160,440,'Model 63 sebelum pemindahan');rect(d,(20,85,765,410));rect(d,(785,85,1140,410));tx(d,392,119,'Batang puluhan (10)',26);tx(d,962,119,'Kotak satuan (1)',24)
for i in range(6):
 x=65+i*110;rod(d,x,179,54,190)
 if i==5:line(d,[(x-8,172),(x+62,375)],red,5);line(d,[(x+62,172),(x-8,375)],red,5)
for i in range(3):
 x=825+i*95;d.rectangle((x,230,x+45,275),fill=yellow,outline=ink,width=2)
save(16,im,author[16],'six rods one crossed out and three units')
im,d=base(1160,350,'Mundur delapan satuan');x0=110;gap=117;y=210;line(d,[(70,y),(1090,y)],ink,4)
for i,n in enumerate(range(80,89)):
 x=x0+i*gap;line(d,[(x,y-16),(x,y+16)],ink,3);tx(d,x,253,n,31)
xend=x0+8*gap;line(d,[(xend,147),(x0,147)],red,5);d.polygon([(x0,147),(x0+21,135),(x0+21,159)],fill=red);tx(d,580,104,'8 langkah ke kiri',26);save(18,im,author[18],'88 minus8 equals80')
def bar(n,title,total,left,unit,desc):
 w=1160;im,d=base(w,385,title);x0=100;x1=1060;mid=x0+(x1-x0)*left/total
 line(d,[(x0,137),(x0,113),(x1,113),(x1,137)],ink,3);tx(d,580,82,f'Total: {total} {unit}',30)
 d.rectangle((x0,178,mid,290),fill='#cbe1ed',outline=ink,width=3);d.rectangle((mid,178,x1,290),fill='#fff4cc',outline=ink,width=3);tx(d,(x0+mid)/2,234,f'{left} {unit}',30);tx(d,(mid+x1)/2,234,'?',40);save(n,im,author[n],desc)
bar(32,'Bagian dari jumlah kartu',74,28,'kartu','whole74 one part28 other46')
im,d=base(1160,340,'Dua kelompok kartu');rect(d,(65,80,540,310),'#dceaf3');rect(d,(620,80,1095,310),'#fff3cc');tx(d,302,127,'Kelompok P',29);tx(d,302,219,'27',64);tx(d,857,127,'Kelompok Q',29);tx(d,857,219,'18',64);save(40,im,author[40],'27 plus18')
table(47,'Catatan jumlah kartu Santi',['Tahap','Jumlah atau perubahan'],[['Awal','45'],['Mendapat tambahan','+18'],['Diberikan kepada teman','−10'],['Jumlah akhir','?']],author[47],'45+18−10',widths=[2,2])
bar(53,'Panjang pita seluruhnya',95,47,'cm','whole95 cm left47 right48')
im,d=base(1160,470,'Jumlah baris dan kolom');cx=230;cy=125;sz=137
for j in range(2):
 for i in range(2):
  x=cx+i*sz;y=cy+j*sz;rect(d,(x,y,x+sz-5,y+sz-5),'#ffffff');tx(d,x+(sz-5)/2,y+(sz-5)/2,'17'if i==j==0 else '?',38)
tx(d,780,cy+sz/2,'Baris atas = 42',29);tx(d,780,cy+1.5*sz,'Baris bawah = 50',29);tx(d,cx+(sz-5)/2,427,'35',29);tx(d,cx+sz+(sz-5)/2,427,'?',32,red);tx(d,105,426,'Kolom:',23);save(81,im,author[81],'top42 bottom50 left35 top left17, right57')
cardsrow(87,'Enam kartu bilangan',[12,18,24,30,36,42],'remaining12 and36 sum48 difference24')
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'math2-02.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'114','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original operation cards, number lines, models, part-whole bars, and grid.', 'cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
