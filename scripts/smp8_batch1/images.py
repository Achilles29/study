from core import *
from PIL import Image,ImageDraw,ImageFont
import textwrap
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def figure(subject,n,q):
 im=Image.new('RGB',(1100,640),'#f6fafc');d=ImageDraw.Draw(im);f=ImageFont.truetype(FONT,24);small=ImageFont.truetype(FONT,19);title=ImageFont.truetype(FONT,30)
 d.rectangle((0,0,1100,78),fill='#183b56');d.text((28,22),('Matematika'if subject=='matematika'else'IPA')+f' kelas 8 · materi {n}',font=title,fill='white')
 c=q['certificate'];labels=[];cube=None
 if subject=='matematika':
  if n==1:labels=[('Basis',str(c['base'])),('Eksponen',str(c['exponent'])),('Yang ditelaah','Digit satuan; gunakan pola pengulangan.')]
  if n in[2,3]:labels=[('Fungsi / garis pertama',f"y = {c['f'][0]}x + {c['f'][1]}"),('Fungsi / garis kedua',f"y = {c['g'][0]}x + {c['g'][1]}"),('Aturan','Ikuti pertanyaan tentang kedua hubungan ini.')]
  if n==4:labels=[('Jumlah',f"x + y = {c['N']}"),('Anggaran',f"2x + 3y ≤ {c['budget']}"),('Domain','x dan y bilangan bulat tidak negatif.')]
  if n==5:cube=c['sides'];labels=[('Rusuk tegak lurus',' • '.join(map(str,cube))),('Yang dicari','Diagonal ruang, bukan diagonal satu bidang.')]
  if n==6:labels=[('Titik awal',str(tuple(c['point']))),('Langkah pertama','Cermin terhadap sumbu y'),('Langkah kedua','Translasi oleh vektor (3,1)')]
  if n==7:cube=c['sides'];labels=[('Ukuran balok',' • '.join(map(str,cube))),('Yang ditelaah','Luas seluruh permukaan; enam bidang.')]
  if n==8:labels=[('Kelompok A',f"{c['weights'][0]} data; rerata {c['values'][0]}"),('Kelompok B',f"{c['weights'][1]} data; rerata {c['values'][1]}"),('Yang dicari','Rerata seluruh data dengan bobot jumlah anggota.')]
 else:
  if n==1:cube=[c['side']]*3;labels=[('Model kubus',f"Panjang rusuk {c['side']} satuan"),('Yang ditelaah','Rasio luas permukaan dan volume; sel nyata tidak diasumsikan berbentuk kubus.')]
  if n==2:labels=[('Hasil cerna tersedia',f"{c['available']} unit"),('Melewati bagian penyerap',f"{c['absorbed']} unit"),('Yang dicari','Persentase terserap pada model.')]
  if n==3:labels=[('Volume per siklus',str(c['per_cycle'])+' mL'),('Frekuensi',str(c['frequency'])+' siklus/detik'),('Durasi',str(c['time'])+' detik')]
  if n==4:labels=[('Energi awal',str(c['initial'])+' J'),('Tahap pertama','Keluaran berguna 4/5 dari masukannya'),('Tahap kedua','Keluaran berguna 3/4 dari masukannya')]
  if n==5:cube=c['sides'];labels=[('Ukuran balok',' • '.join(map(str,cube))+' m'),('Berat',str(c['weight'])+' N'),('Pilihan','Bidang kontak dapat berbeda; cari tekanan terkecil.')]
  if n==6:labels=[('Hitungan getaran',str(c['count'])),('Waktu pengamatan',str(c['time'])+' s'),('Yang dicari','Periode: waktu untuk satu getaran.')]
  if n==7:labels=[('Molekul H₂O',str(c['water'])+' molekul'),('Molekul CO₂',str(c['carbon_dioxide'])+' molekul'),('Yang dicari','Jumlah atom O seluruhnya, bukan seluruh atom.')]
  if n==8:labels=[('Konsentrasi sama',str(c['concentration'])+' mg/L'),('Volume P',str(c['volumes'][0])+' L'),('Volume Q',str(c['volumes'][1])+' L')]
 d.text((28,100),'Data dan aturan tersedia pula pada teks soal.',font=f,fill='#183b56')
 for i,(label,value)in enumerate(labels):
  x=28+i*355;y=158
  d.rounded_rectangle((x,y,x+330,y+180),radius=15,fill='#e1eef9',outline='#55758c',width=2);d.text((x+14,y+16),label,font=small,fill='#183b56')
  for j,line in enumerate(textwrap.wrap(value,25)):d.text((x+14,y+56+j*27),line,font=f,fill='#183b56')
 if cube:
  # Schematic parallel edges; the written dimensions govern the question.
  pts=[(390,435),(630,435),(630,555),(390,555),(450,385),(690,385),(690,505),(450,505)]
  for u,v in [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]:d.line((pts[u],pts[v]),fill='#365c78',width=3)
  d.text((480,555),str(cube[0]),font=f,fill='#183b56');d.text((695,430),str(cube[1]),font=f,fill='#183b56');d.text((365,455),str(cube[2]),font=f,fill='#183b56')
 else:
  for i in range(len(labels)-1):
   x=180+i*355;d.line((x,420,x+355,420),fill='#6a8a9e',width=4);d.polygon([(x+340,410),(x+355,420),(x+340,430)],fill='#6a8a9e')
  d.text((350,470),'Gabungkan informasi sesuai syarat soal.',font=f,fill='#183b56')
 d.text((28,603),'Project Pintar · skema ilustratif, bukan gambar berskala.',font=small,fill='#3e5e73')
 out=HERE/'images'/f'{subject}-{n:02}.png';out.parent.mkdir(exist_ok=True);im.save(out);return out
SELECT={'matematika':{1:'digit-satuan',2:'komposisi-tidak-komutatif',3:'titik-potong-dua',4:'kisi-bilangan-bulat',5:'diagonal-ruang',6:'urutan-cermin-translasi',7:'permukaan-balok',8:'rerata-berbobot'},'ipa':{1:'luas-volume-model',2:'efisiensi-model-serapan',3:'debit-model',4:'dua-tahap-energi',5:'orientasi-balok',6:'frekuensi-periode',7:'jumlah-atom-model',8:'beban-zat-total'}}
def decorate(s,n,items):
 target=next(q for q in items if'existing'not in q and q['source']['design']==SELECT[s][n]);src=figure(s,n,target);name=f'smp8-tahap1-{s}-{n:02}.png';target['new_images']={name:str(src)};target['prompt']+='\n\n[GAMBAR: '+name+']'
