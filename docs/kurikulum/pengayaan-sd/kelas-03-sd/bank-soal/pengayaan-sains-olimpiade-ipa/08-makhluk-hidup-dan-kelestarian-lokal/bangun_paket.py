"""Serialize sumber individual dan media lokal; tidak membuat isi soal otomatis."""
from pathlib import Path
import csv,hashlib,json,re,subprocess,sys
p=Path(__file__).parent
helper=Path('/www/wwwroot/study/docs/kurikulum/kelas-03-sd/bank-soal/ipas/build_bank.py')
run=subprocess.run([sys.executable,str(helper),str(p),'pengayaan-sains-olimpiade-ipa','Makhluk hidup dan kelestarian lokal','2'],capture_output=True,text=True)
if run.returncode:raise RuntimeError(run.stdout+run.stderr)
rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));used=[]
for n,x in enumerate(rows,1):
 names=re.findall(r'\[GAMBAR:\s*([^\]]+)\]',x['soal'])
 if len(names)>1:raise ValueError(('images',n))
 if names:
  fn=names[0].strip()
  if not (p/'gambar'/fn).is_file():raise ValueError(('missing',n,fn))
  x['gambar']=fn;x['soal']=re.sub(r'\s*\[GAMBAR:',r'\n[GAMBAR:',x['soal']);used.append(n)
with (p/'impor.csv').open('w',encoding='utf-8-sig',newline='')as out:
 w=csv.DictWriter(out,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
sha=hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest();ims={f.name:hashlib.sha256(f.read_bytes()).hexdigest()for f in sorted((p/'gambar').glob('*.png'))}
a=json.loads((p/'audit.json').read_text());a.update(sha256_csv=sha,checksum_csv=sha,sha256_images=ims,gambar={'jumlah_aset_png':len(ims),'butir':used,'sumber':'Tiga diagram SVG asli dirender PNG; pembacaan visual dicatat terpisah.'});(p/'audit.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n')
alt={'08-petak-semak.png':'Denah3×3;semak awal pada baris1kolom1,baris1kolom2,baris2kolom3.','08-sesi-pengamatan.png':'Cerah:pagi1sesi×2kunjungan,sore3×8.Hujan:pagi3×3,sore1×9.','08-penghubung-habitat.png':'Pilihan biaya A–B1,C–D1,A–C2,B–D2,A–D4,B–C4;garis bersilangan bukan simpul.'}
parts=['# Makhluk hidup dan kelestarian lokal — Pengayaan IPA kelas 3 SD\n','1. Semester 2.\n2. Nomor1–30 mudah,31–60 sedang,61–100 sulit.\n3. Dukungan habitat,kalender,angka biaya,dan batas kondisi disediakan sebagai data atau model;tidak menjadi ukuran kebutuhan universal atau ramalan populasi nyata.\n']
for n,x in enumerate(rows,1):
 prompt=re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'\n\n!['+alt[m[1].strip()]+'](gambar/'+m[1].strip()+')\n',x['soal'])
 parts.extend([f'\n## {n}. {x["kesulitan"].capitalize()}\n\n{prompt}\n','\n'.join(f'{i}. **{k.upper()}.** {x[k]}'for i,k in enumerate('abcd',1)),f'\n\n**Kunci: {x["kunci"]}.** {x[x["kunci"].lower()]}\n\n**Pembahasan:** {x["bahasan"]}\n'])
(p/'soal-dan-pembahasan.md').write_text('\n'.join(parts))
print(json.dumps({'jumlah':len(rows),'gambar':used,'sha256_csv':sha}))
