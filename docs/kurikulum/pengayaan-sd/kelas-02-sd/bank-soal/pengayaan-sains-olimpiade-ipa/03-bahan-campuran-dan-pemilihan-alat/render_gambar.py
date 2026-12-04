from pathlib import Path
import subprocess
p=Path(__file__).resolve().parent;g=p/'gambar'
s='''<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="900" viewBox="0 0 1120 900"><rect width="1120" height="900" fill="#f4f8fc"/><g font-family="Arial,sans-serif" fill="#173247"><text x="55" y="65" font-size="34" font-weight="bold">Ukuran lubang pada tiga ayakan model</text><text x="55" y="112" font-size="23">Hanya butir LEBIH KECIL dari lubang yang lolos.</text><text x="55" y="148" font-size="23">Ukuran sama atau lebih besar dicatat tertahan.</text>'''
for label,size,x in [('P',2,55),('Q',4,410),('R',6,765)]:
 s+=f'<rect x="{x}" y="190" width="300" height="300" rx="20" fill="#dce9f1" stroke="#7894ad" stroke-width="3"/><text x="{x+150}" y="240" text-anchor="middle" font-size="34" font-weight="bold">{label}</text><text x="{x+150}" y="282" text-anchor="middle" font-size="25">lubang {size} satuan</text>'
 for yy in [330,420]:
  for xx in [x+58,x+150,x+242]:s+=f'<circle cx="{xx}" cy="{yy}" r="{size*5}" fill="white" stroke="#7894ad" stroke-width="3"/>'
s+='<text x="55" y="555" font-size="29" font-weight="bold">Butir contoh</text>'
for size,x,col in [(1,160,'#e9b160'),(3,425,'#b7c77b'),(5,690,'#90bcd0'),(7,955,'#c5a3c9')]:
 s+=f'<circle cx="{x}" cy="655" r="{size*5}" fill="{col}" stroke="#476078" stroke-width="3"/><text x="{x}" y="745" text-anchor="middle" font-size="27">{size} satuan</text>'
s+='''<text x="55" y="825" font-size="22">Angka menyatakan ukuran butir dan ukuran lubang pada model.</text><text x="55" y="862" font-size="21">Warna hanya membantu melihat contoh; bukan penentu lolos atau tertahan.</text></g></svg>'''
(g/'ukuran-ayakan.svg').write_text(s);(g/'ukuran-ayakan.html').write_text('<html><body style="margin:0">'+s+'</body></html>')
subprocess.run(['/opt/google/chrome/chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1120,900','--screenshot='+str(g/'ukuran-ayakan.png'),(g/'ukuran-ayakan.html').as_uri()],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
