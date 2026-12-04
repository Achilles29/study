"""Diagram batang baru dari data rekaan, dibangun sebagai SVG lalu dirender PNG."""
from pathlib import Path
import subprocess,json,hashlib
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="720" viewBox="0 0 1200 720">','<rect width="1200" height="720" fill="#fffdf6"/>','<g font-family="Arial, sans-serif" fill="#17334d">']
def text(x,y,t,size=25,anchor='middle',weight='normal'):
 svg.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}">{t}</text>')
text(600,48,'Biji yang tiba dan mulai berkecambah',34,weight='bold')
text(600,91,'Tiga lokasi pengamatan: P, Q, dan R',26)
for x,c,label in ((315,'#2673a8','Biji tiba'),(655,'#277f65','Mulai berkecambah')):
 svg.append(f'<rect x="{x}" y="120" width="26" height="26" rx="3" fill="{c}"/>');text(x+40,141,label,25,'start')
for v in range(0,13,2):
 y=560-v*28
 svg.append(f'<line x1="120" y1="{y}" x2="1120" y2="{y}" stroke="#dbe0dc" stroke-width="2"/>');text(93,y+8,str(v),24,'end')
text(120,191,'Jumlah biji',24,'start')
svg.append('<path d="M120,210 V560 H1120" fill="none" stroke="#607588" stroke-width="3"/>')
for center,loc,arrived,sprouted in ((300,'P',10,2),(610,'Q',8,6),(920,'R',6,3)):
 for x,val,col in ((center-72,arrived,'#2673a8'),(center+9,sprouted,'#277f65')):
  top=560-val*28
  svg.append(f'<rect x="{x}" y="{top}" width="63" height="{val*28}" fill="{col}" rx="4"/>');text(x+31.5,top-12,str(val),28,weight='bold')
 text(center,604,'Lokasi '+loc,27,weight='bold')
text(600,652,'Biji sejenis tiba pada hari yang sama; hasil diperiksa 7 hari kemudian.',24)
text(600,688,'Belum berkecambah pada saat itu belum tentu mati.',23)
svg.append('</g></svg>')
f=p/'04-lokasi-biji.svg';f.write_text('\n'.join(svg))
png=f.with_suffix('.png')
r=subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--no-first-run','--force-device-scale-factor=1','--window-size=1200,720','--screenshot='+str(png.resolve()),f.resolve().as_uri()],capture_output=True,text=True)
assert r.returncode==0 and png.is_file(),r.stderr[-1000:]
print(json.dumps({'file':png.name,'sha256':hashlib.sha256(png.read_bytes()).hexdigest()}))
