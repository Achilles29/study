from pathlib import Path
import subprocess
g=Path(__file__).resolve().parent/'gambar'
page=g/'papan-jalur.html'
page.write_text('<html><body style="margin:0">'+(g/'papan-jalur.svg').read_text()+'</body></html>')
subprocess.run(['/opt/google/chrome/chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1120,770','--screenshot='+str(g/'papan-jalur.png'),page.as_uri()],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
