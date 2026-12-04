from pathlib import Path
import html,subprocess
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="740" viewBox="0 0 1200 740"><defs><marker id="a" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto"><path d="M0 0 L10 4 L0 8 Z" fill="#237b91"/></marker></defs><rect width="1200" height="740" fill="#f9faf4"/>']
def txt(x,y,s,size=25,color='#153b48',anchor='middle',bold=False):parts.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{"bold" if bold else "normal"}">{html.escape(s)}</text>')
def box(x,y,w,h,s):parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#dceef0" stroke="#237b91" stroke-width="2"/>');txt(x+w/2,y+h/2+9,s,28,bold=True)
def arrow(x1,y1,x2,y2):parts.append(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="#237b91" stroke-width="4" fill="none" marker-end="url(#a)"/>')
txt(600,55,'Dua tahap perubahan energi',34,bold=True);txt(600,95,'Contoh model: semua angka memakai satuan energi yang sama',22)
box(210,200,230,95,'GENERATOR');box(700,200,210,95,'MOTOR')
arrow(35,245,205,245);txt(115,173,'Gerak masuk',22);txt(115,205,'20',29,bold=True)
arrow(445,245,695,245);txt(565,195,'Listrik 12',27,bold=True)
arrow(915,245,1160,245);txt(1045,195,'Gerak 7',27,bold=True)
arrow(325,300,325,475);txt(325,515,'Panas 8',29,'#ae5b23',bold=True)
arrow(765,300,765,475);txt(765,515,'Panas 4',29,'#ae5b23',bold=True)
arrow(860,300,1040,475);txt(1040,515,'Bunyi 1',29,'#6b5494',bold=True)
txt(600,615,'Panah menunjukkan aliran energi; posisi gambar bukan ukuran jarak.',21)
txt(600,655,'Tidak ada penyimpanan atau keluaran lain pada model ini.',21)
parts.append('</svg>');s=''.join(parts);(p/'06-alur-energi.svg').write_text(s);subprocess.run(['/usr/bin/google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--screenshot='+str((p/'06-alur-energi.png').resolve()),'--window-size=1200,740','--force-device-scale-factor=1',(p/'06-alur-energi.svg').resolve().as_uri()],check=True,capture_output=True)
