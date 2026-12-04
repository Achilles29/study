from pathlib import Path
import subprocess
g=Path(__file__).resolve().parent/'gambar'
for name,size in [('alur-cuci-tangan',(1120,760)),('pojok-pilah',(1120,650))]:
 page=g/(name+'.html')
 page.write_text('<html><body style="margin:0">'+(g/(name+'.svg')).read_text()+'</body></html>')
 subprocess.run(['/opt/google/chrome/chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size='+str(size[0])+','+str(size[1]),'--screenshot='+str(g/(name+'.png')),page.as_uri()],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
