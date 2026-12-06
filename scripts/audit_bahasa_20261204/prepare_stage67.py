"""Seal the individually authored/re-read Pengayaan Logika1 material03 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-67';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/logika-dan-berpikir-kritis/03-mencari-yang-sama-dan-berbeda'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
assert packet['exact_published_matches']==100 and len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
ordering=json.loads((stage/'ORDERING.json').read_text());by_number={x['number']:x for x in ordering['slots']}
for line in(HERE/'lk1-03-ordered.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==6
 n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
from PIL import Image,ImageChops
manifest=json.loads((stage/'MEDIA-SOURCE.json').read_text());native=json.loads((stage/'MEDIA-NATIVE.json').read_text());design=json.loads((stage/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='67' and manifest['folder']==folder and native['manifest_sha256']==sha(stage/'MEDIA-SOURCE.json')
assert set(manifest['files'])==set(native['files'])=={x['file'] for x in design['cards'].values()}
design['cards']={str(n):dict(design['cards'][str(x['authored_number'])],authored_number=x['authored_number']) for n,x in by_number.items()if str(x['authored_number']) in design['cards']}
assert set(map(int,design['cards']))=={a['number'] for a in authored if '[GAMBAR:1]' in a['prompt']}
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
 keep_image=False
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
 dest=BACK/'stage-67-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='67',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'lk1-03-ordered.txt'),draft_sha256=sha(HERE/'lk1-03.txt'),ordering_sha256=sha(stage/'ORDERING.json'),questions=100,media_native_sha256=sha(stage/'MEDIA-NATIVE.json'),media_source_sha256=sha(stage/'MEDIA-SOURCE.json'),media_design_sha256=sha(stage/'MEDIA-DESIGN.json'),entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)


review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,
findings='Repeated old examples: #5/31/34/61 coin/orange, #20/30 cup/bottle, #24/56 bus/train. #18 paper/fabric flexibility not universal; #23 asks visible but key function; #25 flowers not standalone plants necessarily; #27 color not determined only by maturity; #29 compares pine cone and mango fruit imprecisely; #42 two unsupported claims; #44 already states amount equal and height sentence unclear; #45 socks need not be inside shoes; #64 vague classification; #65 geometry insufficient; #67 thickness, initial state and method not controlled; #71 distance and force unclear; #73 exterior size not guarantee capacity; #74 material not sole determinant; #75 conditional fracture; #90 confounds wearers; #91 weight and volume distinct; #93 controls missing; #95 living flower not established; #97 no access guarantee; #99 light source type unspecified. Rewritten complete100 with concrete traits, meaningful contrasts, count and geometric comparison, evidence limits, relative measurements, transitive comparisons, multiple criteria, changes from initial to final and counterexamples.',
selected_post_reading_corrections_draft_numbers={'12':'Acuan star circle, R star triangle.','15':'Three types, triangle moves middle to right.','21':'P excluded from count, only R.','25':'S green two holes, P red two.','33':'Circle count3 each, other counts and totals differ.','36':'Both4 grid units, starting offset.','37':'Compare internal dimensions with aligned sides.','43':'P cross four squares, Q diagonals four triangles.','46':'L triomino Q rotated.','64':'R blue circle with changed dot count.','69':'Q L-tetromino clockwise rotation, not mirror.','71':'P/R two circles, totals5/4.','74':'Only T and S exchange positions.','77':'P/S translate exact four-cell shape, no rotation.','79':'Both boxes nonempty.','80':'Q can contain3,4,5, cannot exceed P5.','82':'Wednesday 2+4=6 vs Monday3+3=6.','90':'Q circle fixed, triangle moves,4 shapes.','95':'Q only blue, S only3 dots.','100':'Q/R different both color and size through P/R equality.'},
images={'source_image_references':0,'kept_numbers':[],'new_numbers':sorted(map(int,design['cards'])),'new_source_count':30,'media_design_sha256':sha(stage/'MEDIA-DESIGN.json'),'media_source_sha256':sha(stage/'MEDIA-SOURCE.json'),'media_native_sha256':sha(stage/'MEDIA-NATIVE.json'),'visual_review':'No source refs. All 30 original diagrams individually viewed in contact sheets, matched visible marks, forms, colors, grid counts, rotations, positional changes, table data and correct answers. Native pixel equality and hashes checked.','cards':design['cards'],'files_deleted':0},
research={'curriculum_path':'docs/kurikulum/pengayaan-sd/kelas-01-sd/logika-dan-berpikir-kritis.md','official_ipas_guide_2025':'https://repositori.kemendikdasmen.go.id/33599/1/7.%20Final%20Panduan%20Mata%20Pelajaran%20IPAS_12_09_2025_Revisi%203.pdf','guide_read':'Actual IPAS 2025 text lines509–527,560–608 process skills, observation, question, data representation and evaluation; specifically Fase B/C, used only as later developmental progression. Actual earlier downloaded official math guide Fase A lines715–720 collection, sorting, simple comparison, pictograms up to four categories. Local enrichment unit targets comparing same and different features; not a required national separate subject.','limits':'Fictional objects, records and comparison tasks; no physical handling of hazardous objects. Hard tag editorial reasoning, not national contest calibration. No claim of exhaustive proof of real-world causal effects.'},
difficulty_alignment={'status':'verified','ordering_sha256':sha(stage/'ORDERING.json'),'draft_tiers':'30 concrete comparisons,30 intermediate relevant criteria,40 multiple criteria, transitive relations, changing results, missing evidence and fair comparison','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 existing questions reviewed and rewritten; remaining bank pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. 30 original diagrams added.','No previous original or unrelated image files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'67','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
