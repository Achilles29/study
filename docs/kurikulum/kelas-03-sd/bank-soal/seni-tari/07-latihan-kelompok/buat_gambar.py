from pathlib import Path
import subprocess
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
a=['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="570" viewBox="0 0 1080 570"><rect width="1080" height="570" fill="#fffdf5"/><g font-family="DejaVu Sans,sans-serif" fill="#173c4d"><text x="40" y="49" font-size="30" font-weight="bold">Rencana masuk tiga kelompok</text><text x="40" y="87" font-size="19">Satu kotak = satu hitungan penuh. Nomor menunjukkan hitungan yang dijalani.</text><text x="40" y="130" font-size="20">Kelompok</text><text x="210" y="130" font-size="20">Hitungan</text>']
for t in range(1,11):a.append(f'<text x="{210+(t-1)*78+35}" y="166" text-anchor="middle" font-size="23">{t}</text>')
for i,(name,begin,end,colour) in enumerate([('A',1,3,'#70a4bc'),('B',3,6,'#d9a04b'),('C',6,8,'#a699c9')]):
 y=190+i*98;a.append(f'<text x="90" y="{y+44}" font-size="30" font-weight="bold">{name}</text>')
 for t in range(1,11):
  fill=colour if begin<=t<=end else '#edf0ed'
  a.append(f'<rect x="{210+(t-1)*78}" y="{y}" width="70" height="66" rx="8" fill="{fill}" stroke="#71838a" stroke-width="1.5"/>')
  if begin<=t<=end:a.append(f'<text x="{245+(t-1)*78}" y="{y+43}" text-anchor="middle" font-size="24" font-weight="bold">{name}</text>')
a.append('<text x="40" y="514" font-size="20">Kotak berhuruf: kelompok melakukan gerak. Kotak pucat: tidak melakukan bagian gerak itu.</text><text x="40" y="548" font-size="18">A menjalani 1–3; B 3–6; C 6–8. Waktu sebelum dan sesudah blok tetap bagian dari jadwal.</text></g></svg>')
svg=p/'07-jadwal-masuk.svg';svg.write_text(''.join(a));png=svg.with_suffix('.png')
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1080,570',f'--screenshot={png.resolve()}',svg.resolve().as_uri()],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True)
print(png)
