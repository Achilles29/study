from core import *
import random,re,shutil
from collections import Counter

HEADERS=['mapel','kelas','tingkat','soal','a','b','c','d','kunci','bahasan','gambar','kesulitan']
def build(s,n):
 p=destination(s,n);assert not(p/'import-receipt.json').exists(),'Published material is frozen'
 items=read_draft(s,n);assert len(items)==100
 assert Counter(x['difficulty']for x in items)=={'mudah':30,'sedang':30,'sulit':40}
 assert len({re.sub(r'\s+',' ',x['prompt']).strip().casefold()for x in items})==100
 for q in items:
  assert len(set([q['answer'],*q['wrong']]))==4 and len(q['explanation'])>=25
  assert not re.search(r'Dengarkan:|Dini bercerita:|PLACEHOLDER|\{\w+\}',q['prompt'])
 p.mkdir(parents=True,exist_ok=True);rng=random.Random(f'{s}-{n}-20261202');keys=list(range(4))*25;rng.shuffle(keys);rows=[]
 images={}
 for q,key in zip(items,keys):
  opts=q['wrong'].copy();rng.shuffle(opts);opts.insert(key,q['answer'])
  names=re.findall(r'\[GAMBAR:\s*([^\]]+)\]',q['prompt']+' '.join(opts))
  for name in names:
   assert re.fullmatch(r'[a-z0-9-]+\.png',name)
   src=HERE/'images'/name;target=p/'gambar'/name;target.parent.mkdir(exist_ok=True);shutil.copyfile(src,target);images[name]=digest(target)
  rows.append(dict(zip(HEADERS,[{'pjok':'penjaskes','informatika':'tik','koding-dan-kecerdasan-artifisial':'koding-ka'}[s],'smp_9','advanced'if q['difficulty']=='sulit'else'basic',q['prompt'],*opts,'ABCD'[key],q['explanation'],'|'.join(dict.fromkeys(names)),q['difficulty']])))
 with(p/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:
  w=csv.DictWriter(f,fieldnames=HEADERS);w.writeheader();w.writerows(rows)
 title=next(r['materi']for r in SCOPE if r['mapel']==s and int(r['nomor_materi'])==n)
 text=[f'# {title} — kelas 9 SMP','']
 def media(t):return re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'\n\n![Ilustrasi data](gambar/'+m[1]+')\n\n',t)
 for i,r in enumerate(rows,1):text.extend([f"## {i}. {r['kesulitan'].capitalize()}",'',media(r['soal']),'',*[f'{k.upper()}. {media(r[k])}'for k in'abcd'],'',f"**Kunci: {r['kunci']}.** {r['bahasan']}",''])
 (p/'SOAL-DAN-PEMBAHASAN.md').write_text('\n'.join(text))
 sha=digest(p/'impor.csv');(p/'impor.csv.sha256').write_text(sha+'  impor.csv\n')
 src=draft_path(s,n)
 save(p/'AUTHORING.json',items)
 save(p/'ASAL-BUTIR.json',[dict(number=i,kind='original',source_file=str(src.relative_to(ROOT)),source_sha256=digest(src),source_line=q['source_line'])for i,q in enumerate(items,1)])
 save(p/'review.json',dict(status='draf_kurasi',date='2026-12-04',sha256_csv=sha,sha256_images=images,rows=100,difficulty={'mudah':30,'sedang':30,'sulit':40},new_items=100,shared_items=0,semantic_review_completed=False,limits=['Label sulit merupakan penilaian editorial; belum dikalibrasi peserta olimpiade.','Soal pilihan ganda mendampingi, bukan menggantikan praktik, tulisan, atau presentasi.','Sebagian soal berbagi stimulus sebagai testlet; pertanyaan dan kunci tiap butir tetap diperiksa.']))
 print(s,n,'exported100')
if __name__=='__main__':
 import sys
 build(sys.argv[1],int(sys.argv[2]))
