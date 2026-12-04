from pathlib import Path
import subprocess
p=Path(__file__).resolve().parent/'gambar';p.mkdir(exist_ok=True)
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1180" height="630" viewBox="0 0 1180 630"><rect width="1180" height="630" fill="#fffdf6"/>','<style>text{font-family:DejaVu Sans,sans-serif;fill:#173e4e}.title{font-size:30px;font-weight:700}.body{font-size:24px}.small{font-size:19px}</style>','<text x="36" y="46" class="title">Enam buku pada dua waktu pengamatan</text>','<text x="36" y="82" class="small">Buku A–F yang sama; tiap buku muncul sekali pada setiap baris.</text>']
for x,label in ((350,'Rak'),(670,'Meja'),(990,'Lantai')):s.append(f'<text x="{x}" y="134" class="body" font-weight="700" text-anchor="middle">{label}</text>')
rows=[('08.00',[list('ABC'),list('DE'),list('F')]),('10.00',[list('ABDE'),list('C'),list('F')])]
colors={'A':'#7ca6ba','B':'#d6b070','C':'#8db89a','D':'#b39bc4','E':'#d29c92','F':'#abb3bd'}
for y,(time,groups) in zip((190,365),rows):
 s.append(f'<text x="36" y="{y+62}" class="title">{time}</text>')
 for cx,group in zip((350,670,990),groups):
  s.append(f'<rect x="{cx-145}" y="{y-8}" width="290" height="136" rx="12" fill="#edf3f1" stroke="#708c96"/>')
  total=len(group)*58-8;left=cx-total/2
  for j,b in enumerate(group):
   x=left+58*j;s.append(f'<rect x="{x}" y="{y+13}" width="50" height="85" rx="3" fill="{colors[b]}" stroke="#45636c"/><line x1="{x+7}" y1="{y+13}" x2="{x+7}" y2="{y+98}" stroke="#45636c"/><text x="{x+28}" y="{y+65}" class="body" font-weight="700" text-anchor="middle">{b}</text>')
s+=['<text x="36" y="559" class="small">Gambar menunjukkan letak pada dua saat. Perpindahan di antaranya tidak direkam.</text>','<text x="36" y="593" class="small">Model ini hanya membahas enam buku tersebut, bukan isi seluruh ruang atau sekolah.</text>','</svg>']
svg=p/'01-enam-buku.svg';svg.write_text(''.join(s));png=svg.with_suffix('.png')
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1180,630',f'--screenshot={png}',svg.as_uri()],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
