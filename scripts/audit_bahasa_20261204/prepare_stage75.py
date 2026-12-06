"""Seal the individually authored/re-read Pengayaan Informatika SD1 material03 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-75';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/informatika-dan-literasi-digital/03-instruksi-dan-urutan-langkah'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
assert packet['exact_published_matches']==100 and len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
ordering=json.loads((stage/'ORDERING.json').read_text());by_number={x['number']:x for x in ordering['slots']}
for line in(HERE/'id1-03-ordered.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==6
 n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
from PIL import Image,ImageChops
manifest=json.loads((stage/'MEDIA-SOURCE.json').read_text());native=json.loads((stage/'MEDIA-NATIVE.json').read_text());design=json.loads((stage/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='75' and manifest['folder']==folder and native['manifest_sha256']==sha(stage/'MEDIA-SOURCE.json')
assert set(manifest['files'])==set(native['files'])=={x['file'] for x in design['cards'].values()}
design['cards']={str(n):dict(design['cards'][str(x['authored_number'])],authored_number=x['authored_number']) for n,x in by_number.items()if str(x['authored_number']) in design['cards']}
assert set(map(int,design['cards']))=={a['number'] for a in authored if '[GAMBAR:1]' in a['prompt']} - {64}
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
 keep_image=a['number']==64
 if keep_image:assert names==['03-kartu.png']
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
 dest=BACK/'stage-75-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='75',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'id1-03-ordered.txt'),draft_sha256=sha(HERE/'id1-03.txt'),ordering_sha256=sha(stage/'ORDERING.json'),questions=100,media_native_sha256=sha(stage/'MEDIA-NATIVE.json'),media_source_sha256=sha(stage/'MEDIA-SOURCE.json'),media_design_sha256=sha(stage/'MEDIA-DESIGN.json'),entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)


review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,
findings='All100 originals read. Repeated abstract steps, save/privacy questions, hard tags with one simple chain or one card, #5 unspecified next block, #12 plant species depth, #19 library policy, #21 autosave, #26 prior knowledge, #28 hazardous distractors, #31/38 multiple reasonable orders, #37/44 vague error localization, #45/55 relative turn convention, #48 consent, #50 arbitrary work order, #61–70 identical chain templates, #69 missing actual capture and check, #79 peer work, #80/96 simple patterns, #81/83/87 vague instruction, #88 contradictory return, #89 measurement conditions, #90 stop criterion, #91 heading, #92–100 simple conditions. Revised using concrete toy board and absolute direction cards, explicit constraints, repeat and stop, order and missing steps, multiple prerequisites, waypoint, comparison, state tracing and counterexamples.',
selected_post_reading_corrections_draft_numbers={'11':'S labeled Simpan without asserting picture is file folder.','17':'Remaining repetitions.','25':'One unmarked card.','32':'Obstacle forces right-up.','36':'Both yield two.','44':'Replace second card down, S.','47':'Apel/Pisang labels distinguish fruits from pure shapes.','49':'Both routes end T.','51':'Second clap followed by raising hand.','54':'Q two circles + square.','60':'Stop immediately at house after two cards.','61':'Swap2/3 avoids crossing.','64':'Old image shows all checked; revise after initial save, repeat work-check-save.','66':'Only down-right-right among options.','69':'2→3→2→3→4.','71':'Waypoint book distinguishes two routes with same destination.','74':'Up-right pair twice reaches T.','77':'Third arrow up.','80':'Only R fits availability and required steps.','82':'Lower and upper limits, Q starts4 ends5.','85':'All permutations same end T.','88':'Remove one square.','90':'Circle visits1,3.','95':'Bounds1–4, Q only, R reaches5 (fails).','100':'Stop after fourth leaves two.'},
images={'source_image_references':1,'kept_numbers':[64],'new_numbers':sorted(map(int,design['cards'])),'new_source_count':31,'media_design_sha256':sha(stage/'MEDIA-DESIGN.json'),'media_source_sha256':sha(stage/'MEDIA-SOURCE.json'),'media_native_sha256':sha(stage/'MEDIA-NATIVE.json'),'visual_review':'Original64 and all31 new diagrams individually viewed; old checkmarks aligned, 47 labeled fruits, 82/90/95 terminology updated/re-viewed. Verified grid positions, obstacles, arrows, checkpoints, path, objects, labels, and data tables. Native hashes and source/native pixel equality checked.','cards':design['cards'],'files_deleted':0},
research={'curriculum_path':'docs/kurikulum/pengayaan-sd/kelas-01-sd/informatika-dan-literasi-digital.md','official_joint_guidance_2026':'https://www.kemendikdasmen.go.id/download/file/1697#page=32','official_school_device_guidance':'https://gurudikdas.kemendikdasmen.go.id/news/sekolah-bebas-distraksi-belajar-lebih-bermakna-mengembalikan-gawai-pada-fungsi-sejatinya','official_informatics_guide':'https://repositori.kemendikdasmen.go.id/33634/','guide_read':'Stage73 verified actual joint guidance lines681–705,738–754,315–342,838–860, age-adapted supervised technology and concrete steps. Local topic03 following, missing and clear directions, toy routes. National Informatics guide Fase D–F.','limits':'Paper toy puzzles, absolute direction, simple sequences and conditions, supervised classroom work, no technical exploit, access or offensive workflows. Difficult tag editorial, not empirical contest calibration.'},
difficulty_alignment={'status':'verified','ordering_sha256':sha(stage/'ORDERING.json'),'draft_tiers':'30 basic directions and action order,30 combine steps, state and compare,40 bounded constraints, alternative paths, evidence, repetition and stopping, missing instructions and order deduction','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 existing questions reviewed and rewritten; remaining bank pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. 31 new source diagrams, one old retained.','No previous original or unrelated image files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'75','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
