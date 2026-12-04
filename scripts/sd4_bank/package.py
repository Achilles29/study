"""Package reviewed Phase B bank items and new authored items without cloning shared questions."""
from pathlib import Path
import csv,json,re,hashlib,random,collections,shutil,sys
ROOT=Path(__file__).resolve().parents[2];HEADERS=['mapel','kelas','tingkat','soal','a','b','c','d','kunci','bahasan','gambar','kesulitan']
MASTER_CODES={'pendidikan-pancasila':'ppkn','pjok':'penjaskes'}
DB=None
PROGRESS=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
def destination(subject,n):return ROOT/next(r['folder']for r in PROGRESS if r['kelas']=='kelas-04-sd'and r['mapel']==subject and int(r['nomor_materi'])==n)
def source(folder):
 global DB
 if DB is None:
  with open('/tmp/sd3-current-bank-sd14.json')as f:DB={int(q['id']):q for q in json.load(f)}
 p=ROOT/folder;review=json.loads((p/'review.json').read_text());receipt=json.loads((p/'import-receipt.json').read_text())if(p/'import-receipt.json').exists()else review.get('import',{})
 ids=receipt.get('question_ids');assert ids and len(ids)==100,(p,receipt.keys())
 out=[]
 for i,ident in enumerate(ids,1):
  q=DB[int(ident)];assert q['status']=='published';out.append({'existing':q,'difficulty':{'easy':'mudah','medium':'sedang','hard':'sulit'}[q['question_difficulty']],'source':{'folder':str(p.relative_to(ROOT)),'number':i,'question_id':int(ident),'fingerprint':q['fingerprint'],'content_version':int(q['content_version'])}})
 return out

def take(items,counts,prefer=None):
 out=[]
 for level,n in zip(['mudah','sedang','sulit'],counts):
  pool=[x for x in items if x['difficulty']==level]
  if prefer:pool=sorted(pool,key=prefer,reverse=True)
  assert len(pool)>=n,(level,n,len(pool));out+=pool[:n]
 return out

def authored(lines):
 out=[]
 for lineno,line in enumerate(lines.strip().splitlines(),1):
  if not line.strip()or line.startswith('#'):continue
  parts=line.strip().split('|');assert len(parts)==7,(lineno,parts)
  level,prompt,answer,b,c,d,why=parts;assert level in['mudah','sedang','sulit'];assert len({answer,b,c,d})==4
  out.append({'difficulty':level,'prompt':prompt,'answer':answer,'wrong':[b,c,d],'explanation':why,'source':{'kind':'baru','manually_authored':True}})
 return out

def export(subject,n,items,notes):
 assert len(items)==100 and collections.Counter(x['difficulty']for x in items)=={'mudah':30,'sedang':30,'sulit':40}
 p=destination(subject,n);assert not(p/'import-receipt.json').exists(),'Published packages are frozen';p.mkdir(parents=True,exist_ok=True);rng=random.Random(str(p.relative_to(ROOT)));rows=[];provenance=[];manifest={}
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
  rows.append(dict(zip(HEADERS,[MASTER_CODES.get(subject,subject),'sd_4',band,prompt,*opts,'ABCD'[correct],why,'|'.join(names),item['difficulty']])));provenance.append({'number':number,**item['source']})
 assert len({r['soal']for r in rows})==100
 with(p/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=HEADERS);w.writeheader();w.writerows(rows)
 md=[f'# {p.name.split("-",1)[1].replace("-"," ").capitalize()} — kelas 4 SD','']
 def media(t):return re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'\n\n![Ilustrasi soal](gambar/'+m[1].strip()+')\n\n',t)
 for number,r in enumerate(rows,1):
  md += [f"## {number}. {r['kesulitan'].capitalize()}",'',media(r['soal']),'']+[f'{k.upper()}. {media(r[k])}'for k in'abcd']+['',f"**Kunci: {r['kunci']}.** {r['bahasan']}",'']
 (p/'SOAL-DAN-PEMBAHASAN.md').write_text('\n'.join(md));digest=hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest()
 review={'status':'draf_kurasi','date':'2026-11-17','sha256_csv':digest,'sha256_images':manifest,'rows':100,'difficulty':{'mudah':30,'sedang':30,'sulit':40},'coverage_notes':notes,'new_items':sum('existing'not in x for x in items),'shared_phase_b_items':sum('existing'in x for x in items),'semantic_review_completed':False}
 (p/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n');(p/'ASAL-BUTIR.json').write_text(json.dumps(provenance,ensure_ascii=False,indent=2)+'\n');(p/'impor.csv.sha256').write_text(digest+'  impor.csv\n')
 print(json.dumps({'subject':subject,'material':n,'questions':100,'new':review['new_items'],'shared':review['shared_phase_b_items']},ensure_ascii=False));return p

def casefile(path,audio=False):
 items=[];context=None;case=0
 for lineno,line in enumerate(Path(path).read_text().splitlines(),1):
  if not line.strip()or line.startswith('#'):continue
  if line.startswith('@ '):context=line[2:].strip();case+=1;continue
  assert context,(path,lineno,'missing passage')
  item=authored(line)[0];item['source'].update(case=case,line=lineno,file=str(Path(path).relative_to(ROOT)))
  if audio:item['story']=context
  else:item['prompt']=context+'\n\n'+item['prompt']
  items.append(item)
 return items
