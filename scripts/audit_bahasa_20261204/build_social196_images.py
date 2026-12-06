"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-196';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/pengayaan-sosial-olimpiade-ips/04-peta-sederhana-dan-simbol';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'social2-04.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-sosial2-peta-{n:03}'+'.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
 if path.exists():assert path.read_bytes()==data
 else:path.write_bytes(data)
 files[name]=hashlib.sha256(data).hexdigest();cards[str(n)]=dict(file=name,answer=ans[n],description=desc)




import math
pal={'blue':'#5594bc','green':'#6ca777','purple':'#a991ca','red':'#c85b62','gold':'#e6b65d'}
def icon(d,x,y,k,col='blue',r=38):
 c=pal[col]
 if k=='square':d.rectangle((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
 elif k=='circle':d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=3)
 elif k=='triangle':d.polygon([(x,y-r),(x-r,y+r),(x+r,y+r)],fill=c,outline=ink,width=3)
 elif k=='star':
  pts=[(x+math.cos(-math.pi/2+i*math.pi/5)*(r if i%2==0 else r*.43),y+math.sin(-math.pi/2+i*math.pi/5)*(r if i%2==0 else r*.43))for i in range(10)]
  d.polygon(pts,fill=c,outline=ink,width=3)
 elif k=='diamond':d.polygon([(x,y-r),(x-r,y),(x,y+r),(x+r,y)],fill=c,outline=ink,width=3)
def legend(title,rows):
 im,d=base(135+len(rows)*110,title)
 for i,(lab,k,c,meaning) in enumerate(rows):
  y=90+i*110;card(d,(35,y,1125,y+94),'white')
  text(d,115,y+47,lab,25);icon(d,330,y+47,k,c,31);text(d,760,y+47,meaning,27)
 return im
def symbol_cards(title,rows):
 im,d=base(430,title);w=1060/len(rows)
 for i,(lab,k,c,cap)in enumerate(rows):
  x=int(50+(i+.5)*w);card(d,(int(x-w/2+6),92,int(x+w/2-6),390),'white')
  text(d,x,132,lab,26);icon(d,x,230,k,c,52);text(d,x,345,cap,23)
 return im
def table(title,headers,rows):
 im,d=base(175+len(rows)*100,title);xs=[int(1160*(i+.5)/len(headers))for i in range(len(headers))]
 for x,h in zip(xs,headers):text(d,x,108,h,23)
 for i,row in enumerate(rows):
  y=145+i*100;card(d,(25,y,1135,y+85),blue)
  for x,t in zip(xs,row):text(d,x,y+43,str(t),25)
 return im
def compass(title,missing=False):
 im,d=base(550,title);cx=580;cy=300
 for x,y,t in [(cx,126,'U'),(cx,474,'S'),(406,cy,'?'if missing else 'B'),(754,cy,'?'if missing else 'T')]:
  card(d,(x-46,y-35,x+46,y+35),'white');text(d,x,y,t,29)
 d.line((cx,cy-119,cx,cy+119),fill=ink,width=4);d.line((cx-119,cy,cx+119,cy),fill=ink,width=4)
 d.polygon([(cx,cy-132),(cx-13,cy-104),(cx+13,cy-104)],fill=ink)
 return im
def symbol_strip(title,seqrows,legend_text=None):
 im,d=base(170+len(seqrows)*130+(55 if legend_text else 0),title)
 if legend_text:text(d,580,90,legend_text,22)
 for i,(lab,seq)in enumerate(seqrows):
  y=110+i*130+(30 if legend_text else 0);card(d,(35,y,1125,y+115),'white');text(d,125,y+56,lab,27)
  for j,(k,c)in enumerate(seq):icon(d,250+j*132,y+56,k,c,32)
 return im
save(5,legend('Contoh legenda peta',[('A','square','blue','Sekolah'),('B','circle','purple','Rumah'),('C','star','green','Taman')]),'Blue square school.')
save(9,legend('Kunci tiga simbol',[('P','star','green','Taman'),('Q','diamond','red','Kantor pos'),('R','triangle','gold','Perpustakaan')]),'Green star garden.')
save(15,legend('Arti simbol pada kartu',[('P','square','blue','Sekolah'),('Q','circle','purple','Rumah'),('R','star','green','?')]),'R meaning missing.')
save(19,compass('Empat arah mata angin'),'T to right = Timur (East).')
save(25,symbol_cards('Tiga contoh simbol rumah dan tempat',[('A','triangle','gold','Perpustakaan'),('B','star','green','Taman'),('C','circle','purple','Rumah')]),'C purple circle home.')
save(31,legend('Dua simbol dan maknanya',[('A','square','blue','Sekolah'),('B','triangle','gold','Perpustakaan')]),'Shape names explicitly mapped.')
save(34,table('Kelengkapan tiga lembar peta',['Lembar','Judul','Legenda'],[['P','Ada','Ada'],['Q','Ada','Belum ada'],['R','Belum ada','Ada']]),'P both title and legend.')
save(36,symbol_strip('Empat tanda pada kartu',[('A/B',[('star','green'),('star','green')]),('C/D',[('triangle','gold'),('triangle','gold')])],'Bintang = taman • Segitiga = perpustakaan'),'A/B stars same meaning, C/D triangles same; A/C different.')
save(41,symbol_strip('Dua baris simbol',[('1',[('triangle','gold'),('square','blue'),('triangle','gold'),('circle','purple')]),('2',[('star','green'),('triangle','gold'),('circle','purple')])]),'Three triangles across both rows.')
im,d=base(545,'Tiga contoh legenda')
for i,(lab,items)in enumerate([('P',[('square','blue','Sekolah'),('square','blue','Rumah'),('star','green','Taman')]),('Q',[('square','blue','Sekolah'),('circle','purple','Rumah'),('star','green','Taman')]),('R',[('square','blue','Sekolah'),('circle','purple','?'),('star','green','Taman')])]):
 y=95+i*142;card(d,(35,y,1125,y+132),'white');text(d,115,y+64,lab,28)
 for j,(k,c,m)in enumerate(items):
  x=325+j*330;icon(d,x,y+40,k,c,25);text(d,x,y+100,m,23)
save(45,im,'P duplicate shapes, Q distinct with all meanings, R missing one meaning.')
save(49,table('Legenda asli dan salinan',['Bentuk','Asli','Salinan'],[['Persegi','Sekolah','Rumah'],['Lingkaran','Rumah','Rumah'],['Bintang','Taman','Taman']]),'Square meaning only mismatch.')
save(53,compass('Huruf yang hilang pada kompas',True),'U top, S bottom; B left, T right.')
im,d=base(465,'Empat bentuk pada lembar')
for i,(k,c)in enumerate([('square','blue'),('triangle','gold'),('star','green'),('circle','purple')]):
 x=350+(i%2)*460;y=110+(i//2)*160;card(d,(x-190,y,x+190,y+145),'white');icon(d,x,y+72,k,c,45)
save(57,im,'Square triangle top; star circle bottom.')
save(61,table('Dua legenda rekaan',['Bentuk','Legenda P','Legenda Q'],[['Bintang','Taman','Taman'],['Persegi','Sekolah','Rumah'],['Lingkaran','Rumah','Sekolah']]),'Only star garden unchanged.')
save(62,symbol_strip('Deret simbol pada kartu latihan',[('A',[('square','blue'),('triangle','gold'),('star','green'),('square','blue')]),('B',[('triangle','gold'),('square','blue'),('star','green')])],'Persegi = sekolah • Segitiga = perpustakaan • Bintang = taman'),'Three school squares and two library triangles.')
save(64,table('Kelengkapan tiga legenda',['Kartu','Simbol 1','Simbol 2'],[['P','Rumah','Sekolah'],['Q','Perpustakaan','?'],['R','Sekolah','?']]),'Filling R garden leaves Q incomplete.')
save(73,table('Unsur pada lembar peta',['Lembar','Judul','Legenda','Panah utara'],[['P','Ada','Tidak ada','Ada'],['Q','Ada','Ada','Ada'],['R','Tidak ada','Ada','Ada'],['S','Ada','Ada','Tidak ada']]),'Only Q has all three.')
save(79,table('Perubahan legenda taman',['Arti','Legenda lama','Salinan baru'],[['Taman','Bintang','Bintang'],['Rumah','Lingkaran','Lingkaran'],['Sekolah','Persegi','Persegi']]),'Prompt says garden should become triangle; new copy still star.')
save(82,symbol_cards('Empat kartu simbol',[('A','square','red','Merah'),('B','triangle','red','Merah'),('C','triangle','green','Hijau'),('D','circle','green','Hijau')]),'C only nonred triangle; color labels aid accessibility.')
save(85,legend('Keterangan pada contoh keempat',[('A','triangle','gold','Sekolah'),('B','star','green','Taman'),('C','circle','purple','Rumah')]),'Fourth legend triangular school counterexample.')
save(95,table('Jumlah dua jenis simbol',['Kelompok','Lingkaran','Persegi'],[['P','3','4'],['Q','2','5'],['R','4','2'],['S','1','6']]),'Only R total six not seven.')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='196',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(stage='196',cards=cards),ensure_ascii=False,indent=2)+'\n')
