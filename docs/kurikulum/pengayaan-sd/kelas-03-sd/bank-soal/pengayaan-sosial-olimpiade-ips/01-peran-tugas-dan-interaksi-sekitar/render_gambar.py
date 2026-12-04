"""Render SVG asli tanpa mengubah naskah soal; Chrome dibutuhkan."""
from pathlib import Path
import subprocess,tempfile
p=Path(__file__).resolve().parent
svg=(p/'gambar/01-ketersediaan-penjelasan.svg').read_text()
with tempfile.TemporaryDirectory(prefix='ips01-render-')as d:
 wrapper=Path(d)/'diagram.html'
 wrapper.write_text('<html><head><style>html,body{margin:0;padding:0;width:1200px;height:700px;overflow:hidden}svg{display:block}</style></head><body>'+svg+'</body></html>')
 subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--screenshot='+str(p/'gambar/01-ketersediaan-penjelasan.png'),'--window-size=1200,700','--force-device-scale-factor=1',wrapper.as_uri()],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True)
