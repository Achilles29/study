from pathlib import Path
import subprocess
p=Path(__file__).resolve().parent;g=p/'gambar'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="850" viewBox="0 0 1120 850"><rect width="1120" height="850" fill="#f3f8f6"/><style>text{font-family:Arial,sans-serif;fill:#173c33}.h{font-size:30px;font-weight:bold}.t{font-size:25px}.s{font-size:21px}</style><text x="45" y="52" class="h">Biji yang pernah tercatat berkecambah</text><text x="45" y="93" class="s">Tiap wadah berisi 6 biji yang sama, tanpa penambahan atau pemindahan biji.</text>']
for x,day in [(350,2),(640,4),(930,6)]:s.append(f'<text x="{x}" y="161" text-anchor="middle" class="t">Hari {day}</text>')
for name,y,counts in [('P',270,[2,5,6]),('Q',450,[3,4,5]),('R',630,[1,4,4])]:
 s.append(f'<rect x="45" y="{y-75}" width="1030" height="155" rx="15" fill="white"/><text x="85" y="{y+9}" class="t">Wadah {name}</text>')
 for x,count in zip((350,640,930),counts):
  for i in range(6):
   cx=x+40*((i%3)-1);cy=y+36*(i//3)-24;fill='#1b8a61' if i<count else 'white';s.append(f'<circle cx="{cx}" cy="{cy}" r="14" fill="{fill}" stroke="#3c7461" stroke-width="2"/>')
  s.append(f'<text x="{x}" y="{y+62}" text-anchor="middle" class="t">{count} biji</text>')
s.append('<circle cx="59" cy="760" r="12" fill="#1b8a61"/><text x="84" y="767" class="s">= 1 biji yang sudah pernah tercatat berkecambah hingga hari itu.</text><circle cx="59" cy="803" r="12" fill="white" stroke="#3c7461" stroke-width="2"/><text x="84" y="810" class="s">= belum tercatat berkecambah; bukan berarti pasti mati. Data ini contoh pengamatan.</text></svg>')
(g/'catatan-biji.svg').write_text(''.join(s));(g/'catatan-biji.html').write_text('<html><body style="margin:0">'+''.join(s)+'</body></html>')
subprocess.run(['/opt/google/chrome/chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1120,850','--screenshot='+str(g/'catatan-biji.png'),(g/'catatan-biji.html').as_uri()],check=True,capture_output=True)
