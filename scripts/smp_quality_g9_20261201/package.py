"""Export Grade7 packages with deterministic options, manifests, and draft reviews."""
from pathlib import Path
import csv,json,re,hashlib,random,collections,shutil,sys
ROOT=Path(__file__).resolve().parents[2];HEADERS=['mapel','kelas','tingkat','soal','a','b','c','d','kunci','bahasan','gambar','kesulitan']
MASTER_CODES={'pendidikan-pancasila':'ppkn','pjok':'penjaskes','informatika':'tik','koding-dan-kecerdasan-artifisial':'koding-ka'}
PROGRESS=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
from core import destination,S8,S9
def export(g,subject,n,items,notes):
 assert len(items)==100 and collections.Counter(x['difficulty']for x in items)=={'mudah':30,'sedang':30,'sulit':40}
 p=destination(g,subject,n);assert not(p/'import-receipt.json').exists(),'Published packages are frozen';p.mkdir(parents=True,exist_ok=True);rng=random.Random(str(p.relative_to(ROOT)));rows=[];provenance=[];manifest={}
 for number,item in enumerate(sorted(items,key=lambda x:['mudah','sedang','sulit'].index(x['difficulty'])),1):
  if'existing'in item:
   q=item['existing'];opts=[o['option_text']for o in q['options']];correct=next(i for i,o in enumerate(q['options'])if int(o['is_correct']));prompt=q['prompt'];why=q['explanation'];band=q['scope_difficulty'];image=json.loads(q['image_json'])if q['image_json']else None;names=[]
   if image:
    for index,im in enumerate([image]+image.get('additional_images',[]),1):
     assert im['mime_type']in['image/png','image/jpeg'];ext='png'if im['mime_type']=='image/png'else'jpg';name=f'{number:03d}-{index}.{ext}';target=p/'gambar'/name;target.parent.mkdir(exist_ok=True);src=Path('/www/study-private/lesson-images')/im['storage_key'];assert hashlib.sha256(src.read_bytes()).hexdigest()==im['sha256'];shutil.copyfile(src,target);names.append(name);manifest[name]=im['sha256']
    if image.get('text_markers_version')==1:
     def markers(t):return re.sub(r'\[GAMBAR:(\d+)\]',lambda m:'[GAMBAR: '+names[int(m[1])-1]+']',t)
     prompt=markers(prompt);opts=list(map(markers,opts))
  else:
   prompt=item['prompt'];opts=item['wrong'].copy();rng.shuffle(opts);correct=rng.randrange(4);opts.insert(correct,item['answer']);why=item['explanation'];band='advanced'if item['difficulty']=='sulit'else'basic';names=[]
   for name,src in item.get('new_images',{}).items():
    target=p/'gambar'/name;target.parent.mkdir(exist_ok=True);shutil.copyfile(src,target);names.append(name);manifest[name]=hashlib.sha256(target.read_bytes()).hexdigest()
  rows.append(dict(zip(HEADERS,[MASTER_CODES.get(subject,subject),f'smp_{g}',band,prompt,*opts,'ABCD'[correct],why,'|'.join(names),item['difficulty']])));provenance.append({'number':number,**{('source_number'if k=='number'else k):v for k,v in item['source'].items()}})
 assert len({r['soal']for r in rows})==100
 with(p/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=HEADERS);w.writeheader();w.writerows(rows)
 if (p/'gambar').exists():
  for old in (p/'gambar').iterdir():
   if old.is_file()and old.name not in manifest:old.unlink()
 title=next(r['materi']for r in(S8 if g==8 else S9)if r['mapel']==subject and int(r['nomor_materi'])==n)
 md=[f'# {title} — kelas {g} SMP','']
 def media(t):return re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'\n\n![Ilustrasi soal](gambar/'+m[1].strip()+')\n\n',t)
 for number,r in enumerate(rows,1):
  md += [f"## {number}. {r['kesulitan'].capitalize()}",'',media(r['soal']),'']+[f'{k.upper()}. {media(r[k])}'for k in'abcd']+['',f"**Kunci: {r['kunci']}.** {r['bahasan']}",'']
 (p/'SOAL-DAN-PEMBAHASAN.md').write_text('\n'.join(md));digest=hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest()
 review={'status':'draf_kurasi','date':'2026-12-01','sha256_csv':digest,'sha256_images':manifest,'rows':100,'difficulty':{'mudah':30,'sedang':30,'sulit':40},'coverage_notes':notes,'new_items':sum('existing'not in x for x in items),'shared_items':sum('existing'in x for x in items),'semantic_review_completed':False}
 (p/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n');(p/'ASAL-BUTIR.json').write_text(json.dumps(provenance,ensure_ascii=False,indent=2)+'\n');(p/'impor.csv.sha256').write_text(digest+'  impor.csv\n')
 print(json.dumps({'subject':subject,'material':n,'questions':100,'new':review['new_items'],'shared':review['shared_items']},ensure_ascii=False));return p

