"""Seal the individually authored/re-read Seni Rupa1 material01 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-49';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-rupa/01-garis-dan-bentuk-sekitar'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
assert packet['exact_published_matches']==100 and len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
ordering=json.loads((stage/'ORDERING.json').read_text());by_number={x['number']:x for x in ordering['slots']}
for line in(HERE/'sr1-01-ordered.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==6
 n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
from PIL import Image,ImageChops
manifest=json.loads((stage/'MEDIA-SOURCE.json').read_text());native=json.loads((stage/'MEDIA-NATIVE.json').read_text());design=json.loads((stage/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='49' and manifest['folder']==folder and native['manifest_sha256']==sha(stage/'MEDIA-SOURCE.json')
assert set(manifest['files'])==set(native['files'])=={x['file'] for x in design['cards'].values()}
design['cards']={str(n):dict(design['cards'][str(x['authored_number'])],authored_number=x['authored_number']) for n,x in by_number.items()if str(x['authored_number']) in design['cards']}
assert set(map(int,design['cards']))=={a['number'] for a in authored if '[GAMBAR:1]' in a['prompt'] and a['number']!=10}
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
 keep_image=a['number']==10;assert not keep_image or (names==['01-garis-bentuk.png'] and q['image_json'])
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
 dest=BACK/'stage-49-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='49',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'sr1-01-ordered.txt'),draft_sha256=sha(HERE/'sr1-01.txt'),ordering_sha256=sha(stage/'ORDERING.json'),questions=100,media_native_sha256=sha(stage/'MEDIA-NATIVE.json'),media_source_sha256=sha(stage/'MEDIA-SOURCE.json'),media_design_sha256=sha(stage/'MEDIA-DESIGN.json'),entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,findings='Original repeated 12 references to same generic card not tied to depicted objects. Old3/5/8/44 asks number but choices are names, old15 pizza sector can have curved edge, old60 ambiguous rotation, old70 hidden fold obscures edges, old82 removing one edge does not produce closed triangle, old88 bottom not established, old84 off by one on repeated triangle. Rewritten visual observation, line kinds, open and closed contours, actual shapes, direction, composition, pattern, design constraints, creative process and descriptive feedback. No copied art.',
selected_post_reading_corrections_draft_numbers={'10':'Read original triangle and circle; compare corners.','20':'Actual R connected zigzag.','24':'P circle.','26':'Q frame top open.','28':'Label2 round window.','30':'P and R triangles oriented up/down.','41':'Body explicitly horizontal rectangle with four right angles.','47':'Q only vertical left edge, no exact size claim.','50':'Actual pattern S-C-T-S-?-T.','54':'Actual P right tail.','56':'Square diagonal gives two triangles.','59':'Explicit straight orientations.','66':'Noncollinear rays stated, closing edge.','69':'Object observation from differing directions.','73':'Actual Q one sharp bend.','82':'Four shapes from specified counts.','86':'S only exact repeat and circle at2,5.','88':'Top closes all three specified existing edges.','94':'Descriptive order explicit.','98':'P round head, Q triangle, both square body vertical legs.','100':'Closed pond and open fence.'},
images={'source_image_references':12,'kept_numbers':[10],'new_numbers':sorted(map(int,design['cards'])),'new_source_count':11,'media_design_sha256':sha(stage/'MEDIA-DESIGN.json'),'media_source_sha256':sha(stage/'MEDIA-SOURCE.json'),'media_native_sha256':sha(stage/'MEDIA-NATIVE.json'),'visual_review':'Original 900x500 card opened (red straight, blue curve, green triangle, orange circle). Source and native original pixel equality checked on all 12 IDs. Original kept on #10; 11 distinct locally drawn diagrams attach at difficulty-matched IDs (some formerly had no image). Both contact sheets opened and compared against draft question, answer and explanation: #20 R,24 P,26 Q,28 circle,30 P/R,47 Q,50 circle,54 P right,73 Q,86 S,98 P and Q triangle head. All source/native new pixel matches. No existing file removed.','cards':design['cards'],'files_deleted':0},
research={'curriculum_path':'docs/kurikulum/kelas-01-sd/seni-rupa.md','teacher_guide':'https://repositori.kemendikdasmen.go.id/35940/1/Seni_Rupa_BG_KLS_I_Rev.pdf','guide_read':'Printed Fase A CP and teacher guide text lines2108–2162,2198–2270,2950–3007: exploration of line, shape and color from experience, reflection, flexible phase ATP, lines and object tracing. Local class1 grouping and cited CP 2025.','limits':'Original geometric diagrams, no copied artwork. Multiple choice can test observation and planning but does not replace actual artistic practice or subjective evaluation. Difficulty editorial, not empirical Olympiad calibration.'},
difficulty_alignment={'status':'verified','ordering_sha256':sha(stage/'ORDERING.json'),'draft_tiers':'30 recognition,30 intermediate,40 reasoning; #10 medium and #47 easy swapped before assignment','source_tags_preserved':True,'source_rows_shuffled':True},
limits=['100 existing questions reviewed and rewritten; rest of bank pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. Eleven new images replace repeated references, one original reference retained.','No original or unrelated image files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'49','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
