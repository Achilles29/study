from package import ROOT,casefile,export
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
items=casefile(ROOT/'scripts/sd4_bank/bahasa-laporan.txt');p=Path('/tmp/sd4-bank-diagrams/tujuh-pot-jumat.png');p.parent.mkdir(exist_ok=True);im=Image.new('RGB',(1050,330),'#f4f8fd');d=ImageDraw.Draw(im);font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';d.text((30,22),'Pengamatan tujuh pot pada Jumat pagi',font=ImageFont.truetype(font,28),fill='#173250')
for i in range(7):
 x=80+i*145;d.polygon([(x-35,210),(x+35,210),(x+25,275),(x-25,275)],fill='#ce9063',outline='#8c5c37');d.line((x,210,x,115),fill='#54845a',width=6);d.ellipse((x-31,149,x,170),fill='#72a574');d.ellipse((x,172,x+32,193),fill='#72a574')
 if i<5:
  for dx,dy in[(-17,0),(17,0),(0,-17),(0,17)]:d.ellipse((x+dx-13,114+dy-13,x+dx+13,114+dy+13),fill='#dd7789')
  d.ellipse((x-10,104,x+10,124),fill='#efc450')
im.save(p)
for item in items:
 if item['source']['case']==11:item['prompt']='[GAMBAR: '+p.name+']\n'+item['prompt'];item['new_images']={p.name:p}
export('bahasa-indonesia',6,items,['25 catatan pengamatan orisinal dengan empat pertanyaan berbeda tiap catatan; total 100 butir.','Cakupan: objek, waktu, cara, sumber, hasil, susunan paragraf, rujukan kata, satuan, perbedaan pengamatan dan pendapat, serta simpulan sesuai bukti.','Penalaran sulit memeriksa hubungan beberapa keterangan dan revisi yang mempertahankan semua fakta relevan tanpa mengarang cara atau penyebab.'])
