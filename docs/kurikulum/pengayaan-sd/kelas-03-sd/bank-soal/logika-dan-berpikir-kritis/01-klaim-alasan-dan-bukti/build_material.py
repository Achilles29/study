#!/usr/bin/env python3
"""Serialize individually authored questions; this script does not generate questions."""
import csv,hashlib,json,random,sys,re
from collections import Counter
from pathlib import Path
p=Path(sys.argv[1]).resolve();subject=p.parent.name
entries=[line.split('|') for line in (p/'naskah.txt').read_text().splitlines() if line.strip()]
assert len(entries)==100
assert all(len(row)==7 for row in entries)
assert Counter(r[0] for r in entries)=={'mudah':30,'sedang':30,'sulit':40}
assert len({' '.join(r[1].casefold().split()) for r in entries})==100
keys=list('ABCD')*25;random.Random(str(p.name)).shuffle(keys)
with (p/'impor.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['mapel','kelas','tingkat','soal','a','b','c','d','kunci','bahasan','gambar','kesulitan'])
 for i,(level,prompt,answer,w1,w2,w3,explanation) in enumerate(entries):
  assert len({answer,w1,w2,w3})==4
  wrong=[w1,w2,w3];random.Random(prompt).shuffle(wrong);choices=wrong[:];choices.insert('ABCD'.index(keys[i]),answer)
  media=list(dict.fromkeys(re.findall(r'\[GAMBAR:\s*([A-Za-z0-9._-]+)\]', ' '.join([prompt,*choices]))))
  assert all((p/'gambar'/name).is_file() for name in media),media
  assert '[GAMBAR:' not in explanation
  w.writerow([subject,'sd_3','advanced' if level=='sulit' else 'basic',prompt,*choices,keys[i],explanation,'|'.join(media),level])
print(hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest())
