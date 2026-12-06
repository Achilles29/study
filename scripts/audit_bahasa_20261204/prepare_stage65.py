"""Seal the individually authored/re-read Pengayaan Logika1 material01 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-65';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/logika-dan-berpikir-kritis/01-mengamati-sebelum-menyimpulkan'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
assert packet['exact_published_matches']==100 and len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
ordering=json.loads((stage/'ORDERING.json').read_text());by_number={x['number']:x for x in ordering['slots']}
for line in(HERE/'lk1-01-ordered.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==6
 n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
from PIL import Image,ImageChops
manifest=json.loads((stage/'MEDIA-SOURCE.json').read_text());native=json.loads((stage/'MEDIA-NATIVE.json').read_text());design=json.loads((stage/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='65' and manifest['folder']==folder and native['manifest_sha256']==sha(stage/'MEDIA-SOURCE.json')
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
 dest=BACK/'stage-65-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='65',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'lk1-01-ordered.txt'),draft_sha256=sha(HERE/'lk1-01.txt'),ordering_sha256=sha(stage/'ORDERING.json'),questions=100,media_native_sha256=sha(stage/'MEDIA-NATIVE.json'),media_source_sha256=sha(stage/'MEDIA-SOURCE.json'),media_design_sha256=sha(stage/'MEDIA-DESIGN.json'),entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)


review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,
findings='Original more varied than prior art sets, but many simple questions merely restate premise. Concrete ambiguities: #7 Sari looking not stated; #9 crumbs not proof loaf ever present; #14 viewing from inside unstated; #18 hand not specified; #20 hand holding not stated; #33 simultaneous temperature cannot alone isolate causal effect; #44 after crossing vs on sand; #45 written note misstates photo; #49 empty seat not proof absence; #50 gaze absent, second possible answer; #56 other plausible causes; #59 premise dew vs unspecified cause; #68 unnecessary double-zero condition for specific X-v-Z contrast, missing controlled conditions; #72 water height not volume across varying shapes; #78 direction of shadow may change; #83 wrong original key, 1+1 equals2 and only timing varies; #86 avoid pet manipulation; #89 adult electrical handling; #90 design rotates light exposure; #94 two variables confounded; #98 species confounding; #100 duration vs arrival. Rewritten all100 to vary observation, inference, incomplete data/occlusion, comparison criteria, claim limits, visual tables and piktograms, fair comparison, counterexamples, new evidence, source reliability and attribution. Corrected #83 content and answer while preserving key position.',
selected_post_reading_corrections_draft_numbers={'4':'Four rack objects, corrected irrelevant fifth option.','8':'Three visibly yellow stars only, covered area unknown.','15':'Sightings not distinct bird count.','21':'Red +1, blue -1, other colors fixed.','24':'Explicit numerical difference with plausible distractors.','29':'Actual two red triangles and one red circle.','33':'Consistent orthographic front and top, yellow occluded from front.','36':'Counterexample one shape decreases.','39':'Gap specified before inserting C without shifting A/B.','40':'Missing Q pencil count not zero.','43':'Two square one circle actual drawing.','49':'R blue square disproves all corner shapes red.','58':'Only green triangle shifts.','64':'Conservation set 3 triangles, one visible, two hidden.','69':'Three rounds of play; Q leads round2.','72':'Two properties needed (blue and star).','74':'One more star, unchanged circle count, no actor inferred.','75':'Unequal measurement units, exact full units imply B longer.','77':'P width does not determine height; Q 4 vs P3.','82':'1 &3 only height differs.','83':'Daily amount equal; schedule differs, correct old wrong answer.','85':'Claim about sign itself rather than actual operation.','86':'Middle box reveals two stars; no actual movement.','90':'Selasa counterexample.','95':'Uncoded stars could be same/different; cards inventory lists not position maps.','100':'Two supported observations; contents of closed drawer unknown.'},
images={'source_image_references':0,'kept_numbers':[],'new_numbers':sorted(map(int,design['cards'])),'new_source_count':27,'media_design_sha256':sha(stage/'MEDIA-DESIGN.json'),'media_source_sha256':sha(stage/'MEDIA-SOURCE.json'),'media_native_sha256':sha(stage/'MEDIA-NATIVE.json'),'visual_review':'No source refs. All 27 original diagrams individually viewed in contact sheets, matched visible shapes, counts, labels, occlusions, projections, positions, table entries and correct answers. Native pixel equality and hashes checked.','cards':design['cards'],'files_deleted':0},
research={'curriculum_path':'docs/kurikulum/pengayaan-sd/kelas-01-sd/logika-dan-berpikir-kritis.md','official_ipas_guide_2025':'https://repositori.kemendikdasmen.go.id/33599/1/7.%20Final%20Panduan%20Mata%20Pelajaran%20IPAS_12_09_2025_Revisi%203.pdf','guide_read':'Actual IPAS 2025 text lines509–527,560–608 process skills, observation, question, data representation and evaluation; specifically Fase B/C, used only as later developmental progression. Actual earlier downloaded official math guide Fase A lines715–720 collection, sorting, simple comparison, pictograms up to four categories. Local enrichment unit targets distinguishing observations from guesses; not a required national separate subject.','limits':'No unsafe experiments; fictional observations and records, simple adult-led comparisons. Hard tag editorial reasoning, not national contest calibration. No claim of exhaustive proof of real-world causal effects.'},
difficulty_alignment={'status':'verified','ordering_sha256':sha(stage/'ORDERING.json'),'draft_tiers':'30 concrete recognition,30 intermediate evidence comparison,40 multi-condition observation, inference and proof-limit reasoning','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 existing questions reviewed and rewritten; remaining bank pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. 27 original diagrams added.','No previous original or unrelated image files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'65','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
