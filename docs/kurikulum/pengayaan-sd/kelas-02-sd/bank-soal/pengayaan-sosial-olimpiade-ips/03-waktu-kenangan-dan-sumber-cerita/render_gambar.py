from pathlib import Path
import subprocess
p=Path(__file__).resolve().parent;g=p/'gambar';g.mkdir(exist_ok=True)
def render(name,svg,w,h):
 (g/(name+'.svg')).write_text(svg);(g/(name+'.html')).write_text('<html><body style="margin:0">'+svg+'</body></html>')
 subprocess.run(['/opt/google/chrome/chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={w},{h}','--screenshot='+str(g/(name+'.png')),(g/(name+'.html')).as_uri()],check=True,capture_output=True)
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="900"><rect width="1120" height="900" fill="#f6f8fc"/><style>text{font-family:Arial,sans-serif;fill:#243650}.h{font-size:31px;font-weight:bold}.t{font-size:25px}.s{font-size:21px}</style><text x="45" y="62" class="h">Tiga jejak ruang baca</text><text x="45" y="105" class="s">Semua peristiwa rekaan. Tanggal ditulis untuk satu minggu contoh.</text>']
rows=[('A','Senin, 3 Mei','Catatan pengamatan','Pagi ini papan nama belum terpasang.','#e5edff'),('B','Rabu, 5 Mei','Keterangan foto','Saat difoto, papan nama sudah terpasang.','#e1f3eb'),('C','Jumat, 7 Mei','Surat','Papan nama dipasang pada Selasa, 4 Mei.','#fff0d8')]
for k,(label,date,kind,content,col)in enumerate(rows):
 y=150+k*205
 s.append(f'<rect x="45" y="{y}" width="1030" height="175" rx="18" fill="{col}" stroke="#a8b8cf" stroke-width="2"/><text x="75" y="{y+42}" class="t">Kartu {label} • {date}</text><text x="75" y="{y+84}" class="t">{kind}</text><text x="75" y="{y+130}" class="s">{content}</text>')
s.append('<text x="45" y="825" class="s">Tanggal kartu dapat berbeda dari tanggal peristiwa yang diceritakannya.</text><text x="45" y="865" class="s">Bandingkan isi dan asal catatan, bukan hanya jumlah kartu.</text></svg>')
render('tiga-jejak',''.join(s),1120,900)
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="860"><rect width="1120" height="860" fill="#f6f8fc"/><style>text{font-family:Arial,sans-serif;fill:#243650}.h{font-size:31px;font-weight:bold}.t{font-size:25px}.s{font-size:21px}</style><text x="45" y="62" class="h">Dua rekaman sudut ruang yang sama</text><text x="45" y="105" class="s">Model gambar rekaan; isi terlihat berbeda, sudut pandang dan bingkai sama.</text>']
for x,date,n in [(45,'Senin pagi',2),(580,'Kamis pagi',3)]:
 s.append(f'<rect x="{x}" y="155" width="495" height="460" rx="18" fill="#e5edff" stroke="#a8b8cf" stroke-width="2"/><text x="{x+30}" y="202" class="t">{date}</text><rect x="{x+40}" y="240" width="410" height="320" fill="white" stroke="#b3bfd0" stroke-width="2"/><path d="M{x+60} 500H{x+430}" stroke="#a8b8cf" stroke-width="3"/>')
 for k in range(n):
  xx=x+90+k*120
  s.append(f'<rect x="{xx}" y="415" width="70" height="80" fill="#f0bd80" stroke="#9e7749" stroke-width="2"/><path d="M{xx+35} 415V340M{xx+35} 375L{xx+10} 355M{xx+35} 370L{xx+60} 345" stroke="#448c6b" stroke-width="5" fill="none"/>')
 s.append(f'<text x="{x+30}" y="595" class="s">Tampak {n} pot pada bagian yang direkam.</text>')
s.append('<text x="45" y="690" class="s">Gambar hanya memberi keadaan saat direkam, bukan semua kejadian di antaranya.</text><text x="45" y="735" class="s">Pot tidak diberi nomor identitas; jumlah yang sama belum memastikan pot yang sama.</text><text x="45" y="780" class="s">Di luar bingkai tidak ditampilkan. Jangan menambah keterangan tanpa petunjuk.</text></svg>')
render('dua-rekaman',''.join(s),1120,860)
