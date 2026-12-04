"""Original code-drawn musical diagrams; all information is also stated in text."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import textwrap
HERE=Path(__file__).resolve().parent;OUT=HERE/'images'
LINKS={1:(1,'unsur-versi.png'),2:(1,'notasi-delapan.png'),3:(1,'konteks-alat.png'),4:(3,'peralihan-tuts.png'),5:(1,'bentuk-aba.png'),6:(1,'peta-ansambel.png'),7:(2,'cakupan-rekaman.png'),8:(1,'sasaran-umpan-balik.png')}
INK='#18354b';BLUE='#28698e';font=lambda size:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',size)
def canvas(title,height=480):
 im=Image.new('RGB',(1200,height),'#f1f7fb');d=ImageDraw.Draw(im);d.text((28,20),title,font=font(29),fill=INK)
 d.text((28,height-32),'Ilustrasi Project Pintar — baca legenda dan konteks soal.',font=font(18),fill=INK);return im,d

def cards(n,title,entries):
 im,d=canvas(title);w=1144/len(entries)
 for i,(label,body)in enumerate(entries):
  x=28+i*w;d.rounded_rectangle((x,85,x+w-16,415),radius=14,fill='white',outline=BLUE,width=2)
  d.text((x+17,106),label,font=font(24),fill=BLUE)
  lines=textwrap.wrap(body,width=int((w-48)/12));assert len(lines)<=7,(n,lines)
  for j,line in enumerate(lines):d.text((x+17,154+31*j),line,font=font(22),fill=INK)
 im.save(OUT/LINKS[n][1])
def make():
 OUT.mkdir(exist_ok=True)
 cards(1,'Dua versi — melodi delapan ketukan sama',[('Versi P','Tempo tetap 80 ketukan/menit. Bunyi berangsur menguat.'),('Versi Q','Kuat bunyi tetap. Jarak antarketukan berangsur memendek.')])
 im,d=canvas('Kartu notasi — delapan posisi, satu ketukan per posisi')
 symbols=['1','.','2','0','3','2','1','.']
 for i,s in enumerate(symbols):
  x=28+i*143;d.rectangle((x,92,x+132,265),fill='white',outline=BLUE,width=2)
  d.text((x+66,122),str(i+1),font=font(23),anchor='mm',fill=BLUE);d.text((x+66,205),s,font=font(48),anchor='mm',fill=INK)
 d.line((594,85,594,280),fill=INK,width=5)
 for j,line in enumerate(['1=do, 2=re, 3=mi; semua nada dalam satu oktaf.', 'Angka: mulai nada. Titik: tahan nada sebelumnya. 0: diam.', 'Garis tebal: batas dua birama, masing-masing empat ketukan.']):d.text((32,300+40*j),line,font=font(23),fill=INK)
 im.save(OUT/LINKS[2][1])
 cards(3,'Keterangan dua contoh musik',[('Angklung','Alat bambu dalam bingkai; digoyangkan. Bagian pemain dikoordinasikan bersama.'),('Gamelan','Nama perangkat alat dan ansambel. Ragam praktik tidak disamakan dari satu contoh.')])
 cards(4,'Peralihan pianika — satu nada pada tiap ketukan',[('Rancangan','Ketukan 1: do. Ketukan 2: re saja. Ketukan 3: do.'),('Hasil pemain','Pada ketukan 2, tuts do dan re ditekan bersamaan.')])
 im,d=canvas('Bentuk karya — A kembali persis pada penutup')
 for i,(label,notes)in enumerate([('A','do - re - mi - do'),('B','sol - mi - re - do'),('A','do - re - mi - do')]):
  x=28+i*386;d.rounded_rectangle((x,115,x+368,345),radius=16,fill='white',outline=BLUE,width=3);d.text((x+184,175),label,font=font(44),anchor='mm',fill=BLUE);d.text((x+184,247),notes,font=font(24),anchor='mm',fill=INK);d.text((x+184,300),'4 ketukan',font=font(22),anchor='mm',fill=INK)
 d.text((32,382),'Satu nada satu ketukan; tidak ada tambahan jeda.',font=font(24),fill=INK);im.save(OUT/LINKS[5][1])
 im,d=canvas('Dua putaran pendahuluan — melodi masuk sesudahnya',height=540)
 d.text((25,98),'Ketukan',font=font(20),fill=INK)
 for i in range(9):d.text((205+i*108,110),str(i+1),font=font(24),anchor='mm',fill=INK)
 for row,(label,symbols)in enumerate([('Rebana R',['B','-','B','-','B','-','B','-','']),('Marakas M',['-','B','-','B','-','B','-','B','']),('Melodi',['-']*8+['Mulai'])]):
  y=155+row*88;d.text((25,y+20),label,font=font(22),fill=BLUE)
  for i,s in enumerate(symbols):
   x=157+i*108;d.rectangle((x,y,x+96,y+65),fill='white',outline=BLUE,width=2);d.text((x+48,y+33),s,font=font(22),anchor='mm',fill=INK)
 d.text((28,440),'B = bunyi; - = diam. Dua putaran masing-masing empat ketukan.',font=font(23),fill=INK)
 d.text((28,474),'Iringan sesudah pendahuluan tidak digambarkan pada bagan ini.',font=font(21),fill=INK);im.save(OUT/LINKS[6][1])
 cards(7,'Cakupan dan keterdengaran bukti',[('Berkas A','Seluruh delapan frasa. Vokal akhir tertutup iringan.'),('Berkas B','Hanya dua frasa akhir. Vokal pada potongan itu jelas.')])
 cards(8,'Dua sasaran — nilai tiap aspek secara terpisah',[('Rekaman P','Ketukan stabil: tercapai. Melodi terdengar: belum.'),('Rekaman Q','Ketukan stabil: belum. Melodi terdengar: tercapai.')])
def decorate(n,items):
 case,name=LINKS[n];q=next(it for it in items if'existing'not in it and it['difficulty']=='sulit'and it['source']['case']==case)
 q['prompt']+='\n[GAMBAR: '+name+']';q['new_images']={name:str(OUT/name)}
if __name__=='__main__':make()
