"""Original diagrams with explicit labels, reused only inside this package."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,textwrap
HERE=Path(__file__).resolve().parent;OUT=HERE/'images'
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def font(n=25,bold=False):return ImageFont.truetype(BOLD if bold else FONT,n)
def canvas(title,subtitle):
 im=Image.new('RGB',(1120,680),'#f4f7fb');d=ImageDraw.Draw(im)
 d.text((40,25),title,font=font(32,True),fill='#152b46');d.text((40,78),subtitle,font=font(22),fill='#33465c')
 return im,d
def box(d,xy,lines,fill='#ffffff',size=25):
 d.rounded_rectangle(xy,radius=14,fill=fill,outline='#365675',width=3)
 x0,y0,x1,y1=xy;h=size+12;y=y0+((y1-y0)-len(lines)*h)/2
 for line in lines:
  length=d.textlength(line,font=font(size));d.text(((x0+x1-length)/2,y),line,font=font(size),fill='#152b46');y+=h

def arrow(d,a,b,color='#245d91'):
 d.line([a,b],fill=color,width=6);angle=math.atan2(b[1]-a[1],b[0]-a[0]);end=[]
 for sign in[-1,1]:end.append((b[0]-20*math.cos(angle+sign*.5),b[1]-20*math.sin(angle+sign*.5)))
 d.polygon([b,*end],fill=color)
def save(im,name):OUT.mkdir(exist_ok=True);im.save(OUT/name)
def make():
 im,d=canvas('Hubungan pekerjaan kartu','A dan B boleh dimulai bersamaan; C memerlukan keduanya.')
 box(d,(80,160,430,300),['A: tulis isi','2 giliran'],'#d8edf9');box(d,(80,360,430,500),['B: gambar ikon','3 giliran'],'#e9e2f8')
 box(d,(700,260,1030,420),['C: rakit','1 giliran'],'#dcf1e3');arrow(d,(435,230),(695,300));arrow(d,(435,430),(695,380))
 d.text((70,565),'Hasil akhir giliran baru dipakai pada giliran berikutnya.',font=font(25),fill='#223e59');save(im,'hubungan-pekerjaan.png')
 im,d=canvas('Denah bidak','M = maju sesuai hadap; K = putar kanan di tempat.')
 x,y,s=330,160,125
 for r,l in enumerate('ABC'):
  d.text((280,y+r*s+45),l,font=font(28,True),fill='#243c55')
  for c in range(4):d.rectangle((x+c*s,y+r*s,x+(c+1)*s,y+(r+1)*s),fill='white',outline='#567189',width=2)
 for c in range(4):d.text((x+c*s+53,122),str(c+1),font=font(25,True),fill='#243c55')
 cx,cy=x+1.5*s,y+1.5*s;d.ellipse((cx-27,cy-27,cx+27,cy+27),fill='#284f81');arrow(d,(cx,cy-5),(cx,cy-48),'#dd8d21')
 d.text((55,220),'Utara',font=font(25,True),fill='#243c55');arrow(d,(100,340),(100,270))
 d.text((80,570),'Mulai B2, menghadap utara. Urutan: M–K–M–M–K–M.',font=font(25),fill='#243c55');save(im,'denah-bidak.png')
 im,d=canvas('Stok dan urutan permintaan','Setiap permintaan diproses penuh atau dicatat menunggu.')
 box(d,(70,180,380,350),['Stok awal','2 kartu'],'#dcf1e3');box(d,(640,155,1050,300),['P meminta 2 kartu'],'#d8edf9');box(d,(640,370,1050,515),['Q meminta 1 kartu'],'#e9e2f8')
 arrow(d,(385,260),(620,260));d.text((395,400),'Urutan dapat',font=font(25),fill='#243c55');d.text((395,440),'memengaruhi sisa.',font=font(25),fill='#243c55')
 d.text((65,580),'Stok diperiksa kembali pada setiap permintaan.',font=font(25),fill='#243c55');save(im,'stok-dan-permintaan.png')
 im,d=canvas('Letak blok mengubah hasil','Kedua program dimulai dari skor 9; blok berjalan berurutan.')
 box(d,(45,150,540,535),['P','atur skor 0','ulangi 3 kali [','    tambah skor 2',']'],'#d8edf9')
 box(d,(580,150,1075,535),['Q','ulangi 3 kali [','    atur skor 0','    tambah skor 2',']'],'#e9e2f8')
 d.text((70,580),'Perhatikan blok atur skor di luar atau di dalam pengulangan.',font=font(24),fill='#243c55');save(im,'letak-blok.png')
 im,d=canvas('Hasil pada kumpulan uji yang sama','10 foto terang + 2 foto redup. Isi sel: benar / jumlah uji.')
 for xy,lines,fill in [((60,160,380,270),['Model'],'#d8edf9'),((390,160,710,270),['Terang'],'#d8edf9'),((720,160,1040,270),['Redup'],'#d8edf9'),((60,280,380,390),['P'],'white'),((390,280,710,390),['9 / 10'],'white'),((720,280,1040,390),['0 / 2'],'white'),((60,400,380,510),['Q'],'white'),((390,400,710,510),['8 / 10'],'white'),((720,400,1040,510),['2 / 2'],'white')]:box(d,xy,lines,fill)
 d.text((65,580),'Jumlah keseluruhan perlu dibaca bersama rincian kelompok.',font=font(24),fill='#243c55');save(im,'rincian-uji.png')
 im,d=canvas('Dua contoh awal','Ciri warna dan bentuk harus dibaca terpisah.')
 box(d,(80,150,510,520),[],size=24);box(d,(610,150,1040,520),[],size=24)
 d.polygon([(295,200),(190,380),(400,380)],fill='#215aab',outline='#102e59',width=4)
 d.ellipse((715,200,935,410),fill='#cb3e41',outline='#792023',width=4)
 d.text((175,435),'Biru, segitiga: YA',font=font(25),fill='#243c55');d.text((666,435),'Merah, lingkaran: TIDAK',font=font(24),fill='#243c55')
 d.text((65,575),'Contoh terbatas belum memastikan hanya satu aturan yang cocok.',font=font(24),fill='#243c55');save(im,'dua-contoh.png')
 im,d=canvas('Bahan proyek dan cakupan penggunaan','Kredit pembuat dan izin penggunaan adalah dua hal yang diperiksa.')
 box(d,(65,150,1055,270),['M: musik dibuat Nia'],'#d8edf9');box(d,(65,295,1055,415),['G: gambar guru — izin hanya latihan kelas'],'#fff0d6');box(d,(65,440,1055,560),['T: petunjuk ditulis Budi'],'#dcf1e3')
 d.text((65,605),'Tujuan baru: proyek akan dibagikan di laman terbuka.',font=font(24),fill='#243c55');save(im,'bahan-dan-izin.png')
 im,d=canvas('Keadaan permainan','Ambil hanya diproses di Bermain; Mulai mengatur skor 0.')
 box(d,(50,210,330,370),['Menu'],'#d8edf9');box(d,(425,210,705,370),['Bermain'],'#dcf1e3');box(d,(800,210,1080,370),['Selesai'],'#e9e2f8')
 arrow(d,(335,280),(420,280));d.text((332,175),'Mulai',font=font(23),fill='#243c55');arrow(d,(710,280),(795,280));d.text((709,175),'Tamat',font=font(23),fill='#243c55')
 d.line([(940,375),(940,480),(190,480),(190,380)],fill='#245d91',width=6);arrow(d,(190,440),(190,380));d.text((500,495),'Ulang: kembali ke Menu',font=font(24),fill='#243c55')
 d.text((65,590),'Skor tidak bertambah saat Ulang. Baca syarat penerimaan masukan.',font=font(24),fill='#243c55');save(im,'keadaan-permainan.png')
FILES={1:(1,'hubungan-pekerjaan.png'),2:(2,'denah-bidak.png'),3:(1,'stok-dan-permintaan.png'),4:(1,'letak-blok.png'),5:(4,'rincian-uji.png'),6:(4,'dua-contoh.png'),7:(7,'bahan-dan-izin.png'),8:(1,'keadaan-permainan.png')}
def decorate(n,items):
 case,name=FILES[n];q=next(q for q in items if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case)
 q['prompt']+='\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/name)}
if __name__=='__main__':make()
