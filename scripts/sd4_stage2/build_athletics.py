import sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sd4_bank'))
from package import ROOT,casefile,export
OUT=Path('/tmp/sd4-stage2-diagrams');OUT.mkdir(exist_ok=True);F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
im=Image.new('RGB',(1000,600),'#f2f7fb');d=ImageDraw.Draw(im);d.text((35,25),'Contoh posisi kaki sebelum tanda mulai',font=F(32),fill='#173650');d.text((300,95),'Belakang garis',font=F(24),anchor='mm',fill='#466278');d.text((650,95),'Depan garis',font=F(24),anchor='mm',fill='#466278');d.line((440,135,440,500),fill='#ae4f51',width=6)
for label,x,y in [('P',285,180),('Q',395,300),('R',555,420)]:
 d.text((80,y+20),label,font=F(35),anchor='mm',fill='#173650')
 for yy in [y,y+43]:d.ellipse((x,yy,x+95,yy+30),fill='#6db5ce',outline='#335f7d',width=3)
d.line((760,185,900,185),fill='#235d88',width=4);d.polygon([(910,185),(889,175),(889,195)],fill='#235d88');d.text((835,225),'Arah lari',font=F(24),anchor='mm',fill='#235d88');d.text((35,550),'Garis merah adalah batas; baca ketentuan seluruh kaki pada soal.',font=F(22),fill='#466278');start=OUT/'atletik-posisi-start.png';im.save(start)
im=Image.new('RGB',(860,620),'#f2f7fb');d=ImageDraw.Draw(im);d.text((35,25),'Peta latihan rekaan: jalur di tepi',font=F(32),fill='#173650');pts={'A':(170,440),'B':(170,200),'C':(530,200),'D':(530,440)}
for a,b in [('A','B'),('B','C'),('C','D'),('D','A')]:d.line((*pts[a],*pts[b]),fill='#77a9c2',width=9)
for name,(x,y)in pts.items():d.ellipse((x-28,y-28,x+28,y+28),fill='#347d60'if name=='A'else'#255f8b');d.text((x,y),name,font=F(29),anchor='mm',fill='white')
for x,y,t in [(105,320,'2 petak'),(600,320,'2 petak'),(350,145,'3 petak'),(350,495,'3 petak')]:d.text((x,y),t,font=F(23),anchor='mm',fill='#173650')
d.text((35,555),'Tanpa diagonal. Panjang tiap ruas sesuai label.',font=F(22),fill='#466278');route=OUT/'atletik-peta-jalur.png';im.save(route)
items=casefile(ROOT/'scripts/sd4_stage2/pjok-04-atletik.txt')
for x in items:
 for token,p in [('[ATHSTART]',start),('[ATHROUTE]',route)]:
  if token in x['prompt']:x['prompt']=x['prompt'].replace(token,'[GAMBAR: '+p.name+']');x['new_images']={p.name:p}
export('pjok',4,items,['100 soal baru dalam20konteks atletik dasar: lari, lompat, lempar lunak, start, jarak/waktu, estafet, strategi rute, penilaian hasil serta mutu catatan.','Aturan poin, urutan, jalur dan durasi adalah model permainan modifikasi, bukan klaim peraturan semua kompetisi atau target kebugaran universal.','Soal sulit mencakup pemenuhan syarat, semua urutan/rute minimum, perbandingan ukuran, batas pengukuran serta pemisahan rencana dari pelaksanaan.'])
