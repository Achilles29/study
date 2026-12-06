"""Seal the individually authored/re-read Seni Rupa1 material03 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-51';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-rupa/03-tekstur-benda'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
assert packet['exact_published_matches']==100 and len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
ordering=json.loads((stage/'ORDERING.json').read_text());by_number={x['number']:x for x in ordering['slots']}
for line in(HERE/'sr1-03-ordered.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==6
 n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
from PIL import Image,ImageChops
manifest=json.loads((stage/'MEDIA-SOURCE.json').read_text());native=json.loads((stage/'MEDIA-NATIVE.json').read_text());design=json.loads((stage/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='51' and manifest['folder']==folder and native['manifest_sha256']==sha(stage/'MEDIA-SOURCE.json')
assert set(manifest['files'])==set(native['files'])=={x['file'] for x in design['cards'].values()}
design['cards']={str(n):dict(design['cards'][str(x['authored_number'])],authored_number=x['authored_number']) for n,x in by_number.items()if str(x['authored_number']) in design['cards']}
assert set(map(int,design['cards']))=={a['number'] for a in authored if '[GAMBAR:1]' in a['prompt'] and a['number']!=99}
for name,h in manifest['files'].items():
 source=ROOT/folder/'gambar'/name;im=native['files'][name];private=Path('/www/study-private/lesson-images')/im['storage_key']
 assert sha(source)==h and sha(private)==im['sha256'] and im['original_name']==name
 x=Image.open(source).convert('RGB');y=Image.open(private).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox() is None
entries=[];newrows=[]
for a,r,ident in zip(authored,rows,packet['ids']):
 assert by_number[a['number']]['difficulty']==r['kesulitan']
 q=qs[ident];assert q['status']=='published'and len(q['scopes'])==1 and q['rights_status']=='owned'
 names=r['gambar'].split('|')if r['gambar']else[]
 if names:
  from PIL import Image,ImageChops
  im=json.loads(q['image_json']);src_img=Image.open(ROOT/folder/'gambar'/names[0]).convert('RGB');native_img=Image.open(Path('/www/study-private/lesson-images')/im['storage_key']).convert('RGB')
  assert src_img.size==native_img.size and ImageChops.difference(src_img,native_img).getbbox() is None
 canonical=lambda t:re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'[GAMBAR:'+str(int(m[1])if m[1].strip().isdigit()else names.index(m[1].strip())+1)+']',t.strip())
 assert q['prompt']==canonical(r['soal'])and q['explanation']==r['bahasan'].strip()
 assert [o['option_text']for o in q['options']]==[canonical(r[c])for c in'abcd']
 correct='ABCD'.index(r['kunci']);assert int(q['options'][correct]['is_correct'])==1
 options=a['wrong'].copy();options.insert(correct,a['answer']);assert len(set(options))==4
 keep_image=a['number']==99;assert not keep_image or (names==['03-tekstur.png'] and q['image_json'])
 new_card=design['cards'].get(str(a['number']));assert bool('[GAMBAR:1]'in a['prompt'])==bool(new_card or keep_image);assert not new_card or new_card['answer']==a['answer']
 e=dict(id=ident,number=a['number'],competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=keep_image,reason='Rancang ulang soal monoton; variasikan kompetensi dan konteks, benahi pengecoh serta kunci, hilangkan konteks/gambar tidak cocok.')
 if new_card:
  name=new_card['file'];e['new_image']=native['files'][name];e['new_image_source_sha256']=manifest['files'][name]
 entries.append(e)
 nr=r.copy();nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=new_card['file'] if new_card else r['gambar'] if keep_image else '')
 for c,text in zip('abcd',options):nr[c]=text
 newrows.append(nr)
assert Counter(r['kesulitan']for r in rows)==Counter(r['kesulitan']for r in newrows)
for f in (ROOT/folder).iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-51-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='51',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'sr1-03-ordered.txt'),draft_sha256=sha(HERE/'sr1-03.txt'),ordering_sha256=sha(stage/'ORDERING.json'),questions=100,media_native_sha256=sha(stage/'MEDIA-NATIVE.json'),media_source_sha256=sha(stage/'MEDIA-SOURCE.json'),media_design_sha256=sha(stage/'MEDIA-DESIGN.json'),entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,findings='Original questions used repeated halus/kasar/licin blocks and repetitive safety distractors. Old21 eggshell may have varying texture; old31 assumes physical relief from photograph; old38 cleanability inferred only from texture; old46 conflates smooth and flat; old67 label alone not proof of safety; old93 testing thicker paper does not prove final thin paper; old98 duplicate jalan meaning. Revised visual vs tactile, descriptive evidence, distinct surface/material qualities, artistic use, planning and reflection, safe prepared samples, original pattern illustrations.',
selected_post_reading_corrections_draft_numbers={'4':'Q actual dots, not tactile evidence.','8':'R parallel lines.','11':'Photo cannot demonstrate sensation.','12':'P curved serat-like lines.','16':'Q repeated marks.','19':'Curved sphere may be smooth.','20':'P grid.','25':'Q denser equal-size illustrated pebbles.','29':'P wider-spaced strokes.','34':'S staggered curves like scales.','39':'Smooth vs softness/pliability.','41':'Gloss alone not proof of tactile smoothness.','43':'P only vein and branches, no extra dots.','52':'Q correct three visual criteria.','56':'Printed mark not necessarily raised.','62':'B and C visual grooves but different tactile states.','64':'S exact repetition and dots at 2/5.','67':'Separate direct observations from photos.','82':'R correct three visual criteria.','87':'Test actual intended paper type, under guidance.','94':'Control size when comparing distance.','96':'Q only change flower to dots.','99':'Original card interpreted as schematic; three-part plan right-left-right.','100':'Only correct text space.'},
images={'source_image_references':1,'kept_numbers':[99],'new_numbers':sorted(map(int,design['cards'])),'new_source_count':13,'media_design_sha256':sha(stage/'MEDIA-DESIGN.json'),'media_source_sha256':sha(stage/'MEDIA-SOURCE.json'),'media_native_sha256':sha(stage/'MEDIA-NATIVE.json'),'visual_review':'Original #99 900x500 card opened: left plain blue/rata, right yellow repeated horizontal lines/beralur. Actual diagram used for 3-part plan; no tactile assertion. All13 new original geometric pattern diagrams reviewed via contact sheets; key checks draft4 Q dots;8 R parallel;12 P woodlike;16 Q;20 P crossed lines;25 Q denser;29 P sparse;34 S scales;43 P only vein;52 Q proper tree;64 S;82 R correct fish;96 Q correct flower. Source/native pixels and hashes verified.','cards':design['cards'],'files_deleted':0},
research={'curriculum_path':'docs/kurikulum/kelas-01-sd/seni-rupa.md','official_guide_2025':'https://kurikulum.kemendikdasmen.go.id/file/panduan/dokumen/18.%20Panduan%20Mata%20Pelajaran%20Seni%20Rupa.pdf','guide_read':'CP A lines515–527, 714–752 general artistic elements, 1266–1365 Fase A mapping, 1430–1445 examples of reflection. Fase A table explicitly points, line, field, color; texture separately detailed later, here basic local supplementary exploration only. Class1 teacher guide 2023 actual lines5080–5130 texture exploration and 5214–5235 characteristics of materials. No claim this is a mandatory separate national chapter.','teacher_guide':'https://repositori.kemendikdasmen.go.id/35940/1/Seni_Rupa_BG_KLS_I_Rev.pdf','limits':'Simple local grade1 visual and material exploration; no inference of physical touch from screen diagrams. Written assessment cannot replace creation and actual safe observation. Difficulty editorial, not calibrated Olympiad.'},
difficulty_alignment={'status':'verified','ordering_sha256':sha(stage/'ORDERING.json'),'draft_tiers':'30 recognition,30 intermediate,40 reasoning','source_tags_preserved':True,'source_rows_shuffled':True},
limits=['100 existing questions reviewed and rewritten; rest of bank pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. One image reference retained at existing ID and 13 original diagram references added.','No original or unrelated image files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'51','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
