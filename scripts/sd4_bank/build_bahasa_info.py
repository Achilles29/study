from package import ROOT,casefile,export
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
items=casefile(ROOT/'scripts/sd4_bank/bahasa-informasi.txt')
p=Path('/tmp/sd4-bank-diagrams/bayangan-kartu.png');p.parent.mkdir(exist_ok=True);im=Image.new('RGB',(1000,420),'#f4f8fd');d=ImageDraw.Draw(im);font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';F=lambda n:ImageFont.truetype(font,n)
d.text((30,20),'Cahaya, kartu, dan bayangan',font=F(30),fill='#173250');d.ellipse((50,150,135,235),fill='#f4cc54',outline='#a48125',width=3)
d.polygon([(130,172),(885,80),(885,340),(130,217)],fill='#fff2c2');d.rectangle((470,155,490,260),fill='#5682ad');d.polygon([(490,155),(885,118),(885,324),(490,260)],fill='#c0c6ce');d.line((885,70,885,350),fill='#4d5662',width=10);d.text((30,275),'Lampu',font=F(25),fill='#173250');d.text((420,285),'Kartu tebal',font=F(25),fill='#173250');d.text((790,365),'Dinding',font=F(25),fill='#173250');d.text((670,185),'Bayangan',font=F(23),fill='#334255');im.save(p)
for item in items:
 if item['source']['case']==21:item['prompt']='[GAMBAR: '+p.name+']\n'+item['prompt'];item['new_images']={p.name:p}
p=export('bahasa-indonesia',1,items,['25 teks informasi orisinal dengan empat pertanyaan berbeda pada setiap teks.','Cakupan: gagasan utama, informasi pendukung, judul, makna denotatif, ringkasan, hubungan sebab-akibat, perbedaan sumber serta batas kesimpulan.','100 soal ditulis satu per satu; empat puluh set pengecoh sulit ditinjau ulang agar relevan dengan isi, bukan pilihan yang sekadar lucu atau tidak berkaitan.','Ilustrasi bayangan membantu membaca dan memirsa hubungan sumber cahaya, penghalang, dan dinding.'])
