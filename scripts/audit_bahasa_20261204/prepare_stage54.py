"""Seal the individually authored/re-read Seni Rupa1 material06 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-54';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-rupa/06-bentuk-dari-kertas'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
assert packet['exact_published_matches']==100 and len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
ordering=json.loads((stage/'ORDERING.json').read_text());by_number={x['number']:x for x in ordering['slots']}
for line in(HERE/'sr1-06-ordered.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==6
 n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
from PIL import Image,ImageChops
manifest=json.loads((stage/'MEDIA-SOURCE.json').read_text());native=json.loads((stage/'MEDIA-NATIVE.json').read_text());design=json.loads((stage/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='54' and manifest['folder']==folder and native['manifest_sha256']==sha(stage/'MEDIA-SOURCE.json')
assert set(manifest['files'])==set(native['files'])=={x['file'] for x in design['cards'].values()}
design['cards']={str(n):dict(design['cards'][str(x['authored_number'])],authored_number=x['authored_number']) for n,x in by_number.items()if str(x['authored_number']) in design['cards']}
assert set(map(int,design['cards']))=={a['number'] for a in authored if '[GAMBAR:1]' in a['prompt'] and a['number']!=5}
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
 keep_image=a['number']==5;assert not keep_image or (names==['06-lipatan.png'] and q['image_json'])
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
 dest=BACK/'stage-54-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='54',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'sr1-06-ordered.txt'),draft_sha256=sha(HERE/'sr1-06.txt'),ordering_sha256=sha(stage/'ORDERING.json'),questions=100,media_native_sha256=sha(stage/'MEDIA-NATIVE.json'),media_source_sha256=sha(stage/'MEDIA-SOURCE.json'),media_design_sha256=sha(stage/'MEDIA-DESIGN.json'),entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,
findings='Original 100 repeat vague folding/tearing/safety patterns. 12 references to same fold card, including tearing items. Old12 shifts a middle crease while demanding equal halves; old3,8,13,61,71 vague or unvalidated construction directions; old42,76 unclear visibility and meeting flaps; old46,70,89 assumes stability; old88 undefined stepped structure; old90 no pocket locking. Revised actual geometric folds, orientations, hidden/visible surfaces, symmetry, profiles, material comparison, planning and observation; do not claim image proves structural strength. Safe materials and adult-guided cutting.',
selected_post_reading_corrections_draft_numbers={'3':'Original card used specifically for its vertical red line.','4':'Image indicates specific fold direction.','8':'Side view, no universal claim of stability.','16':'Directional arrows explicitly different.','25':'Off-centre line in Q, stem says dashed divider not centre.','34':'B–D is perpendicular bisector of A–C on square.','38':'Equal dimensions and same paper type, only thickness varied.','43':'Three equal width strips at Q.','44':'Diagonal intersection; replaced repeated colour item.','52':'Right-side mark is hidden, green underside in R.','61':'Four aligned layers in one small square.','63':'Corrected option separators.','64':'Only S is full mirror.','65':'C upper mark reverses face down.','72':'Exact equal fields and unchanged image crossing middle impossible.','73':'Seam between identical strips laid same orientation, straight bottom, jagged top.','81':'180-degree rotation preserves line direction.','82':'Two sequential single folds opened; R.','90':'Reflection pairs red and blue.','96':'Six equal fields and connected sheet Q.','99':'Both prototypes require different corrections.','100':'Middle crease, white inside, yellow outside; sample plan not actual tested object.'},
images={'source_image_references':12,'kept_numbers':[5],'new_numbers':sorted(map(int,design['cards'])),'new_source_count':13,'media_design_sha256':sha(stage/'MEDIA-DESIGN.json'),'media_source_sha256':sha(stage/'MEDIA-SOURCE.json'),'media_native_sha256':sha(stage/'MEDIA-NATIVE.json'),'visual_review':'Original 900x500 red vertical line reviewed, retained at original row5 for authored3. Thirteen original diagrams opened: draft4 rectangle,8 Q,12 P,16 R,20 Q,25 P,29 Q,34 B–D,43 Q,52 R,64 S,82 R,96 Q. Checked geometric outlines, widths, contrast, direction, marks, labels, clipping and correct keys; source and native pixels compared. Original file retained.','cards':design['cards'],'files_deleted':0},
research={'curriculum_path':'docs/kurikulum/kelas-01-sd/seni-rupa.md','official_guide_2025':'https://kurikulum.kemendikdasmen.go.id/file/panduan/dokumen/18.%20Panduan%20Mata%20Pelajaran%20Seni%20Rupa.pdf','guide_read':'Fase A lines515–527,1266–1365,1430–1445; teacher class1 2023 actual lines4909–4973 on paper properties, comparing folding, making shapes; official guide 1800–1819 includes folding and cutting symmetrical pieces and accordion. No unsupported national chapter-by-grade claims.','teacher_guide':'https://repositori.kemendikdasmen.go.id/35940/1/Seni_Rupa_BG_KLS_I_Rev.pdf','limits':'Grade1 local semester2. Art design and material choices, spatial reasoning with concrete examples. Written assessment does not replace practice, and diagram cannot establish standing stability. Difficulty editorial, not calibrated Olympiad.'},
difficulty_alignment={'status':'verified','ordering_sha256':sha(stage/'ORDERING.json'),'draft_tiers':'30 recognition,30 intermediate,40 reasoning','source_tags_preserved':True,'source_rows_shuffled':True},
limits=['100 existing questions reviewed and rewritten; remaining bank pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. Original image retained in one reference, 13 original diagrams added.','No original or unrelated image files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'54','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
