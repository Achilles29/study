"""Ilustrasi SVG asli untuk denah rekaan; tidak mengubah naskah atau CSV."""
from pathlib import Path
import subprocess
p=Path(__file__).resolve().parent;g=p/'gambar';g.mkdir(exist_ok=True)
def begin(w,h,title,sub):
 return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',f'<rect width="{w}" height="{h}" fill="#f4f7fc"/>','<g font-family="DejaVu Sans, sans-serif" fill="#18334c">',f'<text x="40" y="55" font-size="29" font-weight="bold">{title}</text>',f'<text x="40" y="93" font-size="20">{sub}</text>']
def text(s,x,y,value,size=20,anchor='start',fill='#18334c',bold=False):s.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"'+(' font-weight="bold"'if bold else'')+f'>{value}</text>')
def north(s,x,y):
 s.extend([f'<path d="M{x},{y+62}V{y+5}" stroke="#18334c" stroke-width="4"/>',f'<path d="M{x-8},{y+18}L{x},{y}L{x+8},{y+18}Z" fill="#18334c"/>']);text(s,x,y-12,'U',22,'middle',bold=True)
def done(s,name,w,h):
 s+=['</g></svg>'];svg=g/(name+'.svg');svg.write_text(''.join(s));html=Path('/tmp/'+name+'.html');html.write_text('<html><head><style>html,body{margin:0;padding:0;overflow:hidden}svg{display:block}</style></head><body>'+svg.read_text()+'</body></html>')
 subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--screenshot={g/(name+".png")}',f'--window-size={w},{h}','--force-device-scale-factor=1',html.as_uri()],capture_output=True,check=True)
 print(name)
def icon(s,kind,x,y):
 if kind=='klinik':s.append(f'<path d="M{x-14},{y-5}h9v-9h10v9h9v10h-9v9h-10v-9h-9Z" fill="#bb4a5a"/>')
 elif kind=='sekolah':s.append(f'<path d="M{x},{y-16}L{x+17},{y+12}H{x-17}Z" fill="#4d79ad"/>')
 elif kind=='taman':s.append(f'<circle cx="{x}" cy="{y}" r="15" fill="#6d9e69"/>')
 elif kind=='terminal':s.append(f'<rect x="{x-18}" y="{y-11}" width="36" height="22" rx="5" fill="#9e7ac1"/>')
 elif kind=='pasar':s.append(f'<path d="M{x},{y-17}L{x+17},{y}L{x},{y+17}L{x-17},{y}Z" fill="#c69c4b"/>')
 elif kind=='kantor':s.append(f'<path d="M{x},{y-18}l5,12 13,1-10,9 3,13-11,-7-11,7 3,-13-10,-9 13,-1Z" fill="#36536e"/>')
 elif kind=='perpustakaan':s.append(f'<path d="M{x-16},{y-13}h13v26h-13ZM{x+3},{y-13}h13v26H{x+3}Z" fill="#4d9b9d"/>')
# Main overview; grid is a locator, not a guarantee of roads or a universal map scale.
w,h=1240,810;s=begin(w,h,'Peta layanan Kabupaten Soka','DENAH REKAAN • lokasi pada petak • utara ke atas')
x0,y0,dx,dy=100,220,110,100
for j in range(6):
 x=x0+j*dx;s.append(f'<path d="M{x},{y0}V{y0+4*dy}" stroke="#c5d2df" stroke-width="2"/>');text(s,x,175,chr(65+j),21,'middle',bold=True)
for k in range(5):
 y=y0+k*dy;s.append(f'<path d="M{x0},{y}H{x0+5*dx}" stroke="#c5d2df" stroke-width="2"/>');text(s,62,y+7,str(k+1),21,'middle',bold=True)
for kind,col,row,label in [('perpustakaan',1,0,'Perpustakaan'),('sekolah',1,1,'Sekolah'),('klinik',1,3,'Klinik'),('taman',4,1,'Taman'),('terminal',4,3,'Terminal'),('pasar',2,3,'Pasar'),('kantor',3,4,'Kantor kabupaten')]:
 x=x0+col*dx;y=y0+row*dy;icon(s,kind,x,y);text(s,x,y-29,label,18,'middle')
s.append('<rect x="840" y="150" width="360" height="530" rx="18" fill="white" stroke="#c5d2df"/>');text(s,870,190,'Legenda',23,bold=True)
for j,kind in enumerate(['klinik','sekolah','taman','terminal','pasar','kantor','perpustakaan']):
 y=239+j*57;icon(s,kind,883,y);text(s,916,y+7,{'kantor':'Kantor kabupaten'}.get(kind,kind.capitalize()),20)
north(s,745,235);text(s,40,729,'Garis petak membantu membaca lokasi; bukan jaminan semua ruas jalan tersedia.',20);text(s,40,766,'Jarak, arah perjalanan, dan akses mengikuti keterangan pada masing-masing soal.',20)
done(s,'03-peta-layanan-soka',w,h)
# Shortest-route waypoint illustration.
w,h=1040,680;s=begin(w,h,'Singgah di B2, hindari C2','DENAH REKAAN • hanya langkah sisi • utara ke atas')
x0,y0,dx,dy=110,220,165,135
for j in range(4):
 x=x0+j*dx;s.append(f'<path d="M{x},{y0}V{y0+2*dy}" stroke="#a9bacb" stroke-width="5"/>');text(s,x,175,chr(65+j),22,'middle',bold=True)
for k in range(3):
 y=y0+k*dy;s.append(f'<path d="M{x0},{y}H{x0+3*dx}" stroke="#a9bacb" stroke-width="5"/>');text(s,60,y+7,str(k+1),22,'middle',bold=True)

for j in range(4):
 for k in range(3):s.append(f'<circle cx="{x0+j*dx}" cy="{y0+k*dy}" r="8" fill="#71889e"/>')
for j,k,label,color in [(0,2,'A3 • mulai','#4d79ad'),(1,1,'B2 • singgah','#6d9e69'),(3,0,'D1 • tujuan','#9e7ac1')]:
 x=x0+j*dx;y=y0+k*dy;s.append(f'<circle cx="{x}" cy="{y}" r="16" fill="{color}" stroke="white" stroke-width="3"/>');text(s,x,y+44,label,19,'middle',bold=True)
x=x0+2*dx;y=y0+dy;s.append(f'<rect x="{x-31}" y="{y-31}" width="62" height="62" rx="9" fill="#ffe4e8" stroke="#bb4a5a" stroke-width="3"/>');s.append(f'<path d="M{x-14},{y-14}l28,28M{x+14},{y-14}l-28,28" stroke="#bb4a5a" stroke-width="5"/>');text(s,x,y+61,'C2 ditutup',19,'middle',fill='#9b3442')
north(s,740,213);text(s,720,395,'Satu selang: 20 meter',20);text(s,720,432,'Semua ruas sisi lain',20);text(s,720,461,'terbuka dua arah.',20);text(s,40,620,'Titik C2 tidak dapat digunakan; jangan menghubungkan titik secara diagonal.',20)
done(s,'03-rute-singgah',w,h)
# Overlapping sheets, each three-by-three cells.
w,h=1240,820;s=begin(w,h,'Empat lembar peta yang bertumpang tindih','PETAK REKAAN • nomor sama berarti lokasi wilayah yang sama')
x0,y0,size=105,205,100
panels=[(0,0,'#4189a5','Lembar 1'),(2,0,'#9273b5','Lembar 2'),(0,2,'#6b9d66','Lembar 3'),(2,2,'#cb9a45','Lembar 4')]
for c,r,color,label in panels:s.append(f'<rect x="{x0+c*size}" y="{y0+r*size}" width="{3*size}" height="{3*size}" fill="{color}" fill-opacity=".13" stroke="{color}" stroke-width="5"/>')
for j in range(6):s.append(f'<path d="M{x0+j*size},{y0}V{y0+5*size}M{x0},{y0+j*size}H{x0+5*size}" stroke="#a4b2be" stroke-width="1"/>')
for j in range(5):text(s,x0+(j+.5)*size,y0-25,str(j+1),22,'middle',bold=True);text(s,x0-35,y0+(j+.5)*size+7,str(j+1),22,'middle',bold=True)
for j,(c,r,color,label)in enumerate(panels):
 y=217+j*123;s.append(f'<rect x="720" y="{y-22}" width="22" height="22" fill="{color}"/>');text(s,758,y,label,23,bold=True);text(s,720,y+37,f'Kolom {c+1}–{c+3}, baris {r+1}–{r+3}',21)
text(s,40,768,'Setiap petak pada setiap lembar memuat satu tanda; cetakan ganda tidak menjadi lokasi baru.',20)
done(s,'03-lembar-bertumpang',w,h)
# Six districts; unknown P/Q membership apart from two anchors.
w,h=1080,660;s=begin(w,h,'Membagi dua zona layanan','ENAM KECAMATAN REKAAN • tersambung melalui sisi, bukan hanya sudut')
x0,y0,cw,ch=85,185,235,165
for j,k in enumerate('ABCDEF'):
 c=j%3;r=j//3;x=x0+c*cw;y=y0+r*ch;color='#e2eff9'if k=='A'else'#fff0d4'if k=='F'else'white';s.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{color}" stroke="#7c95ab" stroke-width="3"/>');text(s,x+cw/2,y+78,k,38,'middle',bold=True)
 if k in'AF':text(s,x+cw/2,y+120,'Wajib zona '+('P'if k=='A'else'Q'),21,'middle')
north(s,932,213);text(s,40,572,'Zona P: tepat 3 kecamatan. Zona Q: tepat 3 kecamatan.',22);text(s,40,613,'Setiap zona harus dapat menelusuri semua kecamatannya melalui sisi dalam zona sendiri.',19)
done(s,'03-dua-zona',w,h)
# Parity example; ordinary grid plus a single optional diagonal connection.
w,h=1080,710;s=begin(w,h,'Jalan sisi dan satu jembatan khusus','DENAH REKAAN • semua perpindahan dihitung satu langkah')
x0,y0,step=120,215,155
for j in range(3):
 x=x0+j*step;s.append(f'<path d="M{x},{y0}V{y0+2*step}" stroke="#a9bacb" stroke-width="5"/>');text(s,x,170,chr(65+j),22,'middle',bold=True)
for k in range(3):
 y=y0+k*step;s.append(f'<path d="M{x0},{y}H{x0+2*step}" stroke="#a9bacb" stroke-width="5"/>');text(s,60,y+7,str(k+1),22,'middle',bold=True)
s.append(f'<path d="M{x0+step},{y0+step}L{x0+2*step},{y0+2*step}" stroke="#9273b5" stroke-width="8"/>')
for j in range(3):
 for k in range(3):s.append(f'<circle cx="{x0+j*step}" cy="{y0+k*step}" r="9" fill="#71889e"/>')
for c,r,label in[(1,1,'B2'),(2,1,'C2'),(2,2,'C3')]:text(s,x0+c*step+22,y0+r*step-14,label,21,bold=True)
s.append('<path d="M650,253h75" stroke="#a9bacb" stroke-width="5"/>');text(s,650,291,'Jalan sisi, dua arah',21);s.append('<path d="M650,337h75" stroke="#9273b5" stroke-width="8"/>');text(s,650,375,'Jembatan B2–C3',21);text(s,650,414,'Boleh paling banyak sekali',20);text(s,650,445,'dalam satu perjalanan.',20);north(s,930,205)
text(s,40,627,'Jembatan khusus juga dihitung 1 langkah; diagonal lain tidak boleh digunakan.',20);text(s,40,667,'Tempat boleh dilewati kembali. Gambar tidak menunjukkan satu rute tertentu.',20)
done(s,'03-jembatan-khusus',w,h)
