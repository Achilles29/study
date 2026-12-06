"""Seal mixed editorial dispositions with verified audio and retained images."""
from pathlib import Path
from collections import Counter
import csv,json,re,hashlib,shutil
from PIL import Image,ImageChops
H=Path(__file__).resolve().parent;ROOT=H.parents[1];BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204';S=H/'stage-160';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-02-sd/bank-soal/seni-rupa/08-pameran-kecil';F=ROOT/folder
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv');assert packet['exact_published_matches']==100 and not packet['unmatched_numbers'] and len(set(packet['ids']))==100
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=F/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);rows=list(reader);headers=reader.fieldnames
draft={}
for l in(H/'rupa2-08.txt').read_text().splitlines():
 v=l.split('|');assert len(v)==6;n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert n not in draft and len(wrongs)==3 and len(set([answer,*wrongs]))==4
 draft[n]=dict(skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why)
retain={}
for l in(H/'rupa2-08-retain.txt').read_text().splitlines():
 n,note=l.split('|');n=int(n);assert n not in retain and len(note)>30;retain[n]=note
assert len(draft)==50 and len(retain)==50 and not(draft.keys()&retain.keys())and draft.keys()|retain.keys()==set(range(1,101))
manifest=json.loads((S/'MEDIA-SOURCE.json').read_text());native=json.loads((S/'MEDIA-NATIVE.json').read_text());design=json.loads((S/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='160'and manifest['folder']==folder and native['manifest_sha256']==sha(S/'MEDIA-SOURCE.json')
assert set(manifest['files'])==set(native['files'])=={x['file']for x in design['cards'].values()}
assert set(map(int,design['cards']))=={5,6,8,13,15,18,23,32,36,42,44,51,55,61,62,66,67,78,84,88,95}
for name,h in manifest['files'].items():
 src=F/'gambar'/name;im=native['files'][name];private=Path('/www/study-private/lesson-images')/im['storage_key'];assert sha(src)==h and sha(private)==im['sha256'] and im['original_name']==name
 x=Image.open(src).convert('RGB');y=Image.open(private).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox() is None
entries=[];newrows=[];slots=[];retained=[];media=[];detached=[];detach={6,15,32,36,51,61,62,84,88}
for n,(r,ident)in enumerate(zip(rows,packet['ids']),1):
 q=qs[ident];assert q['status']=='published'and q['rights_status']=='owned' and len(q['scopes'])==1 and q['scopes'][0]['grade']=='sd_2' and q['scopes'][0]['subject']=='seni-rupa'
 names=r['gambar'].split('|')if r['gambar']else[]
 canonical=lambda t:re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'[GAMBAR:'+str(int(m[1])if m[1].strip().isdigit()else names.index(m[1].strip())+1)+']',t.strip())
 assert q['prompt']==canonical(r['soal'])and q['explanation']==r['bahasan'].strip() and bool(names)==bool(q['image_json'])
 assert [o['option_text']for o in q['options']]==[canonical(r[c])for c in'abcd']
 correct='ABCD'.index(r['kunci']);assert int(q['options'][correct]['is_correct'])==1 and r['kesulitan']==('mudah' if n<=30 else 'sedang' if n<=60 else 'sulit')
 if names:
  assert len(names)==1
  im=json.loads(q['image_json']);src=F/'gambar'/names[0];private=Path('/www/study-private/lesson-images')/im['storage_key'];assert im['original_name']==names[0] and sha(private)==im['sha256']
  x=Image.open(src).convert('RGB');y=Image.open(private).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox() is None
  (detached if n in detach else media).append(dict(number=n,id=ident,source=names[0],source_sha256=sha(src),native_sha256=sha(private),pixels_match=True,disposition="replaced_with_paper_art" if n in detach else "kept"))
 nr=r.copy()
 if n in retain:
  assert not names
  e=dict(id=ident,number=n,action='retain',competency='Pameran kecil: karya, label, komposisi kertas, keterbacaan, apresiasi, dokumentasi',old=q,new_prompt=q['prompt'],new_options=[o['option_text']for o in q['options']],new_explanation=q['explanation'],correct=correct,keep_image=bool(names),reason=retain[n])
  retained.append(dict(number=n,id=ident,correct=r['kunci'],answer=r['abcd'[correct]],reason=retain[n],original_content_sha256=hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()))
  nr.update(soal=e['new_prompt'],bahasan=e['new_explanation'])
  for c,txt in zip('abcd',e['new_options']):nr[c]=txt
 else:
  a=draft[n];options=a['wrong'].copy();options.insert(correct,a['answer']);assert len(set(options))==4
  e=dict(id=ident,number=n,action='revise',competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=bool(names) and n not in detach,reason='Redaksi alami, apresiasi, label, kontribusi, komposisi gambar, katalog dan bukti.')
  new_card=design['cards'].get(str(n));assert not (names and new_card and n not in detach) and bool((names and n not in detach) or new_card)==('[GAMBAR:1]' in a['prompt']) and (not new_card or new_card['answer']==a['answer'])
  if new_card:
   name=new_card['file'];e['new_image']=native['files'][name];e['new_image_source_sha256']=manifest['files'][name]
  nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=new_card['file'] if new_card else r['gambar'])
  for c,txt in zip('abcd',options):nr[c]=txt
 entries.append(e);newrows.append(nr);slots.append(dict(number=n,difficulty=r['kesulitan'],action=e['action'],image=bool(nr['gambar'])))
assert len({e['new_prompt']for e in entries})==100 and {m['number']for m in media}=={2,10,21,24,31,43,81} and {x["number"] for x in detached}==detach
save(S/'ORDERING.json',dict(source_row_order_retained=True,slots=slots))
save(S/'REVIEW-RETAINED.json',dict(status='editorially_reviewed_no_mutation',count=len(retained),records=retained))
save(S/'MEDIA-RETAINED.json',dict(status='original_image_read_and_native_pixels_matched',count=len(media),records=media,visual='Original three label cards A Hujan di Taman/Nina/kertas, B Kebun Kain/Raka/kertas dan kain, C Kucing Kertas/Lani dan Bima/kardus bekas. Seven references retained.'))
save(S/'MEDIA-DETACHED.json',dict(status="original_images_read_and_preserved_new_references_replace",count=len(detached),records=detached,reason="Replace room route/access questions with visual art paper layouts. Original source and native file retained."))
for f in F.iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-160-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='160',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in F.iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(H/'rupa2-08.txt'),retained_notes_sha256=sha(H/'rupa2-08-retain.txt'),retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),ordering_sha256=sha(S/'ORDERING.json'),questions=100,retained_media_sha256=sha(S/'MEDIA-RETAINED.json'),detached_media_sha256=sha(S/'MEDIA-DETACHED.json'),media_source_sha256=sha(S/'MEDIA-SOURCE.json'),media_native_sha256=sha(S/'MEDIA-NATIVE.json'),media_design_sha256=sha(S/'MEDIA-DESIGN.json'),entries=entries)
save(S/'PLAN.json',plan)
with(S/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)









review=dict(status='reviewed_with_limits',plan_sha256=sha(S/'PLAN.json'),questions_read=100,questions_reauthored=50,questions_retained=50,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),
findings='All 100 original items, choices, keys, explanations and both source images individually examined. Revised 50, retained 50. Nine route/room diagram refs #6/15/32/36/51/61/62/84/88 replaced with label reading, chronology, paper artwork composition, palindrome, matching and rotation. #42 paper overlap, #67 color arrangements rather than staffing, #71/#75/#89 art caption and documentation chronology, #78 paper label color transformation, #95 printed paper field, #66/#68 geometric marks rather than supports, #93 correction of labels. #4/#16/#25/#27/#52 safe general teacher guidance, #12 consent and correct recognition; #73 recorded discrepancy is not proof of actual excess stickers. No real student identifying data.',
images={'source_image_references':16,'kept_numbers':[2,10,21,24,31,43,81],'detached_numbers':[6,15,32,36,51,61,62,84,88],'new_numbers':[5,6,8,13,15,18,23,32,36,42,44,51,55,61,62,66,67,78,84,88,95],'new_source_count':21,'retained_media_sha256':sha(S/'MEDIA-RETAINED.json'),'detached_media_sha256':sha(S/'MEDIA-DETACHED.json'),'media_source_sha256':sha(S/'MEDIA-SOURCE.json'),'media_native_sha256':sha(S/'MEDIA-NATIVE.json'),'media_design_sha256':sha(S/'MEDIA-DESIGN.json'),'visual_review':'Both original PNGs and all21 new diagrams visually examined on six contact sheets. #42 clearer overlap and #95 same grid scale corrected prepublish. Earlier draft files and manifests backed up. Original room diagram preserved on disk, detached from nine questions. Source/native pixels matched.','files_deleted':0},
research={'curriculum_path':'docs/kurikulum/kelas-02-sd/seni-rupa.md','source':'https://kurikulum.kemendikdasmen.go.id/file/1753929861_manage_file.pdf','guide_read':'Official Fase A p10,33–34,83–84 and RESEARCH.md. Te Papa https://www.tepapa.govt.nz/about/touring-exhibitions/whales-tohora/whales-tohora/pataka-taonga lines160–175 on classroom display and labels (no weapons or specific cultural artifacts transferred). https://www.tepapa.govt.nz/assets/76067/1687925743-27_exhibition_display_techniques.pdf p10 lines443–455 clarity, concise label and contrast only. No physical security, physical layout or professional standards incorporated. No source artwork or text copied.'},
difficulty_alignment={'status':'reviewed','draft_tiers':'30 introductory label, observation and display respect;30 matching labels, caption and visual comparison;40 multi-constraint paper composition, finite matching, evidence and inference','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 existing questions audited,50 revised and50 retained without version change. No new IDs.','Seven original refs retained, nine replaced with new native illustrations (included in 21 new refs); no originals removed.','Paper mockups not architectural, physical access or mounting plans. Real display with adult guidance, consent for information.','Difficulty editorial, not empirical Olympiad calibration.'])
save(S/'REVIEW.json',review)
print(json.dumps({'stage':'160','questions':100,'revised':50,'retained':50,'plan_sha256':sha(S/'PLAN.json')},ensure_ascii=False))
