from pathlib import Path
import subprocess
g=Path(__file__).resolve().parent/'gambar'
page=g/'lingkar-peran.html'
page.write_text('<html><body style="margin:0">'+(g/'lingkar-peran.svg').read_text()+'</body></html>')
subprocess.run(['/opt/google/chrome/chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1120,740','--screenshot='+str(g/'lingkar-peran.png'),page.as_uri()],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
