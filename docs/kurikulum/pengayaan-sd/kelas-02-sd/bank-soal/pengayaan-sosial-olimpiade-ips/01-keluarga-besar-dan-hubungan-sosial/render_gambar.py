from pathlib import Path
import subprocess
p=Path(__file__).resolve().parent;g=p/'gambar'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="900" viewBox="0 0 1120 900"><rect width="1120" height="900" fill="#f6f7fc"/><style>text{font-family:Arial,sans-serif;fill:#23344e}.h{font-size:30px;font-weight:bold}.t{font-size:26px}.s{font-size:21px}</style><defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#627aa0"/></marker></defs><text x="45" y="53" class="h">Hubungan keluarga dalam cerita rekaan</text><text x="45" y="96" class="s">Panah dari orang tua menuju anak. Letak kotak tidak menyatakan umur atau alamat.</text>']
def box(x,y,w,h,lines,color):
 s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{color}" stroke="#aab8d1" stroke-width="2"/>')
 for i,line in enumerate(lines):s.append(f'<text x="{x+w/2}" y="{y+37+32*i}" class="'+('t' if i==0 else 's')+f'" text-anchor="middle">{line}</text>')
def arrow(a,b,c,d):s.append(f'<path d="M{a} {b}L{c} {d}" stroke="#627aa0" stroke-width="3" fill="none" marker-end="url(#arrow)"/>')
box(260,150,600,132,['Bima dan Nani','Bima adalah ayah Raka dan Sari.','Nani adalah ibu Raka dan Sari.'],'#e6e8fb')
arrow(420,282,310,370);arrow(700,282,820,370)
box(150,375,320,105,['Raka','ayah Danu dan Lila'],'#e2f2ec');box(650,375,320,105,['Sari','ibu Tari'],'#fff0d6')
arrow(240,480,210,600);arrow(380,480,480,600);arrow(810,480,810,600)
box(100,610,220,90,['Danu'],'#e2f2ec');box(370,610,220,90,['Lila'],'#e2f2ec');box(700,610,220,90,['Tari'],'#fff0d6')
s.append('<text x="45" y="790" class="s">Kotak teratas memuat dua orang. Semua nama hanya contoh, bukan data keluarga murid.</text><text x="45" y="828" class="s">Bagan hanya menampilkan hubungan yang disebut; orang tua lain dapat tidak ditampilkan.</text><text x="45" y="866" class="s">Satu orang dapat sekaligus mempunyai beberapa peran dalam keluarga.</text></svg>')
(g/'bagan-keluarga.svg').write_text(''.join(s));(g/'bagan-keluarga.html').write_text('<html><body style="margin:0">'+''.join(s)+'</body></html>')
subprocess.run(['/opt/google/chrome/chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1120,900','--screenshot='+str(g/'bagan-keluarga.png'),(g/'bagan-keluarga.html').as_uri()],check=True,capture_output=True)
