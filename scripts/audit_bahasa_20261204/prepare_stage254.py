"""Seal mixed editorial dispositions with verified audio and retained images."""
from pathlib import Path
from shared_sources import prepare_aliases
from collections import Counter
import csv,json,re,hashlib,shutil
from PIL import Image,ImageChops
H=Path(__file__).resolve().parent;ROOT=H.parents[1];BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204';S=H/'stage-254';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-03-sd/bank-soal/pjok/06-kebugaran-dan-denyut-nadi-awal';F=ROOT/folder
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv');assert packet['exact_published_matches']==100 and not packet['unmatched_numbers'] and len(set(packet['ids']))==100
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=F/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);rows=list(reader);headers=reader.fieldnames
draft={}
for l in(H/'pjok3-06.txt').read_text().splitlines():
 v=l.split('|');assert len(v)==6;n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert n not in draft and len(wrongs)==3 and len(set([answer,*wrongs]))==4
 draft[n]=dict(skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why)
retain={}
for l in(H/'pjok3-06-retain.txt').read_text().splitlines():
 n,note=l.split('|');n=int(n);assert n not in retain and len(note)>30;retain[n]=note
assert len(draft)==37 and len(retain)==63 and not(draft.keys()&retain.keys())and draft.keys()|retain.keys()==set(range(1,101))
manifest=json.loads((S/'MEDIA-SOURCE.json').read_text());native=json.loads((S/'MEDIA-NATIVE.json').read_text());design=json.loads((S/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='254'and manifest['folder']==folder and native['manifest_sha256']==sha(S/'MEDIA-SOURCE.json')
assert set(manifest['files'])==set(native['files'])=={x['file']for x in design['cards'].values()}
assert set(map(int,design['cards']))=={2,8,65,69,71,90}
for name,h in manifest['files'].items():
 src=F/'gambar'/name;im=native['files'][name];private=Path('/www/study-private/lesson-images')/im['storage_key'];assert sha(src)==h and sha(private)==im['sha256'] and im['original_name']==name
 x=Image.open(src).convert('RGB');y=Image.open(private).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox() is None
entries=[];newrows=[];slots=[];retained=[];media=[];detached=[];detach=set()
for n,(r,ident)in enumerate(zip(rows,packet['ids']),1):
 q=qs[ident];assert q['status']=='published'and q['rights_status']=='owned' and {(s['grade'],s['subject'])for s in q['scopes']}  in [{('sd_3','penjaskes')},{('sd_3','penjaskes'),('sd_4','penjaskes')},{(g,'penjaskes')for g in ['sd_3','sd_5','sd_6','smp_7','smp_8']},{(g,'penjaskes')for g in ['sd_3','sd_4','sd_5','sd_6','smp_7']},{(g,'penjaskes')for g in ['sd_3','sd_4','sd_5','sd_6','smp_7','smp_8']}]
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
  e=dict(id=ident,number=n,action='retain',competency='Kebugaran, pengenalan nadi, konteks, denyut dan durasi, keamanan, pengamatan dan perhitungan model',old=q,new_prompt=q['prompt'],new_options=[o['option_text']for o in q['options']],new_explanation=q['explanation'],correct=correct,keep_image=bool(names),reason=retain[n])
  retained.append(dict(number=n,id=ident,correct=r['kunci'],answer=r['abcd'[correct]],reason=retain[n],original_content_sha256=hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()))
  nr.update(soal=e['new_prompt'],bahasan=e['new_explanation'])
  for c,txt in zip('abcd',e['new_options']):nr[c]=txt
 else:
  a=draft[n];options=a['wrong'].copy();options.insert(correct,a['answer']);assert len(set(options))==4
  e=dict(id=ident,number=n,action='revise',competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=bool(names) and n not in detach,reason='Kebugaran dan pengenalan respons tubuh, keselamatan, istirahat dan minum, penyesuaian, pencatatan jujur, waktu/denominator, model dan batas bukti.')
  new_card=design['cards'].get(str(n));assert not (names and new_card and n not in detach) and bool((names and n not in detach) or new_card)==('[GAMBAR:1]' in a['prompt']) and (not new_card or new_card['answer']==a['answer'])
  if new_card:
   name=new_card['file'];e['new_image']=native['files'][name];e['new_image_source_sha256']=manifest['files'][name]
  nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=new_card['file'] if new_card else r['gambar'])
  for c,txt in zip('abcd',options):nr[c]=txt
 entries.append(e);newrows.append(nr);slots.append(dict(number=n,difficulty=r['kesulitan'],action=e['action'],image=bool(nr['gambar'])))
assert len({e['new_prompt']for e in entries})==100 and {m['number']for m in media}==set() and {m['number']for m in detached}==detach
save(S/'ORDERING.json',dict(source_row_order_retained=True,slots=slots))
save(S/'REVIEW-RETAINED.json',dict(status='editorially_reviewed_no_mutation',count=len(retained),records=retained))
save(S/'MEDIA-RETAINED.json',dict(status='original_image_read_and_native_pixels_matched',count=len(media),records=media,visual='No original images in source packet.'))
save(S/'MEDIA-DETACHED.json',dict(status='original_images_read_and_preserved_new_references_replace',count=len(detached),records=detached,reason='No original native images to detach.'))
for f in F.iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-254-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='254',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in F.iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(H/'pjok3-06.txt'),retained_notes_sha256=sha(H/'pjok3-06-retain.txt'),retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),ordering_sha256=sha(S/'ORDERING.json'),questions=100,retained_media_sha256=sha(S/'MEDIA-RETAINED.json'),detached_media_sha256=sha(S/'MEDIA-DETACHED.json'),media_source_sha256=sha(S/'MEDIA-SOURCE.json'),media_native_sha256=sha(S/'MEDIA-NATIVE.json'),media_design_sha256=sha(S/'MEDIA-DESIGN.json'),entries=entries)
aliases=prepare_aliases(S,plan,newrows)
assert sum(len(a["hits"])for a in aliases)==298 and len(aliases)==7
save(S/'PLAN.json',plan)
with(S/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)















review=dict(status='reviewed_with_limits',plan_sha256=sha(S/'PLAN.json'),questions_read=100,questions_reauthored=37,questions_retained=63,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),
findings='All100 original and final items individually read. 37 revised,63 retained. Fitness, heart and pulse, data units, context, inclusive participation, comfort, hydration and rest. #2/3/4/5/6/8/9/11/15/16/17/18/19/20 use precise age-level concepts and distractors; #25/29/31/35/37/43/47/56 remove harmful or absurd answers and emphasize seeking adult support, no self-diagnosis. #63/67/68/73/77/80/82/89/91/100 model records and cards, not optimization of physical routines. #90 model equality is not proof of recovery or readiness. #98 coordination and timing criteria, not targeting. Six diagrams with fictional values, no thresholds, no weight or calorie targets. 298 additional shared rows SD4/5/6/SMP7/8, not extra IDs.',
images={'source_image_references':0,'kept_numbers':[],'detached_numbers':[],'new_numbers':list(map(int,design['cards'])),'new_source_count':6,'retained_media_sha256':sha(S/'MEDIA-RETAINED.json'),'detached_media_sha256':sha(S/'MEDIA-DETACHED.json'),'media_source_sha256':sha(S/'MEDIA-SOURCE.json'),'media_native_sha256':sha(S/'MEDIA-NATIVE.json'),'media_design_sha256':sha(S/'MEDIA-DESIGN.json'),'visual_review':'6 original labelled organ icons and fictional data tables/timeline inspected; #2 described as icons, no anatomical procedure. Native pixels identical.','files_deleted':0},
research={'curriculum_path':'docs/kurikulum/kelas-03-sd/pjok.md','source':'https://kurikulum.kemendikdasmen.go.id/file/panduan/dokumen/Panduan%20Mata%20Pelajaran%20PJOK.pdf','health_sources':['https://keslan.kemkes.go.id/view_artikel/3252/denyut-nadi-normal-dan-cara-','https://www.heart.org/en/health-topics/high-blood-pressure/the-facts-about-high-blood-pressure/all-about-heart-rate-pulse'],'guide_read':'Original RESEARCH and Fase B guide; Kemenkes lines35–40,51,81–97; AHA lines13,30–32,45–48,52–64 read 6 Dec2026 for variable pulse, light wrist touch, activity and context, concerning symptoms. TKSI page returned verification challenge, not a fresh confirmation. Local semester2 unit2. No clinical ranges or diagnosis, no pressure, exercise dose, weight loss or body comparison. Arithmetic only fictional model and record interpretation.'},
difficulty_alignment={'status':'reviewed','draft_tiers':'30 direct fitness and pulse concepts,30 interpretation and safety,40 fixed-rate mathematical models, timing, overlap, metadata, uncertainty, sets, matching and constraints','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 unique IDs,298 extra shared source rows, not extra IDs.','Difficulty editorial, no empirical Olympiad calibration or mandatory physical performance targets.'])
save(S/'REVIEW.json',review)
print(json.dumps({'stage':'254','questions':100,'revised':37,'retained':63,'shared_rows':298,'plan_sha256':sha(S/'PLAN.json')},ensure_ascii=False))
