"""Diagram vektor baru untuk skala dan neraca; tidak mengubah gambar sumber."""
from pathlib import Path
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
font='font-family="DejaVu Sans,Arial,sans-serif"'
def text(x,y,s,size=24,fill='#17334a',anchor='start'):
 return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" {font}>{s}</text>'
def svg(w,h,body):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="100%" height="100%" fill="#f3f7f9"/>{body}</svg>'
b=text(50,55,'Dua pita pada satu penggaris',34)+text(50,100,'Baca skala cm; panjang pada layar bukan ukuran benda.',21)
b+='<rect x="40" y="130" width="1020" height="315" rx="24" fill="white"/>'
def x(v):return 100+(v-2)*60
for name,start,end,y,col in [('P',5,13,170,'#bc3e34'),('Q',8,15,250,'#236ab0')]:
 b+=f'<rect x="{x(start)}" y="{y}" width="{x(end)-x(start)}" height="45" rx="3" fill="{col}"/>'
 b+=text((x(start)+x(end))/2,y+32,'Pita '+name,25,'white','middle')
 for v in (start,end):b+=f'<path d="M{x(v)} {y+45} V340" fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="6 6"/>'
b+='<path d="M100 340 H940" stroke="#17334a" stroke-width="3"/>'
for v in range(2,17):
 b+=f'<path d="M{x(v)} 330 V358" stroke="#17334a" stroke-width="2"/>'+text(x(v),393,str(v),23,anchor='middle')
b+=text(975,349,'cm',24)+text(50,487,'Jarak antartanda angka sama. Ujung kedua pita mengikuti garis bantu.',20)
(p/'01-dua-pita-skala.svg').write_text(svg(1100,520,b))
b=text(45,55,'Tiga penimbangan yang seimbang',34)+text(45,100,'Setiap A, B, dan C selalu mewakili benda yang sama massanya.',21)
def object_at(name,cx,cy):
 if name=='A':shape=f'<circle cx="{cx}" cy="{cy}" r="25" fill="#c86b2c"/>'
 elif name=='B':shape=f'<rect x="{cx-25}" y="{cy-25}" width="50" height="50" rx="4" fill="#236ab0"/>'
 else:shape=f'<path d="M{cx} {cy-30} L{cx+30} {cy+25} H{cx-30} Z" fill="#278061"/>'
 return shape+text(cx,cy+8,name,23,'white','middle')
for i,(pair,mass) in enumerate([('AB',18),('BC',22),('AC',20)]):
 left=25+i*390;cx=left+185;beam=255;pan=375
 b+=f'<rect x="{left}" y="145" width="370" height="375" rx="20" fill="white"/>'+text(cx,195,'Penimbangan '+str(i+1),24,anchor='middle')
 b+=f'<path d="M{cx-125} {beam} H{cx+125}" stroke="#17334a" stroke-width="7"/><path d="M{cx} {beam} V455 M{cx-45} 455 H{cx+45}" stroke="#17334a" stroke-width="6"/>'
 for side in [-1,1]:
  mid=cx+side*103
  b+=f'<path d="M{mid} {beam} L{mid-63} {pan} H{mid+63} Z" fill="none" stroke="#536a79" stroke-width="2"/>'
  b+=f'<path d="M{mid-67} {pan} Q{mid} {pan+29} {mid+67} {pan}" fill="none" stroke="#17334a" stroke-width="5"/>'
 b+=object_at(pair[0],cx-130,343)+object_at(pair[1],cx-77,343)
 b+=f'<rect x="{cx+54}" y="322" width="98" height="53" rx="7" fill="#e7edf2"/>'+text(cx+103,356,str(mass)+' g',25,anchor='middle')
 b+=text(cx,490,'Palang mendatar: kedua sisi seimbang.',16,anchor='middle')
b+=text(45,565,'Gambar model neraca dua lengan. Semua angka menyatakan gram (g).',21)
(p/'01-tiga-neraca.svg').write_text(svg(1200,600,b))
print(p)
