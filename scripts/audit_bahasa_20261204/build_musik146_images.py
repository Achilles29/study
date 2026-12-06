"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-146';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-musik/02-tempo-cepat-dan-lambat';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'musik2-02.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-musik2-tempo-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)
def foot(d,x,y,t,c):
 d.rounded_rectangle((x-28,y-55,x+28,y+55),radius=22,fill=c,outline=ink,width=3);text(d,x,y,t,27)
def table(title,heads,rows,xs=None,headz=26,z=29):
 if xs is None:xs=[int(1160*(i+.5)/len(heads))for i in range(len(heads))]
 im,d=base(180+len(rows)*91,title)
 for x,t in zip(xs,heads):text(d,x,105,t,headz)
 for i,row in enumerate(rows):
  y=147+i*91;card(d,(25,y,1135,y+81),blue)
  for x,t in zip(xs,row):text(d,x,y+40,str(t),z)
 return im,d



def timeline(title,rows,end,legend,markers=None):
 im,d=base(140+len(rows)*118+90,title);dx=890/(end or 1);left=190
 for i,(lab,coords)in enumerate(rows):
  y=145+i*118;text(d,85,y,lab,29);d.line((left,y,left+890,y),fill='#748d9c',width=3)
  for k in range(end+1):
   x=left+k*dx;d.line((x,y-9,x,y+9),fill='#748d9c',width=2);text(d,int(x),y+36,str(k),21)
  for k in coords:
   x=left+k*dx;rad=14 if not markers else markers[i];d.ellipse((x-rad,y-rad,x+rad,y+rad),fill=['#397c9c','#936117'][i%2],outline=ink,width=2)
 text(d,580,im.height-36,legend,25)
 return im,d
def bars(title,rows,legend):
 im,d=base(140+len(rows)*120+100,title);maxsum=max(sum(a)for _,a in rows);unit=880/maxsum;left=185
 for i,(lab,durations)in enumerate(rows):
  y=120+i*120;text(d,92,y+42,lab,29);x=left
  for j,v in enumerate(durations):
   w=unit*v;card(d,(x+2,y,x+w-2,y+85),blue if v==1 else warm)
   text(d,int(x+w/2),y+42,str(j+1),29);x+=w
  text(d,min(1100,x+30),y+42,'',20)
 text(d,580,im.height-45,legend,24)
 return im,d
im,d=bars('Dua versi dengan empat hitungan',[('A',[1]*4),('B',[2]*4)],'Lebar kotak = durasi hitungan pada skala yang sama')
save(4,im,'4 equal beats A1 and B2 lengths')
im,d=timeline('Dua kartu pengiring',[('P',[0,2,4]),('Q',[0,1,2,3,4])],4,'Titik = ketukan; angka = satuan waktu')
save(7,im,'P interval2 Q interval1')
im,d=bars('Panjang masing-masing satu hitungan',[('Q',[1]),('R',[3])],'Lebar satu kotak kecil = 1 satuan waktu')
# note width of R three times Q, draw small scale legend as text and labels within
d=ImageDraw.Draw(im)
save(15,im,'Q1 unit R3 units')
im,d=timeline('Bunyi keras dan pelan pada waktu yang sama',[('P',[0,1,2,3,4]),('Q',[0,1,2,3,4])],4,'Titik besar = keras; kecil = pelan; angka = detik',[22,10])
save(24,im,'same time intervals different marker size')
im,d=base(415,'Empat selang dalam satu iringan')
for i,v in enumerate([1,2,3,4]):
 x=22+285*i;card(d,(x,100,x+265,350),blue);text(d,x+132,145,'Selang '+str(i+1),26);text(d,x+132,240,str(v)+' satuan',31)
save(26,im,'intervals 1,2,3,4 grow')
im,d=base(465,'Acuan dan tepuk Nala')
for i,lab in enumerate(['Acuan','Nala']):
 y=140+i*145;text(d,96,y+40,lab,27)
 for j in range(6):
  x=180+j*154;card(d,(x,y,x+142,y+80),green if i==0 or j%2==1 else warm)
  text(d,x+71,y+40,'●'if i==0 or j%2==1 else '–',36)
  if i==0:text(d,x+71,105,str(j+1),26)
text(d,580,425,'● = bunyi; – = diam; setiap hitungan 1 detik',25)
save(33,im,'acuan every beat Nala2/4/6')
im,d=base(430,'Dua versi satu pola')
for i,(lab,t)in enumerate([('P','4 detik'),('Q','12 detik')]):
 x=45+575*i;card(d,(x,100,x+500,380),blue);text(d,x+250,155,lab,36);text(d,x+250,233,'4 hitungan',29);text(d,x+250,318,t,40)
save(35,im,'P4 sec Q12 sec each 4 beats')
im,d=table('Catatan dua peragaan',['Percobaan','Keras bunyi','Lama tiap hitungan'],[('1','Pelan','2 detik'),('2','Lebih keras','2 detik')],[135,570,940],25,26)
save(38,im,'dynamics change duration unchanged')
im,d=timeline('Empat waktu ketukan',[('Rekam',[0,1,3,4])],4,'Titik = ketukan dasar berturut-turut; angka = detik')
save(40,im,'0,1,3,4 intervals 1,2,1')
im,d=bars('Dua versi dengan tiga hitungan',[('P',[2]*3),('Q',[1]*3)],'Skala sama: kotak kecil = 1 satuan waktu')
save(50,im,'P each2 Q each1')
im,d=timeline('Bagian awal permainan dua pemain',[('A',[1,3,5,7]),('B',[0,3,6])],7,'Titik = ketukan; pola dilanjutkan sesudah gambar')
save(68,im,'A odd1-7; B 0/3/6; next together9')
im,d=bars('Urutan waktu hitungan pada dua susunan',[('P',[1]*4+[2]*4),('Q',[2]*4+[1]*4)],'Skala sama; kotak kecil 1 detik, kotak lebar 2 detik')
save(75,im,'P fast4 slow4, Q slow4 fast4')
im,d=timeline('Lima ketukan dan dua yang tersimpan',[('Asli',[1,3,5,7,9]),('Simpan',[3,7])],9,'Titik = ketukan yang tercatat; angka = detik')
save(86,im,'original 1/3/5/7/9, kept3/7')
im,d=base(455,'Dua putaran, total 16 detik')
for i,lab in enumerate(['Putaran 1','Putaran 2']):
 x=35+i*575;card(d,(x,100,x+530,375),blue);text(d,x+265,145,lab,32)
 for j in range(4):
  a=x+26+j*120;card(d,(a,195,a+110,310),'white');text(d,a+55,252,'?',40)
 text(d,x+265,348,'4 hitungan utuh',24)
text(d,580,420,'Putaran 2 lebih cepat; setiap putaran memakai tempo tetap',23)
save(100,im,'4 beats unknown per round, total16 second faster')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='146',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original music tempo diagrams; scales, regular pulse, volume, onset intervals and elapsed duration.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
