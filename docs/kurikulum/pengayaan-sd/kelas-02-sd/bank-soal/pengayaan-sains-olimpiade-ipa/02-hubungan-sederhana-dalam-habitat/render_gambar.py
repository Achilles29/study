from pathlib import Path
import subprocess
p=Path(__file__).resolve().parent;g=p/'gambar'
s='''<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="850" viewBox="0 0 1120 850"><defs><marker id="arrow" markerWidth="12" markerHeight="10" refX="10" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10" fill="#435f8b"/></marker></defs><rect width="1120" height="850" fill="#f4f8fc"/><g font-family="Arial,sans-serif" fill="#173247"><text x="55" y="65" font-size="34" font-weight="bold">Hubungan makan pada kebun contoh</text><text x="55" y="112" font-size="25">Arti panah: makanan → pemakan</text><g stroke="#435f8b" stroke-width="5" fill="none" marker-end="url(#arrow)"><path d="M280,410 L405,245"/><path d="M280,440 L405,595"/><path d="M635,235 L805,235"/><path d="M635,605 L805,605"/><path d="M920,535 L920,310"/></g>'''
for label,x,y,color,desc in [('Tumbuhan',50,350,'#d9efca','berdaun'),('Ulat',410,170,'#eaf2cb',''),('Belalang',410,540,'#eaf2cb',''),('Katak',810,540,'#c9e8e2',''),('Burung',810,170,'#f6e5c9','contoh')]:
 s+=f'<rect x="{x}" y="{y}" width="225" height="130" rx="20" fill="{color}" stroke="#7b9aaf" stroke-width="3"/><text x="{x+112.5}" y="{y+60}" font-size="30" font-weight="bold" text-anchor="middle">{label}</text>'
 if desc:s+=f'<text x="{x+112.5}" y="{y+98}" font-size="23" text-anchor="middle">{desc}</text>'
s+='''<text x="55" y="755" font-size="23">Gunakan hubungan yang digambar untuk menjawab soal model ini.</text><text x="55" y="795" font-size="21">Ini bukan daftar lengkap semua makanan hewan nyata.</text></g></svg>'''
(g/'hubungan-kebun.svg').write_text(s);(g/'hubungan-kebun.html').write_text('<html><body style="margin:0">'+s+'</body></html>')
subprocess.run(['/opt/google/chrome/chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1120,850','--screenshot='+str(g/'hubungan-kebun.png'),(g/'hubungan-kebun.html').as_uri()],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
