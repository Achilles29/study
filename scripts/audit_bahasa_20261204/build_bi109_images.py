"""Original SD2 spelling cards and evidence comparisons."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,io,hashlib,json
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-109';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/05-menulis-kalimat-dengan-ejaan-awal';out=ROOT/folder/'gambar';out.mkdir(exist_ok=True)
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
files={};cards={};author={int(x.split('|')[0]):x.split('|')[3]for x in(H/'bi2-05.txt').read_text().splitlines()}
def save(n,im,ans,desc):
 assert ans==author[n],(n,ans,author[n]);fn=f'revisi-bindo-ejaan-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();p=out/fn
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

def card(n,title,txt,desc,w=1120,z=40):
 im,d=base(w,285,title);rect(d,(45,90,w-45,255));tx(d,w/2,172,txt,z);save(n,im,author[n],desc)
def rowcards(n,title,txt,desc):
 w=1160;im,d=base(w,290,title);gap=(w-60)/len(txt)
 for i,t in enumerate(txt):
  x=30+i*gap;rect(d,(x,92,x+gap-14,250));tx(d,x+(gap-14)/2,171,t,34)
 save(n,im,author[n],desc)
card(1,'Kartu cerita','_ani membaca buku.','missing R capital')
# original stylized fish used as supporting drawing, not decorative text answer.
im,d=base(1120,400,'Keterangan gambar');rect(d,(45,85,1075,370))
cx=560;cy=182;d.ellipse((cx-95,cy-54,cx+95,cy+54),fill=blue,outline=ink,width=3);d.polygon([(cx-85,cy),(cx-160,cy-58),(cx-160,cy+58)],fill=green,outline=ink);d.ellipse((cx+46,cy-20,cx+62,cy-4),fill=ink)
tx(d,560,312,'Kucingku tidur di kursi',35)
# #4 explicitly kucing, use original simple cat instead of fish.
d.rectangle((300,100,820,260),fill=pale);d.rounded_rectangle((440,208,670,246),radius=12,fill='#d5b18a',outline=ink,width=3);d.ellipse((475,160,625,215),fill='#ecb87e',outline=ink,width=3);d.ellipse((600,145,660,205),fill='#ecb87e',outline=ink,width=3);d.polygon([(606,157),(610,130),(630,149)],fill='#ecb87e',outline=ink);d.polygon([(636,149),(652,130),(657,157)],fill='#ecb87e',outline=ink);line(d,[(620,177),(631,177)],ink,3);line(d,[(641,177),(650,177)],ink,3)
save(4,im,author[4],'cat caption lacks period')
card(8,'Draf kalimat dua nama','sari menyapa danu.','Sari and Danu names need capitals')
card(12,'Draf kartu pesan','Baca ceritaitu.','missing space')
table(14,'Daftar tokoh dan draf',['Sumber nama','Draf kalimat'],[['Riko','Aku bertemu riko.']],author[14],'Riko vs riko',widths=[1,2])
card(17,'Kartu nama tokoh','_ita','missing L capital')
rowcards(19,'Pilihan keping kata',['cerita?','Cerita','cerita,','cerita.'],'final word requires period')
card(23,'Kartu pertanyaan','Buku ini milik siapa','question mark missing')
im,d=base(1120,340,'Ilustrasi untuk keterangan gambar');rect(d,(45,80,1075,310),'#e5f3fb');cx=560;cy=195;d.ellipse((cx-100,cy-58,cx+100,cy+58),fill=blue,outline=ink,width=3);d.polygon([(cx-90,cy),(cx-180,cy-62),(cx-180,cy+62)],fill=green,outline=ink);d.ellipse((cx+51,cy-21,cx+69,cy-3),fill=ink);tx(d,910,152,'○',33,blue);tx(d,950,120,'○',22,blue);save(26,im,author[26],'original fish swimming illustration')
rowcards(30,'Keping kata acak',['puisi','Awan','membaca'],'three words scrambled')
im,d=base(1160,290,'Draf dua bagian ditandai');rect(d,(45,95,1115,250));tx(d,580,168,'rani melihat pelangi?',38);f=ImageFont.truetype(font,38);start=580-f.getlength('rani melihat pelangi?')/2;line(d,[(start,201),(start+f.getlength('rani'),201)],red,4);end=start+f.getlength('rani melihat pelangi?');line(d,[(end-f.getlength('?'),201),(end,201)],red,4);save(31,im,author[31],'underlined rani and question mark')
table(37,'Nama tokoh dan draf pertanyaan',['Sumber nama','Draf pertanyaan'],[['Adit','apakah adit sudah sampai.']],author[37],'three corrections',widths=[1,3])
table(38,'Empat catatan',['Nomor','Kalimat'],[[1,'Rudi duduk di kelas.'],[2,'sinta membaca cerita.'],[3,'Ibu membaca buku.'],[4,'Hari ini Senin.']],author[38],'only row2 name wrong',widths=[1,4])
card(48,'Draf kartu kegiatan','Kami belajardi kelas.','missing space after belajar')
table(53,'Nama tokoh dan draf oleh teman',['Sumber nama','Draf kalimat'],[['Damar','Damar Menggambar bunga.']],author[53],'capital on Menggambar wrong',widths=[1,3])
table(61,'Sumber dan dua hasil suntingan',['Kartu','Tulisan'],[['Awal','rina pergi ke bogor pada hari senin.'],['P','Rina pergi ke Bogor pada hari senin.'],['Q','Rina pergi ke bogor pada hari Senin.']],author[61],'P senin incorrect Q bogor incorrect',widths=[1,5])
table(72,'Dua draf catatan',['Draf','Tulisan'],[['P','Kami membaca pada Hari Selasa.'],['Q','Kami membaca pada hari selasa.']],author[72],'P Hari incorrect Q selasa incorrect',widths=[1,5])
table(73,'Draf dialog',['Tokoh','Ucapan'],[['Rina','Kapan Sita datang'],['Bimo','Sita datang pagi ini']],author[73],'question then statement lack endings',widths=[1,4])
card(81,'Catatan awal','Kartu di bawa kehalaman.','di bawa and kehalaman errors')
table(83,'Sumber dan salinan',['Jenis','Tulisan'],[['Sumber','Lala bercerita tentang Surabaya.'],['Salinan','Lala bercerita tentang surabaya.']],author[83],'Surabaya case differs only',widths=[1,4])
table(93,'Dua draf pernyataan',['Draf','Tulisan'],[['P','rini membaca dikelas.'],['Q','Rini Membaca di kelas?']],author[93],'P capitalization+space Q capitalization+punctuation',widths=[1,4])
assert set(map(int,cards))=={int(x.split('|')[0])for x in(H/'bi2-05.txt').read_text().splitlines()if '[GAMBAR:1]'in x}
(S/'MEDIA-SOURCE.json').write_text(json.dumps({'stage':'109','folder':folder,'files':files},ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps({'original':'Original editorial cards, letter slots, text comparisons, and one fish illustration.', 'cards':cards},ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1040),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,485));x=i%2*700;y=i//2*520;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
