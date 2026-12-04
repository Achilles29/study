from pathlib import Path
import subprocess,tempfile
p=Path(__file__).parent
svg=(p/'gambar/variasi-jalur.svg').read_text()
with tempfile.TemporaryDirectory(prefix='sd2_pjok01_')as d:
 f=Path(d)/'jalur.html';f.write_text('<html><head><meta charset="utf-8"><style>html,body{margin:0;padding:0;width:1120px;height:680px;overflow:hidden}svg{display:block}</style></head><body>'+svg+'</body></html>')
 subprocess.run(['/opt/google/chrome/chrome','--headless','--no-sandbox','--disable-gpu','--force-device-scale-factor=1','--hide-scrollbars','--no-pdf-header-footer','--window-size=1120,680','--screenshot='+str((p/'gambar/variasi-jalur.png').resolve()),f.as_uri()],check=True,capture_output=True)
