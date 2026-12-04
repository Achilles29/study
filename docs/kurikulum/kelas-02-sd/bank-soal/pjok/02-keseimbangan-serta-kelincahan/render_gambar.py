from pathlib import Path
import subprocess,tempfile
p=Path(__file__).resolve().parent
for name,w,h in [('jejak-tumpuan',1120,650),('kartu-tumpuan',1140,570)]:
 svg=(p/'gambar'/(name+'.svg')).read_text()
 with tempfile.TemporaryDirectory(prefix='sd2_pjok02_')as d:
  f=Path(d)/'image.html';f.write_text('<html><head><meta charset="utf-8"><style>html,body{margin:0;padding:0;overflow:hidden}svg{display:block}</style></head><body>'+svg+'</body></html>')
  subprocess.run(['/opt/google/chrome/chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size='+str(w)+','+str(h),'--screenshot='+str(p/'gambar'/(name+'.png')),f.as_uri()],check=True,capture_output=True)
