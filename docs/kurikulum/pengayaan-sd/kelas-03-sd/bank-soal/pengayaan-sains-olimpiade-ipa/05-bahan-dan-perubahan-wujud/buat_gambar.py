from pathlib import Path
import subprocess
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
x={0:160,2:600,4:1040};y=lambda v:570-v*28
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="740" viewBox="0 0 1200 740"><rect width="1200" height="740" fill="#fffdf6"/><g font-family="DejaVu Sans, sans-serif" fill="#17354e">','<text x="600" y="48" font-size="31" font-weight="bold" text-anchor="middle">Bacaan timbangan selama pengamatan</text>','<text x="600" y="85" font-size="23" text-anchor="middle">Data model pada dua wadah P dan Q</text>','<text x="110" y="133" font-size="22">Bacaan (gram)</text>']
for n in range(0,15,2):
 yy=y(n);s += [f'<line x1="160" y1="{yy}" x2="1040" y2="{yy}" stroke="#d1dadd" stroke-width="2"/>',f'<text x="135" y="{yy+7}" text-anchor="end" font-size="22">{n}</text>']
s+=['<path d="M160 165V570H1060" fill="none" stroke="#536c7c" stroke-width="3"/>']
for t,xx in x.items():s += [f'<line x1="{xx}" y1="570" x2="{xx}" y2="579" stroke="#536c7c" stroke-width="3"/>',f'<text x="{xx}" y="610" text-anchor="middle" font-size="24">{t}</text>']
s+=['<text x="600" y="652" text-anchor="middle" font-size="23">Waktu sejak mulai (menit)</text>']
for name,values,color,shape in [('P',[12,10,8],'#2775ad','circle'),('Q',[10,7,4],'#d16e2b','rect')]:
 pts=' '.join(f'{x[t]},{y(v)}' for t,v in zip(x,values));s += [f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="5"/>']
 for t,v in zip(x,values):
  xx=x[t];yy=y(v)
  if shape=='circle':s += [f'<circle cx="{xx}" cy="{yy}" r="9" fill="{color}"/>']
  else:s += [f'<rect x="{xx-8}" y="{yy-8}" width="16" height="16" fill="{color}"/>']
  s += [f'<text x="{xx+18}" y="{yy-12}" font-size="24" font-weight="bold" fill="{color}">{v}</text>']
s+=['<circle cx="880" cy="110" r="8" fill="#2775ad"/><text x="899" y="117" font-size="24">P</text><rect x="965" y="102" width="16" height="16" fill="#d16e2b"/><text x="990" y="117" font-size="24">Q</text>','<text x="600" y="704" text-anchor="middle" font-size="20">Tidak ada cairan ditambah atau tumpah; air yang berkurang menguap.</text>','</g></svg>']
f=p/'05-bacaan-penguapan.svg';f.write_text(''.join(s));out=p/'05-bacaan-penguapan.png'
subprocess.run(['/usr/bin/google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--screenshot='+str(out.resolve()),'--window-size=1200,740','--force-device-scale-factor=1',f.resolve().as_uri()],check=True,capture_output=True)
print(out)
