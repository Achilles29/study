"""Original pedagogic civic discussion cards; sources not changed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import io,json,hashlib
H=Path(__file__).resolve().parent;ROOT=H.parents[1];S=H/'stage-142';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
folder='docs/kurikulum/kelas-02-sd/bank-soal/pjok/06-kebugaran-dasar';out=ROOT/folder/'gambar'
out.mkdir(exist_ok=True)
ink='#263b4c';blue='#dceef5';green='#e5f1df';warm='#fff0d9';bg='#f0f5f6';font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(d,x,y,t,z=26,c=ink):
 d.multiline_text((x,y),t,font=ImageFont.truetype(font,z),fill=c,anchor='mm',align='center',spacing=7)
def base(h,title):
 im=Image.new('RGB',(1160,h),bg);d=ImageDraw.Draw(im);text(d,580,42,title,31);return im,d
def card(d,b,c):
 d.rounded_rectangle(b,radius=15,fill=c,outline='#90a9b9',width=3)
files={};cards={};ans={int(x.split('|')[0]):x.split('|')[3]for x in(H/'pjok2-06.txt').read_text().splitlines()}
def save(n,im,desc):
 name=f'revisi-pjok2-bugar-{n:03}.png';b=io.BytesIO();im.save(b,'PNG',optimize=True);data=b.getvalue();path=out/name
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


def options(title,rows,z=25):
 im,d=base(665,title)
 for i,(lab,body)in enumerate(rows):
  y=97+i*135;card(d,(25,y,1135,y+121),blue);text(d,88,y+60,lab,34);text(d,640,y+60,body,z)
 return im,d
im,d=table('Empat catatan pengamatan',['Kartu','Hal yang dicatat'],[('A','Waktu selesai'),('B','Posisi saat berhenti terkendali'),('C','Warna alat'),('D','Urutan giliran')],[140,660],26,28)
save(10,im,'B controlled ending')
im,d=base(525,'Tiga contoh kegiatan')
for i,(lab,body)in enumerate([('P','Mengirim dan\nmenerima bola lunak'),('Q','Menjaga posisi tubuh\ndengan terkendali'),('R','Gerak sesuai\nketukan')]):
 x=22+i*380;card(d,(x,105,x+360,440),blue);text(d,x+180,150,lab,34)
 if lab=='P':
  d.ellipse((x+140,208,x+220,288),fill='#79a9c1',outline=ink,width=3)
 elif lab=='Q':
  d.ellipse((x+162,191,x+198,227),fill='#d5a76c',outline=ink,width=2);d.line((x+180,227,x+180,270),fill=ink,width=9);d.line((x+125,240,x+235,240),fill=ink,width=8);d.line((x+180,270,x+151,304),fill=ink,width=8);d.line((x+180,270,x+209,304),fill=ink,width=8);d.line((x+115,314,x+245,314),fill='#307498',width=5)
 else:
  for j in range(3):d.ellipse((x+90+j*65,224,x+130+j*65,264),fill='#79a9c1',outline=ink,width=3)
 text(d,x+180,379,body,25)
save(17,im,'Q controlling posture; P soft ball; R rhythm')
im,d=options('Empat pilihan kegiatan',[('P','Gerak sesuai kemampuan, tetapi murid tidak diberi\nkesempatan menyampaikan kebutuhan.'),('Q','Guru memberi petunjuk, tetapi semua murid wajib\nmemilih bentuk gerak yang sama tanpa penyesuaian.'),('R','Gerak sesuai kemampuan dan arahan.\nMurid boleh menyampaikan kebutuhan jeda atau bantuan.'),('S','Murid dapat memilih gerak, tetapi tidak mendapat\npetunjuk atau pemeriksaan ruang.')],24)
save(30,im,'R includes needs, guidance, controlled movement')
im,d=base(420,'Pemeriksaan enam alat lunak')
for i in range(6):
 x=38+i*181;card(d,(x,100,x+166,350),green if i<3 else warm)
 d.ellipse((x+43,146,x+123,226),fill='#79a9c1',outline=ink,width=3);text(d,x+83,267,'Layak'if i<3 else 'Pisahkan',25);text(d,x+83,315,str(i+1),22)
save(34,im,'3 layak and 3 separated')
im,d=table('Catatan kegiatan yang terlihat',['Bagian','Yang tercatat'],[('Awal','Belum ada rekaman'),('Berikutnya','Permainan utama'),('Akhir','Gerak lebih ringan')],[175,705],26,27)
save(40,im,'preparation not recorded')
im,d=base(460,'Dua catatan kegiatan')
for i,(lab,body)in enumerate([('A','Berjalan bersama keluarga\nBerjalan bersama keluarga'),('B','Berjalan bersama keluarga\nGerak berirama\nPermainan bola lunak')]):
 x=32+i*575;card(d,(x,105,x+530,415),blue);text(d,x+265,153,lab,35);text(d,x+265,266,body,27)
save(51,im,'A one activity type, B three')
im,d=table('Pemeriksaan tiga area',['Area','Penanda awal/akhir','Ruang diperiksa'],[('P','Ada / ada','Sudah sesuai'),('Q','Ada / ada','Belum'),('R','Ada / ada','Sudah sesuai')],[95,520,940],26,27)
save(55,im,'Q area not checked')
im,d=table('Peralatan untuk tiap pos',['Pos','Penanda lunak','Simpai'],[('P',2,1),('Q',1,2),('Stok layak',5,4)],[160,580,990],26,27)
save(65,im,'P2/1 Q1/2 available5/4')
im,d=table('Empat catatan dari cuplikan',['Klip','Persiapan','Saat bergerak','Akhir'],[('P','Terlihat','Terlihat','Tidak terlihat'),('Q','Tidak terlihat','Terlihat','Terlihat'),('R','Terlihat','Terlihat','Terlihat'),('S','Terlihat','Tidak terlihat','Terlihat')],[90,390,690,1000],24,24)
save(68,im,'R all three stages')
im,d=base(440,'Tujuh catatan penilaian')
for i,(name,info,c)in enumerate([('Kendali sesuai','4 percobaan',green),('Kendali dan aturan sesuai','2 dari 4 itu',blue)]):
 y=100+i*148;card(d,(80,y,1080,y+130),c);text(d,580,y+37,name,31);text(d,580,y+90,info,35)
save(70,im,'4 control, 2 also rule')
im,d=options('Empat pasang pengamatan',[('P','Tanda visual berbeda, tetapi alat dan tempat juga berbeda.'),('Q','Peserta, tugas, alat dan ruang sebanding.\nSatu kondisi memakai tanda visual, satu tidak.'),('R','Tanda visual sama; peserta serta ruang berbeda.'),('S','Peserta sama, tetapi bentuk tugas dan tanda berubah.')],24)
save(75,im,'Q controls other factors')
im,d=base(365,'Enam bagian dari rekaman')
for i,k in enumerate('G????G'):
 x=40+i*180;card(d,(x,100,x+160,280),green if k=='G'else blue);text(d,x+80,136,str(i+1),26);text(d,x+80,219,k,48)
text(d,580,330,'G = gerak     J = jeda     ? = belum diketahui',25)
save(80,im,'ends 1/6 G; unknown middle')
im,d=base(370,'Delapan nomor catatan kendali')
for i,k in enumerate('×??????×'):
 x=22+i*142;card(d,(x,100,x+130,270),warm if k=='×'else blue);text(d,x+65,138,str(i+1),26);text(d,x+65,213,k,42)
text(d,580,327,'× = belum sesuai     ? = belum diketahui',25)
save(84,im,'endpoints not yet, middle unknown')
im,d=base(395,'Ringkasan sebelas bagian rekaman')
for i in range(5):
 x=35+i*220;lab='Gerak'if i%2==0 else 'Jeda';card(d,(x,105,x+210,320),green if i%2==0 else blue);text(d,x+105,151,lab,29);text(d,x+105,238,'? bagian'if i%2==0 else '1 bagian',28)
save(91,im,'3 equal unknown blocks 2 one-unit pauses total11; schematic no durations prescribed')
im,d=table('Rencana kegiatan dan kesiapan',['Kartu','Alat layak','Penyesuaian','Boleh menyampaikan\nkeluhan','Akses semua'],[('P','Ya','Ya','Belum','Ya'),('Q','Ya','Ya','Ya','Ya'),('R','Belum','Ya','Ya','Ya'),('S','Ya','Belum','Ya','Belum')],[80,280,510,770,1040],20,23)
save(94,im,'Q all criteria')
im,d=table('Pengamatan tiga aspek',['Klip','Memahami tugas','Alat sesuai','Akhir terkendali'],[('P','Ya','Ya','Belum terlihat'),('Q','Ya','Tidak','Ya'),('R','Ya','Ya','Ya'),('S','Belum diketahui','Ya','Ya')],[80,370,690,1000],22,24)
save(100,im,'R all criteria met')
(S/'MEDIA-SOURCE.json').write_text(json.dumps(dict(stage='142',folder=folder,files=files),ensure_ascii=False,indent=2)+'\n')
(S/'MEDIA-DESIGN.json').write_text(json.dumps(dict(original='Original PJOK fitness knowledge and observation diagrams; no exercise duration or weight goals.',cards=cards),ensure_ascii=False,indent=2)+'\n')
ns=list(cards)
for j in range(0,len(ns),4):
 sheet=Image.new('RGB',(1400,1000),'white');sd=ImageDraw.Draw(sheet)
 for i,n in enumerate(ns[j:j+4]):
  a=Image.open(out/cards[n]['file']);a.thumbnail((690,470));x=i%2*700;y=i//2*500;sheet.paste(a,(x+(700-a.width)//2,y+20));sd.text((x+10,y+3),n,fill='black')
 sheet.save(S/f'kontak-{j//4+1}.png')
print(len(cards))
