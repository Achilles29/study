from pathlib import Path
import math,subprocess
p=Path(__file__).resolve().parent;g=p/'gambar'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="900" viewBox="0 0 1120 900"><rect width="1120" height="900" fill="#f4f8fc"/><style>text{font-family:Arial,sans-serif;fill:#17334d}.h{font-size:30px;font-weight:bold}.t{font-size:26px}.s{font-size:21px}</style><text x="45" y="53" class="h">Empat jejak getaran sumber bunyi</text><text x="45" y="91" class="s">Semua kotak mewakili selang waktu sama; sumber sejenis dan jarak rekam tetap.</text>']
for label,cy,n,amp,color in [('A',205,4,21,'#4169b2'),('B',380,8,21,'#16817c'),('C',555,4,47,'#9454ac'),('D',730,8,47,'#b46b24')]:
 s.append(f'<rect x="45" y="{cy-75}" width="1030" height="150" rx="15" fill="white"/><text x="85" y="{cy+10}" class="t">Jejak {label}</text><path d="M310 {cy}H1030" stroke="#a3b6c8" stroke-width="2"/>')
 pts=' '.join(f'{330+690*i/480:.2f},{cy-amp*math.sin(2*math.pi*n*i/480):.2f}' for i in range(481))
 s.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="4"/><path d="M330 {cy-62}V{cy+62} M1020 {cy-62}V{cy+62}" stroke="#becbd8" stroke-width="2"/>')
s.append('<text x="45" y="845" class="s">Banyak getaran dalam waktu sama → tinggi nada. Besar simpangan → kuat getaran.</text><text x="45" y="878" class="s">Skema diperbesar untuk dibaca; bukan satuan Hz atau batas aman keras bunyi.</text></svg>')
(g/'jejak-getaran.svg').write_text(''.join(s));(g/'jejak-getaran.html').write_text('<html><body style="margin:0">'+''.join(s)+'</body></html>')
subprocess.run(['/opt/google/chrome/chrome','--headless','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1120,900','--screenshot='+str(g/'jejak-getaran.png'),(g/'jejak-getaran.html').as_uri()],check=True,capture_output=True)
