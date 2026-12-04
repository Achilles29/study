from pathlib import Path
import subprocess
p=Path(__file__).parent/'gambar';p.mkdir(exist_ok=True)
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="490" viewBox="0 0 1000 490"><rect width="1000" height="490" fill="#fffdf5"/><g font-family="DejaVu Sans, sans-serif" text-anchor="middle" fill="#173f4d"><text x="500" y="42" font-size="28" font-weight="bold">Kartu pose untuk rancangan motif</text><text x="500" y="74" font-size="17">Acuan gambar: tubuh dilihat dari depan</text>']
for i,(title,arms,hold) in enumerate([('A · Rapat','M -12 63 L -42 86 L 0 104 M 12 63 L 42 86 L 0 104',1),('B · Rentang','M -12 63 L -82 63 M 12 63 L 82 63',2),('C · Angkat','M -12 63 L -48 28 L -30 -10 M 12 63 L 48 28 L 30 -10',1)]):
 x=175+i*325
 parts.append(f'<rect x="{x-145}" y="100" width="290" height="300" rx="18" fill="#eaf4ee" stroke="#85aa9b" stroke-width="2"/><text x="{x}" y="138" font-size="25" font-weight="bold">{title}</text><g transform="translate({x},175)" fill="none" stroke="#24586b" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"><circle cx="0" cy="24" r="21" fill="#e5b78e"/><path d="M0 48 L0 122 M0 122 L-35 175 M0 122 L35 175"/><path d="{arms}"/></g><text x="{x}" y="382" font-size="22">Tahan {hold} hitungan</text>')
parts.append('<text x="500" y="438" font-size="18">Label menyatakan waktu menahan pose; perpindahan belum dihitung.</text><text x="500" y="469" font-size="17">Gambar adalah catatan rancangan, bukan panduan memaksakan jangkauan tubuh.</text></g></svg>')
svg=p/'06-kartu-pose.svg';svg.write_text(''.join(parts));out=svg.with_suffix('.png')
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1000,490',f'--screenshot={out.resolve()}',svg.resolve().as_uri()],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True)
print(out)
