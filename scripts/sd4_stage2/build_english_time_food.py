import sys,math
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sd4_bank'))
from package import ROOT,casefile,export
OUT=Path('/tmp/sd4-stage2-diagrams');OUT.mkdir(exist_ok=True);F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
def clock(h,m):
 im=Image.new('RGB',(560,600),'#f2f7fb');d=ImageDraw.Draw(im);cx=cy=280;r=220;d.ellipse((cx-r,cy-r,cx+r,cy+r),fill='white',outline='#335f7d',width=5)
 for k in range(60):
  a=2*math.pi*k/60-math.pi/2;rr=r-12 if k%5 else r-22;d.line((cx+rr*math.cos(a),cy+rr*math.sin(a),cx+(r-4)*math.cos(a),cy+(r-4)*math.sin(a)),fill='#5b778a',width=3 if k%5 else 5)
 for k in range(1,13):
  a=2*math.pi*k/12-math.pi/2;d.text((cx+(r-52)*math.cos(a),cy+(r-52)*math.sin(a)),str(k),font=F(29),anchor='mm',fill='#173650')
 for a,length,width,col in [(2*math.pi*((h%12)+m/60)/12-math.pi/2,110,12,'#173650'),(2*math.pi*m/60-math.pi/2,165,8,'#247da0')]:d.line((cx,cy,cx+length*math.cos(a),cy+length*math.sin(a)),fill=col,width=width)
 d.ellipse((cx-10,cy-10,cx+10,cy+10),fill='#173650');d.text((280,550),'Learning clock — a.m./p.m. needs context',font=F(20),anchor='mm',fill='#466278');p=OUT/f'clock-{h:02d}{m:02d}.png';im.save(p);return p
items=casefile(ROOT/'scripts/sd4_stage2/english-02-time.txt')
for item in items:
 for token,h,m in [('[CLOCK0730]',7,30),('[CLOCK0415]',4,15),('[CLOCK0445]',4,45),('[CLOCK0340]',3,40)]:
  if token in item['prompt']:
   p=clock(h,m);item['prompt']=item['prompt'].replace(token,'[GAMBAR: '+p.name+']');item['new_images']={p.name:p}
export('bahasa-inggris',2,items,['100 butir baru dalam20konteks waktu, dialog/jadwal, jam berjarum, quarter past/to, urutan kejadian dan perubahan rencana.','Bahasa dasar Fase B dengan tantangan ketelitian konteks; model perjalanan dinyatakan rekaan, tidak menjadi jadwal layanan nyata.','Model jadwal menjelaskan waktu perpindahan, durasi dan apakah batas tepat diizinkan agar tidak menyisakan asumsi tersembunyi.'])
im=Image.new('RGB',(1100,430),'#f2f7fb');d=ImageDraw.Draw(im);d.text((30,25),'Food word cards',font=F(34),fill='#173650')
for i,(word,label)in enumerate([('RICE','staple food'),('TEMPEH','side dish'),('SPINACH','vegetable'),('PAPAYA','fruit')]):
 x=25+i*270;d.rounded_rectangle((x,110,x+250,330),radius=16,fill='white',outline='#819cb0',width=3);d.text((x+125,175),word,font=F(27),anchor='mm',fill='#235d88');d.text((x+125,250),label,font=F(24),anchor='mm',fill='#173650')
p=OUT/'food-word-cards.png';im.save(p);items=casefile(ROOT/'scripts/sd4_stage2/english-04-food.txt')
for item in items:
 if '[FOODCARDS]'in item['prompt']:item['prompt']=item['prompt'].replace('[FOODCARDS]','[GAMBAR: '+p.name+']');item['new_images']={p.name:p}
export('bahasa-inggris',4,items,['100 butir baru dalam20konteks makanan/minuman, permintaan sopan, kesukaan, daftar bahan, urutan, pembaruan pesanan, satuan hitungan serta some/every/only.','Bahan atau harga rekaan hanya data untuk pemahaman bahasa; tidak memberi resep medis atau menjamin keamanan makanan individu.','Kegiatan nyata memakai arahan orang tua/guru; soal tidak menugaskan anak menangani alat panas/tajam atau menilai alergi dari gambar.'])
