"""Code-drawn data diagrams. Figures give model inputs, never the answer."""
from PIL import Image,ImageDraw,ImageFont
from core import *
import textwrap
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def render(s,n,q):
 p=HERE/'images'/f'{s}-{n:02}.png';p.parent.mkdir(exist_ok=True)
 im=Image.new('RGB',(1100,660),'#f7fafc');d=ImageDraw.Draw(im);f=ImageFont.truetype(FONT,23);small=ImageFont.truetype(FONT,18);title=ImageFont.truetype(FONT,29)
 d.rectangle((0,0,1100,80),fill='#183b56');d.text((28,22),s.replace('-',' ').title()+f' · materi {n}',font=title,fill='white')
 d.text((28,100),'Skema data latihan · baca aturan lengkap pada soal',font=f,fill='#183b56')
 c=q.get('certificate')or{};kind=c.get('kind','');inputs={k:v for k,v in c.items()if k not in ['kind','value','answer']}
 # The selected certificate records only givens and an expected value; exclude the expected value.
 labels=list(inputs.items())[:6]
 for i,(key,value)in enumerate(labels):
  x=28+(i%3)*360;y=155+(i//3)*200
  d.rounded_rectangle((x,y,x+335,y+175),radius=16,fill='#e4eef9',outline='#476881',width=2)
  label={'stocks':'Persediaan','requirements':'Kebutuhan per paket','width':'Lebar bidang','part':'Lebar bagian','gap':'Sela','durations':'Durasi tahap','edges':'Hubungan urutan','both':'Memenuhi keduanya','sets':'Cakupan paket','costs':'Biaya','count':'Jumlah','final':'Nilai akhir','fractions':'Bagian yang digunakan','exterior':'Sudut luar','ratio':'Perbandingan','n':'Banyak unsur','r':'Merah','b':'Biru / parameter b','start':'Nilai awal','threshold':'Batas','increment':'Penambahan','second_threshold':'Batas kedua','multiplier':'Pengali','records':'Catatan syarat','steps':'Langkah','initial':'Nilai awal','mass':'Massa','sources':'Sumber tersedia','per':'Kebutuhan per unit','temperatures':'Suhu awal','distances':'Jarak tiap tahap','times':'Waktu tiap tahap','mm':'Hujan (mm)','area':'Luas','factors':'Faktor jumlah','capacities':'Kapasitas','nodes':'Daftar tugas','births':'Kelahiran','deaths':'Kematian','incoming':'Pendatang','outgoing':'Pindah keluar','items':'Biaya / manfaat','budget':'Anggaran','known':'Nilai diketahui','missing':'Data belum tersedia','values':'Nilai tiap kelompok','weights':'Banyak anggota','support':'Jumlah mendukung','total':'Jumlah seluruhnya'}.get(key,key)
  overrides={'intersection_min':{'N':'Total sampel','A':'Memiliki ciri X','B':'Memiliki ciri Y'},'union_complement':{'N':'Total sampel','A':'Lulus kriteria P','B':'Lulus kriteria Q'},'series':{'a':'Pengali posisi','b':'Tambahan setiap suku','count':'Banyak suku'},'divisibility_union':{'N':'Batas nomor','a':'Pembagi pertama','b':'Pembagi kedua'},'two_red_no_replace':{'r':'Bola merah','b':'Bola biru'},'filter_count':{'N':'Batas nomor','a':'Habis dibagi','b':'Tidak habis dibagi'}}
  label=overrides.get(kind,{}).get(key,label)
  label={'step':'Penambahan per putaran','pre':'Persiapan','branches':'Durasi cabang','setup':'Biaya persiapan','indexed':'Biaya per pencarian berindeks','linear':'Biaya per pencarian langsung','bits':'Banyak bit','ones':'Bit bernilai 1','treatments':'Perlakuan','controls':'Pembanding','units':'Unit per kelompok','per_unit':'Biaya tiap unit'}.get(key,label)
  d.text((x+15,y+14),label,font=small,fill='#183b56')
  if isinstance(value,dict):lines=[str(k)+': '+str(v)for k,v in value.items()]
  elif isinstance(value,list)and value and isinstance(value[0],list):
   if key=='edges':lines=[str(a)+' → '+str(b)for a,b in value]
   elif key=='sets':lines=[chr(80+i)+': '+', '.join(map(str,v))for i,v in enumerate(value)]
   else:lines=[chr(65+i)+': '+' / '.join(map(str,v))for i,v in enumerate(value)]
  elif isinstance(value,list):lines=[' • '.join(map(str,value))]
  else:lines=[str(value)]
  wrapped=[line for part in lines for line in textwrap.wrap(part,28)]
  for j,line in enumerate(wrapped[:5]):d.text((x+15,y+54+j*22),line,font=small,fill='#183b56')
 if len(labels)<4:
  # A question mark separates given inputs from the outcome students must determine.
  d.line((80,485,1020,485),fill='#7996ad',width=4);d.polygon([(1000,475),(1020,485),(1000,495)],fill='#7996ad')
  d.text((420,508),'Terapkan syarat → ?',font=title,fill='#183b56')
 d.text((28,610),'Project Pintar · model ilustratif, bukan ukuran atau prosedur lapangan.',font=small,fill='#435b6d');im.save(p);return p

def decorate(s,n,items):
 candidates=[q for q in items if'existing'not in q and q['difficulty']=='sulit'and q.get('certificate')and len(q['certificate'])>2]
 if not candidates:return
 q=candidates[0];src=render(s,n,q);name=f'smp7-tahap5-{s}-{n:02}.png'
 q['prompt']+='\n\n[GAMBAR: '+name+']';q['new_images']={name:str(src)}
