"""Original labelled diagrams for grade-5 social reasoning."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math
HERE=Path(__file__).resolve().parent;OUT=HERE/'images'
def ft(n=25,b=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold'if b else'')+'.ttf',n)
def canvas(title,subtitle):
 im=Image.new('RGB',(1120,680),'#f4f7fb');d=ImageDraw.Draw(im);d.text((35,25),title,font=ft(31,True),fill='#15334e');d.text((35,80),subtitle,font=ft(22),fill='#304b64');return im,d
def box(d,xy,lines,fill='white',size=25):
 d.rounded_rectangle(xy,14,fill=fill,outline='#42647f',width=3);x0,y0,x1,y1=xy;h=size+12;y=y0+((y1-y0)-len(lines)*h)/2
 for line in lines:
  w=d.textlength(line,font=ft(size));d.text(((x0+x1-w)/2,y),line,font=ft(size),fill='#15334e');y+=h
def arrow(d,a,b,color='#24618b'):
 d.line([a,b],fill=color,width=6);t=math.atan2(b[1]-a[1],b[0]-a[0]);pts=[b]+[(b[0]-20*math.cos(t+s*.5),b[1]-20*math.sin(t+s*.5))for s in[-1,1]];d.polygon(pts,fill=color)
def save(im,name):OUT.mkdir(exist_ok=True);im.save(OUT/name)
def make():
 im,d=canvas('Bagan letak relatif empat pulau','Sederhana dan tidak berskala; bukan peta navigasi atau gambaran batas wilayah.')
 box(d,(65,170,315,295),['Sumatra'],'#ddf1e4',28)
 box(d,(335,435,610,555),['Jawa'],'#ddf1e4',29)
 box(d,(440,160,740,290),['Kalimantan'],'#ddf1e4',28)
 box(d,(835,210,1080,340),['Sulawesi'],'#ddf1e4',28)
 d.text((450,345),'Laut Jawa',font=ft(28),fill='#24618b');arrow(d,(110,565),(110,405));d.text((90,365),'U',font=ft(28,True),fill='#15334e')
 d.text((330,620),'Arah utara ke atas; letak dinyatakan secara umum.',font=ft(23),fill='#304b64');save(im,'letak-relatif-pulau.png')
 im,d=canvas('Dua desa pesisir pada kasus rekaan','Sama-sama dekat laut; sarana dan kegiatan yang dicatat berbeda.')
 box(d,(65,175,515,555),['Desa P','Penyimpanan dingin','Pengolahan ikan'],'#deecfa',29)
 box(d,(605,175,1055,555),['Desa Q','Jalur kunjungan','Pemandu wisata'],'#ddf1e4',29)
 d.text((75,610),'Tidak menyatakan semua warga mempunyai pekerjaan yang sama.',font=ft(24),fill='#304b64');save(im,'dua-desa-pesisir.png')
 im,d=canvas('Penampang situs rekaan untuk latihan','Bagian ini dinyatakan terbentuk berurutan dan tidak terganggu.')
 for y,label,text,fill in[(170,'A: paling atas','Benda masa kini','#deecfa'),(305,'B: di tengah','Pecahan gerabah','#eee0bf'),(440,'C: paling bawah','Alat batu','#d3c2a8')]:
  d.rectangle((90,y,1030,y+120),fill=fill,outline='#6b645b',width=3);d.text((125,y+20),label,font=ft(27,True),fill='#15334e');d.text((600,y+45),text,font=ft(27),fill='#15334e')
 d.text((75,605),'Urutan lapisan tidak langsung memberi angka tahun pembuatan.',font=ft(24),fill='#304b64');save(im,'lapisan-situs.png')
 im,d=canvas('Tiga peristiwa pada garis waktu Indonesia','Posisi mengikuti tahun; panel memilih tiga peristiwa, bukan seluruh sejarah.')
 y=385;d.line((85,y,1040,y),fill='#42647f',width=5)
 for year,name,date,ly in[(1908,'Budi Utomo','20 Mei 1908',190),(1928,'Sumpah Pemuda','28 Oktober 1928',440),(1945,'Proklamasi','17 Agustus 1945',190)]:
  x=120+(year-1900)*18;d.ellipse((x-10,y-10,x+10,y+10),fill='#24618b');d.line((x,y,x,ly+100 if ly<y else ly),fill='#42647f',width=3)
  box(d,(x-130,ly,x+130,ly+100),[name,date],'#deecfa',22)
 d.text((75,605),'Urutan waktu membantu kajian; sebab memerlukan bukti proses.',font=ft(24),fill='#304b64');save(im,'tiga-peristiwa.png')
 im,d=canvas('Orang dan peristiwa perpindahan','Kode A/B tetap menunjuk orang yang sama pada setiap tahap.')
 for yy,name,places in[(240,'A',['P','Q','P']),(465,'B',['P','Q'])]:
  d.text((55,yy-20),name,font=ft(33,True),fill='#15334e')
  for i,place in enumerate(places):
   x=180+i*310;box(d,(x,yy-55,x+200,yy+55),[place],'#ddf1e4'if name=='A'else'#deecfa',30)
   if i:arrow(d,(x-100,yy),(x-10,yy))
 d.text((75,610),'Setiap panah = satu peristiwa; identitas orang tidak bertambah.',font=ft(24),fill='#304b64');save(im,'orang-dan-perpindahan.png')
 im,d=canvas('Harga pada rantai satu batch produk','Angka dalam ribu rupiah; biaya lain bukan harga beli bahan/barang.')
 box(d,(35,185,335,510),['Petani','Jual: 60','Biaya: belum diketahui'],'#ddf1e4',23)
 box(d,(410,185,710,510),['Pengolah','Beli: 60','Jual: 120','Biaya lain: 40'],'#deecfa',25)
 box(d,(785,185,1085,510),['Pedagang','Beli: 120','Jual: 180','Biaya lain: 50'],'#eee6fa',25)
 arrow(d,(340,345),(400,345));arrow(d,(715,345),(775,345))
 d.text((75,600),'Penerimaan, selisih harga, dan hasil setelah biaya dibedakan.',font=ft(24),fill='#304b64');save(im,'rantai-batch.png')
 im,d=canvas('Dua paket label pada model pembelian','Dijual utuh, mutu sama, tidak ada biaya tambahan.')
 box(d,(65,175,515,545),['Paket A','8 label','Harga: 12 ribu'],'#deecfa',34)
 box(d,(605,175,1055,545),['Paket B','6 label','Harga: 10 ribu'],'#ddf1e4',34)
 d.text((75,610),'Pilihan mengikuti jumlah yang dibutuhkan dan total pembayaran.',font=ft(24),fill='#304b64');save(im,'dua-paket-label.png')
 im,d=canvas('Cakupan pencatatan sampah berubah','Kedua catatan untuk satu minggu dengan cara timbang setara.')
 box(d,(65,175,515,545),['Sebelum','20 rumah tangga','40 kg tercatat'],'#deecfa',31)
 box(d,(605,175,1055,545),['Sesudah','10 rumah tangga','30 kg tercatat'],'#eee6fa',31)
 d.text((75,610),'Rumah tangga lain belum dicatat pada pengamatan sesudah.',font=ft(24),fill='#304b64');save(im,'cakupan-sampah.png')
FILES={1:(1,'letak-relatif-pulau.png'),2:(1,'dua-desa-pesisir.png'),3:(1,'lapisan-situs.png'),4:(1,'tiga-peristiwa.png'),5:(8,'orang-dan-perpindahan.png'),6:(1,'rantai-batch.png'),7:(3,'dua-paket-label.png'),8:(1,'cakupan-sampah.png')}
def decorate(n,items):
 case,name=FILES[n];q=next(q for q in items if'existing'not in q and q['difficulty']=='sulit'and q['source']['case']==case)
 q['prompt']+='\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/name)}
if __name__=='__main__':make()
