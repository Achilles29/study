from pathlib import Path
import subprocess
p=Path(__file__).resolve().parent;g=p/'gambar';g.mkdir(exist_ok=True)
W,H=1440,780
s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">','<rect width="1440" height="780" fill="#f4f7fc"/>','<g font-family="DejaVu Sans, sans-serif"><text x="48" y="57" font-size="29" font-weight="bold" fill="#18334c">Arsip halaman Balai Soka</text><text x="48" y="94" font-size="20" fill="#4c6173">ILUSTRASI REKAAN • tempat dan arah pandang sama • keadaan pada akhir tahun</text>']
for j,year in enumerate([2014,2019,2024]):
 x=35+j*470
 s += [f'<rect x="{x}" y="130" width="450" height="565" rx="18" fill="white" stroke="#c9d6e5" stroke-width="2"/>',f'<text x="{x+225}" y="178" text-anchor="middle" font-size="29" font-weight="bold" fill="#18334c">AKHIR {year}</text>',f'<rect x="{x+15}" y="210" width="420" height="350" rx="9" fill="#e9f5f9"/>',f'<rect x="{x+15}" y="420" width="420" height="140" fill="#d7e7c1"/>']
 # Well and evergreen tree; shapes remain invariant across panels.
 s += [f'<path d="M{x+47},365L{x+47},440M{x+107},365L{x+107},440" stroke="#6b513a" stroke-width="7"/>',f'<path d="M{x+33},366L{x+77},340L{x+121},366Z" fill="#94775a"/>',f'<rect x="{x+45}" y="426" width="65" height="35" rx="5" fill="#b4bcc4" stroke="#536575" stroke-width="2"/>',f'<ellipse cx="{x+77}" cy="427" rx="33" ry="10" fill="#738999"/>',f'<text x="{x+77}" y="493" text-anchor="middle" font-size="18" fill="#354b5a">sumur</text>',f'<rect x="{x+375}" y="341" width="17" height="110" fill="#99724e"/>',f'<circle cx="{x+383}" cy="326" r="39" fill="#77a671"/>',f'<circle cx="{x+368}" cy="347" r="30" fill="#679a64"/>']
 # Building.
 sign='PERPUSTAKAAN' if year==2024 else 'BALAI'
 s += [f'<rect x="{x+149}" y="332" width="190" height="130" fill="#fff1d2" stroke="#9d8663" stroke-width="2"/>',f'<path d="M{x+131},333L{x+243},262L{x+357},333Z" fill="#6d788d"/>',f'<rect x="{x+168}" y="380" width="37" height="40" fill="#8bb5cf" stroke="#6d788d" stroke-width="3"/>',f'<rect x="{x+285}" y="380" width="37" height="40" fill="#8bb5cf" stroke="#6d788d" stroke-width="3"/>',f'<rect x="{x+227}" y="387" width="38" height="75" fill="#b58f6e"/>',f'<rect x="{x+162}" y="346" width="165" height="27" rx="4" fill="#fff" stroke="#9d8663"/>',f'<text x="{x+244}" y="365" text-anchor="middle" font-size="{16 if year==2024 else 19}" font-weight="bold" fill="#354b5a">{sign}</text>']
 roadfill='#c99767' if year==2014 else '#84949d'
 s += [f'<rect x="{x+15}" y="520" width="420" height="40" fill="{roadfill}"/>']
 if year==2014:
  for dx,dy in [(30,532),(95,547),(165,535),(246,550),(325,531),(405,547)]:s.append(f'<ellipse cx="{x+dx}" cy="{dy}" rx="5" ry="2" fill="#aa784b"/>')
 else:
  for dx in range(15,436,35):s.append(f'<path d="M{x+dx},520v40" stroke="#61737d"/>')
  s.append(f'<path d="M{x+15},540h420" stroke="#61737d"/>')
 s += [f'<text x="{x+225}" y="608" text-anchor="middle" font-size="20" fill="#354b5a">{"Jalan tanah" if year==2014 else "Jalan berlapis keras"}</text>',f'<text x="{x+225}" y="645" text-anchor="middle" font-size="19" fill="#354b5a">{"Fungsi: perpustakaan" if year==2024 else "Fungsi: balai"}</text>']
s += ['<text x="48" y="737" font-size="19" fill="#4c6173">Gambar memperlihatkan keadaan pada tiga saat; bukan foto sejarah asli atau catatan tanggal pengerjaan.</text>','</g></svg>']
svg=g/'02-arsip-balai-soka.svg';svg.write_text(''.join(s));html=Path('/tmp/ips02-visual.html');html.write_text('<html><head><style>html,body{margin:0;padding:0;overflow:hidden}svg{display:block}</style></head><body>'+svg.read_text()+'</body></html>')
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--screenshot={g/"02-arsip-balai-soka.png"}',f'--window-size={W},{H}','--force-device-scale-factor=1',html.as_uri()],capture_output=True,check=True)
print(g/'02-arsip-balai-soka.png')
