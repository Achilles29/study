"""Seal the individually authored/re-read Pengayaan Sains SD1 material04 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-84';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/pengayaan-sains-olimpiade-ipa/04-tumbuhan-dan-bagian-yang-terlihat'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
assert packet['exact_published_matches']==100 and len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
ordering=json.loads((stage/'ORDERING.json').read_text());by_number={x['number']:x for x in ordering['slots']}
for line in(HERE/'sa1-04-ordered.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==6
 n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
from PIL import Image,ImageChops
manifest=json.loads((stage/'MEDIA-SOURCE.json').read_text());native=json.loads((stage/'MEDIA-NATIVE.json').read_text());design=json.loads((stage/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='84' and manifest['folder']==folder and native['manifest_sha256']==sha(stage/'MEDIA-SOURCE.json')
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
 dest=BACK/'stage-84-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='84',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'sa1-04-ordered.txt'),draft_sha256=sha(HERE/'sa1-04.txt'),ordering_sha256=sha(stage/'ORDERING.json'),questions=100,media_native_sha256=sha(stage/'MEDIA-NATIVE.json'),media_source_sha256=sha(stage/'MEDIA-SOURCE.json'),media_design_sha256=sha(stage/'MEDIA-DESIGN.json'),entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)


review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,
findings='All100 old questions read. Many repeated plant-condition experiments, simple recall and implausible distractors; old #1 root location not universally underground, #4/34/66/100 fruit develops from part of flower not entire flower, #8/25 sepal and petal confusion, #11 celery petiole not simple stem, #14 banana pseudostem, #16 hidden vs absent, #31 causal overstatement, #44 hidden roots, #48 position not always defining organ, #52 dust not sufficient evidence, #56 trace not specific cause, #60 not every flower becomes fruit, #61 tiny media and confounds, #69 pictured leaves already open, #72–99 repeated condition confounds and unsupported causal inference, #77 wet roots not direct function evidence, #82 every seed not assured, #84 no diagnosis from yellow leaf, #90 illustration unrelated hypothetical, #92 same individual cannot be planted simultaneously in two substrates. Revised macro organ recognition, structure and function, visual versus process knowledge, fictional counts, scale and ID matching, order and uncertainty, broad examples of nonflowering plants and aerial roots. Corrected #29 ring/label overlap, #31 opaque pots, #37 pointed leaf shape, #40/65 image-based label and route to correct leaf, #49 generic tomato stage colors, #63 exact unknown label, #73 clear roots obscured, #75 actual diagrams, #77 two branch sums, #87 stem color rather than vague type, #89 green young pepper and pale flowers, #100 fruit separate from flower. No cultivation experiments, optimization or harmful procedures; no tasting unknown plant material.',
images={'source_image_references':3,'kept_numbers':[],'new_numbers':sorted(map(int,design['cards'])),'new_source_count':40,'media_design_sha256':sha(stage/'MEDIA-DESIGN.json'),'media_source_sha256':sha(stage/'MEDIA-SOURCE.json'),'media_native_sha256':sha(stage/'MEDIA-NATIVE.json'),'visual_review':'Three source diagrams individually viewed. All40 new diagrams viewed across ten sheets. Rebuilt 13 specific images for labels, organ circles, connected flow, accurate shape/color and separation, then reviewed changed sheets and #49 individually. Leaf and flower counts, root shapes, label lines and media clarity checked. Native hash/pixels verified.','cards':design['cards'],'files_deleted':0},
research={'curriculum_path':'docs/kurikulum/pengayaan-sd/kelas-01-sd/pengayaan-sains-olimpiade-ipa.md','flowering_plants':'https://www.sciencelearn.org.nz/resources/82-flowering-plant-life-cycles','plant_parts':'https://www.sciencelearn.org.nz/resources/105-common-foods-and-plant-parts','plant_diversity':'https://www.sciencelearn.org.nz/resources/1102-what-is-a-plant','guide_read':'University of Waikato plant cycle lines12–13,30–36,69–75 on organs/functions and fruit/seed distinction; parts activity lines13–19,51–61; plant diversity lines24–32,49–77 nonflowering plants. Official IPAS B/C and local Fase A unit04. Ordinary visible plant structures and conceptual functions, hypothetical observations only, no protocols or optimization. No hazardous plant handling or tasting. Difficulty not empirical competition calibration.'},
difficulty_alignment={'status':'reviewed','ordering_sha256':sha(stage/'ORDERING.json'),'draft_tiers':'30 recognition and simple functions,30 comparisons and limited evidence,40 combined organ constraints, labels, counts, timeline, observation validity and counterexamples','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 existing questions only; remaining pending.','IDs, option IDs, key positions, scopes, status and difficulty preserved. 40 new diagrams replacing three former source references.','No original or unrelated media removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'84','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
