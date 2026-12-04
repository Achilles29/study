from pathlib import Path
import subprocess
p=Path(__file__).resolve().parent;g=p/'gambar'
a=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="760" viewBox="0 0 1120 760"><rect width="1120" height="760" fill="#f4f8fc"/><g font-family="Arial,sans-serif" fill="#173247"><text x="55" y="70" font-size="34" font-weight="bold">Empat kartu tahap kupu-kupu</text><text x="55" y="112" font-size="23">Huruf adalah nama kartu. Susun urutannya sesuai pertanyaan.</text>']
for label,x,y in [('A',55,150),('B',585,150),('C',55,430),('D',585,430)]:
 a += [f'<rect x="{x}" y="{y}" width="480" height="245" rx="20" fill="white" stroke="#93adc3" stroke-width="3"/><text x="{x+24}" y="{y+44}" font-size="32" font-weight="bold">{label}</text>']
 if label=='A':
  a += [f'<g transform="translate({x+250},{y+135})"><ellipse cx="-44" cy="-35" rx="55" ry="50" fill="#eaa252" stroke="#5c4532" stroke-width="4"/><ellipse cx="44" cy="-35" rx="55" ry="50" fill="#eaa252" stroke="#5c4532" stroke-width="4"/><ellipse cx="-37" cy="35" rx="42" ry="39" fill="#e8bd5b" stroke="#5c4532" stroke-width="4"/><ellipse cx="37" cy="35" rx="42" ry="39" fill="#e8bd5b" stroke="#5c4532" stroke-width="4"/><ellipse cx="0" cy="0" rx="12" ry="60" fill="#344b52"/><path d="M-4,-54 Q-35,-98 -32,-77 M4,-54 Q35,-98 32,-77" fill="none" stroke="#344b52" stroke-width="4"/></g>']
 elif label=='B':
  a += [f'<path d="M{x+130},{y+170} Q{x+230},{y+25} {x+365},{y+165} Q{x+250},{y+230} {x+130},{y+170}" fill="#8ebc71" stroke="#436f45" stroke-width="4"/>']
  for xx,yy in [(220,115),(248,130),(275,112),(297,137)]:a += [f'<ellipse cx="{x+xx}" cy="{y+yy}" rx="12" ry="17" fill="#fff4cc" stroke="#967344" stroke-width="2"/>']
 elif label=='C':
  a += [f'<path d="M{x+170},{y+65} Q{x+260},{y+38} {x+335},{y+65}" fill="none" stroke="#76563a" stroke-width="9"/><path d="M{x+250},{y+65} L{x+250},{y+85}" stroke="#5d7048" stroke-width="4"/><path d="M{x+250},{y+85} C{x+210},{y+100} {x+203},{y+155} {x+251},{y+208} C{x+290},{y+172} {x+290},{y+113} {x+250},{y+85}" fill="#92b882" stroke="#45684b" stroke-width="4"/><path d="M{x+230},{y+130} L{x+277},{y+139} M{x+230},{y+154} L{x+274},{y+162}" stroke="#567a57" stroke-width="3"/>']
 else:
  for i in range(7):a += [f'<circle cx="{x+150+i*27}" cy="{y+151-abs(i-3)*6}" r="23" fill="#85b267" stroke="#416440" stroke-width="3"/><path d="M{x+150+i*27},{y+172-abs(i-3)*6} l-5,14" stroke="#416440" stroke-width="4"/>']
  a += [f'<circle cx="{x+322}" cy="{y+125}" r="27" fill="#b5c577" stroke="#416440" stroke-width="3"/><circle cx="{x+334}" cy="{y+117}" r="4" fill="#173247"/>']
a += ['<text x="55" y="725" font-size="21">Gambar skematis buatan Project Pintar; ukuran antartahap tidak dibandingkan.</text></g></svg>']
svg=''.join(a);(g/'kartu-daur.svg').write_text(svg);(g/'kartu-daur.html').write_text('<html><body style="margin:0">'+svg+'</body></html>')
subprocess.run(['/opt/google/chrome/chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1120,760','--screenshot='+str(g/'kartu-daur.png'),(g/'kartu-daur.html').as_uri()],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
