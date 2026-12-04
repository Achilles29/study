from pathlib import Path
import subprocess
p=Path(__file__).resolve().parent/'gambar'
svg=p/'sasaran-tiga-zona.svg'
page=p/'sasaran-tiga-zona.html'
page.write_text('<html><body style="margin:0">'+svg.read_text()+'</body></html>')
subprocess.run(['/opt/google/chrome/chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1120,660','--screenshot='+str(p/'sasaran-tiga-zona.png'),page.as_uri()],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
