from pathlib import Path
import subprocess
p=Path(__file__).resolve().parent;g=p/'gambar';g.mkdir(exist_ok=True)
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="850" viewBox="0 0 1120 850"><rect width="1120" height="850" fill="#f6f8fc"/><style>text{font-family:Arial,sans-serif;fill:#243650}.h{font-size:32px;font-weight:bold}.t{font-size:28px}.s{font-size:22px}</style><text x="50" y="65" class="h">Papan giliran sudut karya</text><text x="50" y="110" class="s">Contoh rekaan. Setiap giliran paling banyak dua anak.</text>']
for k,(a,b) in enumerate([('Ani','Budi'),('Cici','Dodi'),('Evi','Fajar')],1):
 y=155+(k-1)*165
 s.append(f'<rect x="50" y="{y}" width="1020" height="130" rx="18" fill="'+['#e6edff','#dff4ed','#fff0d8'][k-1]+f'" stroke="#a6b8cd" stroke-width="2"/><text x="85" y="{y+76}" class="t">Giliran {k}</text>')
 for x,name in [(450,a),(790,b)]:s.append(f'<rect x="{x-100}" y="{y+25}" width="240" height="80" rx="14" fill="white"/><text x="{x+20}" y="{y+76}" text-anchor="middle" class="t">{name}</text>')
s.append('<text x="50" y="720" class="s">Pada rencana awal, tiap anak mendapat tepat satu giliran.</text><text x="50" y="762" class="s">Bertukar boleh setelah semua yang terlibat setuju dan kapasitas tetap dipenuhi.</text><text x="50" y="804" class="s">Baca syarat tambahan dalam setiap soal; semua nama adalah tokoh rekaan.</text></svg>')
svg=''.join(s);(g/'papan-giliran.svg').write_text(svg);(g/'papan-giliran.html').write_text('<html><body style="margin:0">'+svg+'</body></html>')
subprocess.run(['/opt/google/chrome/chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1120,850','--screenshot='+str(g/'papan-giliran.png'),(g/'papan-giliran.html').as_uri()],check=True,capture_output=True)
