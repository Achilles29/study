from pathlib import Path
import subprocess
p=Path(__file__).resolve().parent/'gambar';p.mkdir(exist_ok=True)
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="590" viewBox="0 0 1120 590"><rect width="1120" height="590" fill="#fffdf6"/>', '<style>text{font-family:DejaVu Sans,sans-serif;fill:#193e4e} .title{font-size:30px;font-weight:700}.body{font-size:22px}.small{font-size:19px}.head{font-size:23px;font-weight:700}</style>', '<text x="38" y="48" class="title">Catatan pemeriksaan tiga penampilan</text>', '<text x="38" y="84" class="small">Angka = yang sesuai rancangan / seluruh kesempatan yang diperiksa.</text>']
for x,t in [(480,'A: latihan awal'),(720,'B: latihan akhir'),(960,'C: pentas')]:s.append(f'<text x="{x}" y="147" class="head" text-anchor="middle">{t}</text>')
data=[('Arah hadap',[(2,4),(4,4),(3,4)]),('Level gerak',[(3,4),(3,4),(4,4)]),('Serah-terima',[(1,2),(2,2),(2,2)])]
for j,(label,values) in enumerate(data):
 y=210+j*100;s.append(f'<text x="38" y="{y+15}" class="head">{label}</text>')
 for x,(correct,total) in zip((480,720,960),values):
  s.append(f'<rect x="{x-100}" y="{y-28}" width="200" height="66" rx="12" fill="#e8f0ee" stroke="#718994"/>')
  s.append(f'<text x="{x}" y="{y+15}" class="title" text-anchor="middle">{correct} / {total}</text>')
s+=['<text x="38" y="529" class="small">Jumlah kesempatan setiap jenis tetap sama. Kriteria pemeriksaan tidak berubah.</text>','<text x="38" y="560" class="small">Catatan ini tidak memuat semua unsur karya atau alasan setiap perubahan hasil.</text>','</svg>']
svg=p/'08-catatan-penampilan.svg';svg.write_text(''.join(s));png=svg.with_suffix('.png')
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1120,590',f'--screenshot={png}',svg.as_uri()],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
