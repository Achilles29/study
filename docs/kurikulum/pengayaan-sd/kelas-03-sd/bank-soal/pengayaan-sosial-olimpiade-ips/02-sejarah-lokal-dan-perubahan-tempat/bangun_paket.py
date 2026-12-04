"""Serialize naskah individual; tidak menghasilkan isi soal."""
from pathlib import Path
import csv,hashlib,json,re,subprocess,sys
p=Path(__file__).parent
helper=Path('/www/wwwroot/study/docs/kurikulum/kelas-03-sd/bank-soal/ipas/build_bank.py')
r=subprocess.run([sys.executable,str(helper),str(p),'pengayaan-sosial-olimpiade-ips','Sejarah lokal dan perubahan tempat','1'],capture_output=True,text=True)
if r.returncode:raise RuntimeError(r.stdout+r.stderr)
rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));used=[]
for n,x in enumerate(rows,1):
 names=re.findall(r'\[GAMBAR:\s*([^\]]+)\]',x['soal'])
 if len(names)>1:raise ValueError((n,names))
 if names:
  fn=names[0].strip()
  if not(p/'gambar'/fn).is_file():raise ValueError((n,fn))
  x['gambar']=fn;x['soal']=re.sub(r'\s*\[GAMBAR:',r'\n[GAMBAR:',x['soal']);used.append(n)
with(p/'impor.csv').open('w',encoding='utf-8-sig',newline='')as out:
 w=csv.DictWriter(out,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
sha=hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest();imgs={f.name:hashlib.sha256(f.read_bytes()).hexdigest()for f in(p/'gambar').glob('*.png')}
a=json.loads((p/'audit.json').read_text());a.update(sha256_csv=sha,checksum_csv=sha,sha256_images=imgs,gambar={'aset':list(imgs),'butir':used,'sumber':'SVG diagram asli,direnderPNG;inspeksi visual dicatat terpisah.'});(p/'audit.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n')
parts=['# Sejarah lokal dan perubahan tempat — Pengayaan IPS kelas 3 SD\n','1. Semester 1.\n2. Nomor 1–30 mudah, 31–60 sedang, 61–100 sulit.\n3. Semua arsip, tempat, dan tanggal kasus adalah rekaan; sumber asli dan waktu peristiwa dibedakan dari salinan.\n']
for n,x in enumerate(rows,1):
 prompt=re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'\n\n![Arsip rekaan Balai Soka akhir 2014,2019,2024; sumur tetap terlihat, jalan tanah menjadi keras, fungsi balai menjadi perpustakaan.](gambar/'+m[1].strip()+')\n',x['soal'])
 parts.extend([f'\n## {n}. {x["kesulitan"].capitalize()}\n\n{prompt}\n','\n'.join(f'{i}. **{k.upper()}.** {x[k]}'for i,k in enumerate('abcd',1)),f'\n\n**Kunci: {x["kunci"]}.** {x[x["kunci"].lower()]}\n\n**Pembahasan:** {x["bahasan"]}\n'])
(p/'soal-dan-pembahasan.md').write_text('\n'.join(parts));(p/'impor.csv.sha256').write_text(sha+'  impor.csv\n');print(json.dumps({'jumlah':len(rows),'sha256_csv':sha,'gambar':used}))
