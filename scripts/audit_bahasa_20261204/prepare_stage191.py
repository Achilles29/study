"""Seal mixed editorial dispositions with verified audio and retained images."""
from pathlib import Path
from collections import Counter
import csv,json,re,hashlib,shutil
from PIL import Image,ImageChops
H=Path(__file__).resolve().parent;ROOT=H.parents[1];BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204';S=H/'stage-191';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/pengayaan-sains-olimpiade-ipa/07-gaya-dan-gerak-benda';F=ROOT/folder
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv');assert packet['exact_published_matches']==100 and not packet['unmatched_numbers'] and len(set(packet['ids']))==100
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=F/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);rows=list(reader);headers=reader.fieldnames
draft={}
for l in(H/'science2-07.txt').read_text().splitlines():
 v=l.split('|');assert len(v)==6;n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert n not in draft and len(wrongs)==3 and len(set([answer,*wrongs]))==4
 draft[n]=dict(skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why)
retain={}
for l in(H/'science2-07-retain.txt').read_text().splitlines():
 n,note=l.split('|');n=int(n);assert n not in retain and len(note)>30;retain[n]=note
assert len(draft)==75 and len(retain)==25 and not(draft.keys()&retain.keys())and draft.keys()|retain.keys()==set(range(1,101))
manifest=json.loads((S/'MEDIA-SOURCE.json').read_text());native=json.loads((S/'MEDIA-NATIVE.json').read_text());design=json.loads((S/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='191'and manifest['folder']==folder and native['manifest_sha256']==sha(S/'MEDIA-SOURCE.json')
assert set(manifest['files'])==set(native['files'])=={x['file']for x in design['cards'].values()}
assert set(map(int,design['cards']))=={6,11,17,23,30,32,37,44,50,61,76,95}
for name,h in manifest['files'].items():
 src=F/'gambar'/name;im=native['files'][name];private=Path('/www/study-private/lesson-images')/im['storage_key'];assert sha(src)==h and sha(private)==im['sha256'] and im['original_name']==name
 x=Image.open(src).convert('RGB');y=Image.open(private).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox() is None
entries=[];newrows=[];slots=[];retained=[];media=[];detached=[];detach={6,11,17,23,30,32,37,44,50,61,76,95}
for n,(r,ident)in enumerate(zip(rows,packet['ids']),1):
 q=qs[ident];assert q['status']=='published'and q['rights_status']=='owned' and len(q['scopes'])==1 and q['scopes'][0]['grade']=='sd_2' and q['scopes'][0]['subject']=='pengayaan-sains-olimpiade-ipa'
 names=r['gambar'].split('|')if r['gambar']else[]
 canonical=lambda t:re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'[GAMBAR:'+str(int(m[1])if m[1].strip().isdigit()else names.index(m[1].strip())+1)+']',t.strip())
 assert q['prompt']==canonical(r['soal'])and q['explanation']==r['bahasan'].strip() and bool(names)==bool(q['image_json'])
 assert [o['option_text']for o in q['options']]==[canonical(r[c])for c in'abcd']
 correct='ABCD'.index(r['kunci']);assert int(q['options'][correct]['is_correct'])==1 and r['kesulitan']==('mudah' if n<=30 else 'sedang' if n<=60 else 'sulit')
 if names:
  assert len(names)==1
  im=json.loads(q['image_json']);src=F/'gambar'/names[0];private=Path('/www/study-private/lesson-images')/im['storage_key'];assert im['original_name']==names[0] and sha(private)==im['sha256']
  x=Image.open(src).convert('RGB');y=Image.open(private).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox() is None
  (detached if n in detach else media).append(dict(number=n,id=ident,source=names[0],source_sha256=sha(src),native_sha256=sha(private),pixels_match=True,disposition="replaced_with_paper_symbols" if n in detach else "kept"))
 nr=r.copy()
 if n in retain:
  assert not names or (len(names)==1 and n not in detach)
  e=dict(id=ident,number=n,action='retain',competency='Gaya dan gerak benda: dorong, tarik, perubahan gerak/bentuk, gesekan dan bukti',old=q,new_prompt=q['prompt'],new_options=[o['option_text']for o in q['options']],new_explanation=q['explanation'],correct=correct,keep_image=bool(names),reason=retain[n])
  retained.append(dict(number=n,id=ident,correct=r['kunci'],answer=r['abcd'[correct]],reason=retain[n],original_content_sha256=hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()))
  nr.update(soal=e['new_prompt'],bahasan=e['new_explanation'])
  for c,txt in zip('abcd',e['new_options']):nr[c]=txt
 else:
  a=draft[n];options=a['wrong'].copy();options.insert(correct,a['answer']);assert len(set(options))==4
  e=dict(id=ident,number=n,action='revise',competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=bool(names) and n not in detach,reason='Redaksi alami, dorong/tarik, gerak, bentuk dan batas bukti.')
  new_card=design['cards'].get(str(n));assert not (names and new_card and n not in detach) and bool((names and n not in detach) or new_card)==('[GAMBAR:1]' in a['prompt']) and (not new_card or new_card['answer']==a['answer'])
  if new_card:
   name=new_card['file'];e['new_image']=native['files'][name];e['new_image_source_sha256']=manifest['files'][name]
  nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=new_card['file'] if new_card else r['gambar'])
  for c,txt in zip('abcd',options):nr[c]=txt
 entries.append(e);newrows.append(nr);slots.append(dict(number=n,difficulty=r['kesulitan'],action=e['action'],image=bool(nr['gambar'])))
assert len({e['new_prompt']for e in entries})==100 and {m['number']for m in media}==set() and {m['number']for m in detached}==detach
save(S/'ORDERING.json',dict(source_row_order_retained=True,slots=slots))
save(S/'REVIEW-RETAINED.json',dict(status='editorially_reviewed_no_mutation',count=len(retained),records=retained))
save(S/'MEDIA-RETAINED.json',dict(status='original_image_read_and_native_pixels_matched',count=len(media),records=media,visual='Twelve original position/time diagram references replaced with static educational shape and descriptive concept diagrams.'))
save(S/'MEDIA-DETACHED.json',dict(status='original_images_read_and_preserved_new_references_replace',count=len(detached),records=detached,reason='Replace old position/time diagram with common-object and shape-change illustrations; historical files preserved.'))
for f in F.iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-191-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='191',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in F.iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(H/'science2-07.txt'),retained_notes_sha256=sha(H/'science2-07-retain.txt'),retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),ordering_sha256=sha(S/'ORDERING.json'),questions=100,retained_media_sha256=sha(S/'MEDIA-RETAINED.json'),detached_media_sha256=sha(S/'MEDIA-DETACHED.json'),media_source_sha256=sha(S/'MEDIA-SOURCE.json'),media_native_sha256=sha(S/'MEDIA-NATIVE.json'),media_design_sha256=sha(S/'MEDIA-DESIGN.json'),entries=entries)
save(S/'PLAN.json',plan)
with(S/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)















review=dict(status='reviewed_with_limits',plan_sha256=sha(S/'PLAN.json'),questions_read=100,questions_reauthored=75,questions_retained=25,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),
findings='All 100 original questions, options, keys, explanations and original position/time PNG reviewed. Retain general pushes/pulls, ordinary ball examples, friction, balanced influences, shape change and evidence. Replace actual physical motion/route/time/trajectory, collision/force strength/threshold, material failure or barrier optimizations, specific physical experiments and dangerous alternatives with conceptual everyday examples, printed illustration and label inference, combinations and set reasoning. #6/11/17/23/30/32/37/44/50/61/76/95 replace original diagrams. #61/64/73/78/91/98 categories; #62/69/71/74/77/84/85/86/96/97/99 counts and sets; #63/67/70/81/87/90 claims; #65/92 coverage; #66/72/75/76/80/83/88/93 bounded evidence; #68/79/82/95/100 label logic; #94 conceptual benefit of friction. No physical routes or timing, force magnitudes, barriers, or operational optimization.',
images={'source_image_references':12,'kept_numbers':[],'detached_numbers':[6,11,17,23,30,32,37,44,50,61,76,95],'new_numbers':[6,11,17,23,30,32,37,44,50,61,76,95],'new_source_count':12,'retained_media_sha256':sha(S/'MEDIA-RETAINED.json'),'detached_media_sha256':sha(S/'MEDIA-DETACHED.json'),'media_source_sha256':sha(S/'MEDIA-SOURCE.json'),'media_native_sha256':sha(S/'MEDIA-NATIVE.json'),'media_design_sha256':sha(S/'MEDIA-DESIGN.json'),'visual_review':'Original position/time diagram and all twelve new static illustrations individually viewed; labels, shapes and state categories confirmed. Historical original files preserved. No actual motion trajectory, timing or force magnitude in new diagrams.','files_deleted':0},
research={'curriculum_path':'docs/kurikulum/pengayaan-sd/kelas-02-sd/pengayaan-sains-olimpiade-ipa.md','source':'https://alec.caes.uga.edu/content/dam/caes-subsite/alec/documents-for-alec/focus/2nd-grade/2-PS-pushes-pulls-friction.pdf','guide_read':'Local Fase A semester2 unit7 and original RESEARCH.md read. Prior University of Georgia FOCUS grade2 and APS Friction Fun general qualitative force and friction only. No physical experimental setup, route, impact, strength, timing or optimization.'},
difficulty_alignment={'status':'reviewed','draft_tiers':'30 basic pushes/pulls, shape and motion;30 conceptual comparisons and evidence;40 label permutations, categories, count constraints, evidence and counterexamples','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 existing questions reviewed,75 revised,25 retained. No new IDs.','Twelve position/time references replaced with twelve new static illustrations; original files preserved.','General force and friction concepts, no actual trajectory, timing, impact, strength, barriers or physical optimization.','Difficulty editorial, not empirical Olympiad calibration.'])
save(S/'REVIEW.json',review)
print(json.dumps({'stage':'191','questions':100,'revised':75,'retained':25,'plan_sha256':sha(S/'PLAN.json')},ensure_ascii=False))
