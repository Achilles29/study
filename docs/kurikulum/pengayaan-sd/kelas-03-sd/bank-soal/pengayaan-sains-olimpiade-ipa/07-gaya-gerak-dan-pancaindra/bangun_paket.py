"""Serialize sumber butir yang ditulis satu per satu, lalu tautkan media lokal."""
from pathlib import Path
import csv,hashlib,json,re,subprocess,sys
p=Path(__file__).parent
helper=Path('/www/wwwroot/study/docs/kurikulum/kelas-03-sd/bank-soal/ipas/build_bank.py')
r=subprocess.run([sys.executable,str(helper),str(p),'pengayaan-sains-olimpiade-ipa','Gaya, gerak, dan pancaindra','2'],capture_output=True,text=True)
if r.returncode:raise RuntimeError(r.stdout+r.stderr)
rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')))
used=[]
for n,x in enumerate(rows,1):
 matches=re.findall(r'\[GAMBAR:\s*([^\]]+)\]',x['soal'])
 if len(matches)>1:raise ValueError(('multiple-images',n))
 if matches:
  fn=matches[0].strip()
  if not (p/'gambar'/fn).is_file():raise ValueError(('missing',n,fn))
  x['gambar']=fn;x['soal']=re.sub(r'\s*\[GAMBAR:',r'\n[GAMBAR:',x['soal']);used.append(n)
with (p/'impor.csv').open('w',encoding='utf-8-sig',newline='') as out:
 w=csv.DictWriter(out,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
sha=hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest()
audit=json.loads((p/'audit.json').read_text());audit.update(checksum_csv=sha,sha256_csv=sha,gambar={'jumlah_aset_png':len({x['gambar'] for x in rows if x['gambar']}),'butir':used,'sumber':'Dua diagram SVG baru dirender menjadi PNG; pemeriksaan visual dicatat setelah benar-benar dilakukan.'})
(p/'audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
alt={'07-data-percobaan.png':'Empat uji: P ringan/pelan/halus4; Q ringan/kuat/halus7; R berat/pelan/halus2; S berat/kuat/kasar3.', '07-grafik-posisi.png':'Grafik posisi pada detik0/1/2/3: P1/3/6/10 dan Q2/5/8/11 petak.'}
parts=['# Gaya, gerak, dan pancaindra — Pengayaan IPA kelas 3 SD\n','1. Semester 2.\n2. Nomor 1–30 mudah, 31–60 sedang, 61–100 sulit.\n3. Gaya dibandingkan secara kualitatif. Angka mengukur posisi, waktu, dan catatan uji; aturan animasi diberikan lengkap dan bukan rumus gaya nyata.\n']
for n,x in enumerate(rows,1):
 prompt=re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'\n\n!['+alt[m[1].strip()]+'](gambar/'+m[1].strip()+')\n',x['soal'])
 parts.extend([f'\n## {n}. {x["kesulitan"].capitalize()}\n\n{prompt}\n','\n'.join(f'{i}. **{k.upper()}.** {x[k]}' for i,k in enumerate('abcd',1)),f'\n\n**Kunci: {x["kunci"]}.** {x[x["kunci"].lower()]}\n\n**Pembahasan:** {x["bahasan"]}\n'])
(p/'soal-dan-pembahasan.md').write_text('\n'.join(parts))
print(json.dumps({'rows':100,'image_rows':used,'sha256_csv':sha}))
