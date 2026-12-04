from pathlib import Path
import subprocess
p=Path(__file__).resolve().parent/'gambar';p.mkdir(exist_ok=True)
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1180" height="810" viewBox="0 0 1180 810"><rect width="1180" height="810" fill="#fffdf6"/>','<style>text{font-family:DejaVu Sans,sans-serif;fill:#173e4e}.title{font-size:30px;font-weight:700}.body{font-size:22px}.small{font-size:19px}</style>','<text x="34" y="44" class="title">Empat papan contoh kartu</text>','<text x="34" y="79" class="small">Nama warna, ukuran, dan bentuk ditulis untuk melengkapi gambar.</text>']
boards={'P':[(True,True,False),(False,True,True)],'Q':[(True,False,False),(False,True,True)],'R':[(True,True,True),(False,False,False)],'S':[(True,True,False),(False,False,False)]}
for (name,objects),(x,y) in zip(boards.items(),[(34,110),(608,110),(34,445),(608,445)]):
 s.append(f'<rect x="{x}" y="{y}" width="538" height="305" rx="14" fill="#edf3f1" stroke="#708c96"/><text x="{x+22}" y="{y+38}" class="title">Papan {name}</text>')
 for j,(red,round_,big) in enumerate(objects):
  cx=x+140+j*255;cy=y+133;r=62 if big else 32;color='#cf7f76' if red else '#78a7c1'
  if round_:s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" stroke="#365b68" stroke-width="2"/>')
  elif name=='Q':s.append(f'<polygon points="{cx},{cy-r} {cx-r},{cy+r} {cx+r},{cy+r}" fill="{color}" stroke="#365b68" stroke-width="2"/>')
  else:s.append(f'<rect x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}" fill="{color}" stroke="#365b68" stroke-width="2"/>')
  shape='bulat' if round_ else ('segitiga' if name=='Q' else 'persegi');label=('merah' if red else 'biru')+', '+('besar' if big else 'kecil')
  s.append(f'<text x="{cx}" y="{y+240}" class="body" text-anchor="middle">{label}</text><text x="{cx}" y="{y+272}" class="body" text-anchor="middle">{shape}</text>')
s+=['</svg>'];svg=p/'01-uji-argumen.svg';svg.write_text(''.join(s));png=svg.with_suffix('.png')
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1180,810',f'--screenshot={png}',svg.as_uri()],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
