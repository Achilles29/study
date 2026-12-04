from pathlib import Path
import subprocess
p=Path(__file__).resolve().parent;g=p/'gambar'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="850" viewBox="0 0 1120 850"><rect width="1120" height="850" fill="#f4f8fc"/><style>text{font-family:Arial,sans-serif;fill:#17334d}.h{font-size:30px;font-weight:bold}.t{font-size:24px}.s{font-size:21px}.w{font-size:21px;fill:white;font-weight:bold}</style><text x="45" y="53" class="h">Posisi tiga mobil mainan pada empat waktu</text><text x="45" y="94" class="s">Semua bergerak lurus ke kanan tanpa berbalik. Selang waktu 0–1, 1–2, 2–3 sama.</text><text x="45" y="128" class="s">Angka dalam bulatan = waktu catatan. Angka di bawah lintasan = posisi dalam petak.</text>']
colors=['#31589c','#087d79','#a16614','#93529e']
for name,y,positions in [('P',265,[0,4,7,9]),('Q',465,[0,3,6,9]),('R',665,[0,2,5,9])]:
 s.append(f'<rect x="45" y="{y-88}" width="1030" height="160" rx="15" fill="white"/><text x="65" y="{y-48}" class="t">Mobil {name}</text><path d="M150 {y}H990" stroke="#839cb5" stroke-width="3"/>')
 for tick in range(11):
  x=150+80*tick;s.append(f'<path d="M{x} {y-9}V{y+9}" stroke="#bdcbd8" stroke-width="2"/><text x="{x}" y="{y+43}" class="s" text-anchor="middle">{tick}</text>')
 for t,pos in enumerate(positions):
  x=150+80*pos;s.append(f'<circle cx="{x}" cy="{y}" r="20" fill="{colors[t]}"/><text x="{x}" y="{y+7}" class="w" text-anchor="middle">{t}</text>')
s.append('<text x="45" y="802" class="s">Data contoh pengamatan; posisi akhir yang sama tidak berarti gerak tiap selangnya sama.</text></svg>')
(g/'catatan-posisi.svg').write_text(''.join(s));(g/'catatan-posisi.html').write_text('<html><body style="margin:0">'+''.join(s)+'</body></html>')
subprocess.run(['/opt/google/chrome/chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1120,850','--screenshot='+str(g/'catatan-posisi.png'),(g/'catatan-posisi.html').as_uri()],check=True,capture_output=True)
