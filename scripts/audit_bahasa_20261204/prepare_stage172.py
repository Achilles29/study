"""Seal mixed editorial dispositions with verified audio and retained images."""
from pathlib import Path
from collections import Counter
import csv,json,re,hashlib,shutil
from PIL import Image,ImageChops
H=Path(__file__).resolve().parent;ROOT=H.parents[1];BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204';S=H/'stage-172';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/pengayaan-sd/kelas-02-sd/bank-soal/logika-dan-berpikir-kritis/04-urutan-dan-kendala-sederhana';F=ROOT/folder
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv');assert packet['exact_published_matches']==100 and not packet['unmatched_numbers'] and len(set(packet['ids']))==100
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=F/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);rows=list(reader);headers=reader.fieldnames
draft={}
for l in(H/'logika2-04.txt').read_text().splitlines():
 v=l.split('|');assert len(v)==6;n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert n not in draft and len(wrongs)==3 and len(set([answer,*wrongs]))==4
 draft[n]=dict(skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why)
retain={}
for l in(H/'logika2-04-retain.txt').read_text().splitlines():
 n,note=l.split('|');n=int(n);assert n not in retain and len(note)>30;retain[n]=note
assert len(draft)==49 and len(retain)==51 and not(draft.keys()&retain.keys())and draft.keys()|retain.keys()==set(range(1,101))
manifest=json.loads((S/'MEDIA-SOURCE.json').read_text());native=json.loads((S/'MEDIA-NATIVE.json').read_text());design=json.loads((S/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='172'and manifest['folder']==folder and native['manifest_sha256']==sha(S/'MEDIA-SOURCE.json')
assert set(manifest['files'])==set(native['files'])=={x['file']for x in design['cards'].values()}
assert set(map(int,design['cards']))=={3,8,17,24,31,33,50,58,67,78,84,92}
for name,h in manifest['files'].items():
 src=F/'gambar'/name;im=native['files'][name];private=Path('/www/study-private/lesson-images')/im['storage_key'];assert sha(src)==h and sha(private)==im['sha256'] and im['original_name']==name
 x=Image.open(src).convert('RGB');y=Image.open(private).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox() is None
entries=[];newrows=[];slots=[];retained=[];media=[];detached=[];detach={8,33}
for n,(r,ident)in enumerate(zip(rows,packet['ids']),1):
 q=qs[ident];assert q['status']=='published'and q['rights_status']=='owned' and len(q['scopes'])==1 and q['scopes'][0]['grade']=='sd_2' and q['scopes'][0]['subject']=='logika-dan-berpikir-kritis'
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
  assert not names
  e=dict(id=ident,number=n,action='retain',competency='Urutan dan kendala sederhana: posisi kartu, ukuran, syarat relatif, susunan dan bukti',old=q,new_prompt=q['prompt'],new_options=[o['option_text']for o in q['options']],new_explanation=q['explanation'],correct=correct,keep_image=bool(names),reason=retain[n])
  retained.append(dict(number=n,id=ident,correct=r['kunci'],answer=r['abcd'[correct]],reason=retain[n],original_content_sha256=hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()))
  nr.update(soal=e['new_prompt'],bahasan=e['new_explanation'])
  for c,txt in zip('abcd',e['new_options']):nr[c]=txt
 else:
  a=draft[n];options=a['wrong'].copy();options.insert(correct,a['answer']);assert len(set(options))==4
  e=dict(id=ident,number=n,action='revise',competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=bool(names) and n not in detach,reason='Redaksi alami, urutan kartu, ukuran pada kertas, kendala dan pembuktian.')
  new_card=design['cards'].get(str(n));assert not (names and new_card and n not in detach) and bool((names and n not in detach) or new_card)==('[GAMBAR:1]' in a['prompt']) and (not new_card or new_card['answer']==a['answer'])
  if new_card:
   name=new_card['file'];e['new_image']=native['files'][name];e['new_image_source_sha256']=manifest['files'][name]
  nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=new_card['file'] if new_card else r['gambar'])
  for c,txt in zip('abcd',options):nr[c]=txt
 entries.append(e);newrows.append(nr);slots.append(dict(number=n,difficulty=r['kesulitan'],action=e['action'],image=bool(nr['gambar'])))
assert len({e['new_prompt']for e in entries})==100 and {m['number']for m in media}==set() and {m['number']for m in detached}==detach
save(S/'ORDERING.json',dict(source_row_order_retained=True,slots=slots))
save(S/'REVIEW-RETAINED.json',dict(status='editorially_reviewed_no_mutation',count=len(retained),records=retained))
save(S/'MEDIA-RETAINED.json',dict(status='original_image_read_and_native_pixels_matched',count=len(media),records=media,visual='No original references retained. Original location scheme inspected, all two references detached and replaced by static drawings; original files not deleted.'))
save(S/'MEDIA-DETACHED.json',dict(status='original_images_read_and_preserved_new_references_replace',count=len(detached),records=detached,reason='Replace physical place and route model with printed symbol strips. Original source and native file retained.'))
for f in F.iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-172-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='172',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in F.iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(H/'logika2-04.txt'),retained_notes_sha256=sha(H/'logika2-04-retain.txt'),retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),ordering_sha256=sha(S/'ORDERING.json'),questions=100,retained_media_sha256=sha(S/'MEDIA-RETAINED.json'),detached_media_sha256=sha(S/'MEDIA-DETACHED.json'),media_source_sha256=sha(S/'MEDIA-SOURCE.json'),media_native_sha256=sha(S/'MEDIA-NATIVE.json'),media_design_sha256=sha(S/'MEDIA-DESIGN.json'),entries=entries)
save(S/'PLAN.json',plan)
with(S/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)















review=dict(status='reviewed_with_limits',plan_sha256=sha(S/'PLAN.json'),questions_read=100,questions_reauthored=49,questions_retained=51,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),
findings='All 100 originals, choices, keys, explanations and original location PNG reviewed. 49 revised,51 retained per-ID. Replace actual people queue, physical route, access, spatial timing, scheduling, location distances and approach contexts #1/7/8/9/15/21/24/25/27/31/33/38/40/42/43/45/49/50/53/57/58/63/72/73/74/75/78/83/84/87/88/89/92/93/94/97 with static paper cards, relative order, visual length and geometry. #41 story panel order instead of physical procedure. #8/#33 original location map references detached and replaced; native/source files preserved historically. #64 two block arrangements vs #65 six unrestricted, #67 no integer midpoint, #68–70 distinct swap vs insertion definitions, #73 five between, #78 D position4, #83 sum of static length differences11, #84 number relation6, #85 E4, #98 B2 or4. No operational route/access or physical target optimization.',
images={'source_image_references':2,'kept_numbers':[],'detached_numbers':[8,33],'new_numbers':[3,8,17,24,31,33,50,58,67,78,84,92],'new_source_count':12,'retained_media_sha256':sha(S/'MEDIA-RETAINED.json'),'detached_media_sha256':sha(S/'MEDIA-DETACHED.json'),'media_source_sha256':sha(S/'MEDIA-SOURCE.json'),'media_native_sha256':sha(S/'MEDIA-NATIVE.json'),'media_design_sha256':sha(S/'MEDIA-DESIGN.json'),'visual_review':'Original location diagram and all twelve new static diagrams individually viewed. Both original references replaced with icon strips. Number-line intervals equal, labels aligned. Source/native pixels matched; no actual route or site plans.','files_deleted':0},
research={'curriculum_path':'docs/kurikulum/pengayaan-sd/kelas-02-sd/logika-dan-berpikir-kritis.md','source':'https://nrich.maths.org/problems/teddy-bear-line','guide_read':'Local Fase A semester1 Unit4 and original RESEARCH.md read. Prior research NRICH Teddy Bear Line-Up age5–7, https://nrich.maths.org/problems/queueing age3–5 used abstract orientation and ordinal language principles only, not physical queue efficiency. Original paper arrangements and finite logical conditions. Not national standalone curriculum.'},
difficulty_alignment={'status':'reviewed','draft_tiers':'30 basic card order and lengths;30 multiple card conditions, changes and uncertainty;40 symbolic permutations, finite constraints, minimal paper swaps and insertions, static number-line relationships','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 existing questions reviewed,49 revised,51 retained. No new IDs.','Two original references detached; twelve new source diagrams. Original native and source files preserved.','Paper models only; no real-world route, collision, access or positioning optimization.','Local enrichment not standalone compulsory subject. Difficulty editorial, not empirical Olympiad calibration.'])
save(S/'REVIEW.json',review)
print(json.dumps({'stage':'172','questions':100,'revised':49,'retained':51,'plan_sha256':sha(S/'PLAN.json')},ensure_ascii=False))
