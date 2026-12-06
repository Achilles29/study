"""Seal the individually authored/re-read Pengayaan Sosial SD1 material04 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-92';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/pengayaan-sosial-olimpiade-ips/04-tempat-dan-arah'
mapping=json.loads((OUT/'RESOLUSI-MARKER-SD1-SOSIAL-KODING.json').read_text());assert mapping['baseline_sha256']==sha(BACK/'bank.json') and mapping['queue_sha256']==sha(OUT/'ANTRIAN-PAKET.json')
packet=next(p for p in mapping['packets']if p['csv']==folder+'/impor.csv');assert packet['resolved_numbers']==[68]
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
assert packet['resolved_published_matches']==100 and len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
ordering=json.loads((stage/'ORDERING.json').read_text());by_number={x['number']:x for x in ordering['slots']}
for line in(HERE/'so1-04-ordered.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==6
 n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
from PIL import Image,ImageChops
manifest=json.loads((stage/'MEDIA-SOURCE.json').read_text());native=json.loads((stage/'MEDIA-NATIVE.json').read_text());design=json.loads((stage/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='92' and manifest['folder']==folder and native['manifest_sha256']==sha(stage/'MEDIA-SOURCE.json')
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
 if a['number'] in packet['resolved_numbers']:
  proof=next(x for x in mapping['resolved']if x['csv']==packet['csv']and x['number']==a['number']);assert proof['id']==ident and proof['source_csv_sha256']==sha(path) and proof['unique_match_count']==1 and proof['pixel_exact']
  assert not names;names=[proof['source_image']];assert sha(ROOT/folder/'gambar'/names[0])==proof['source_sha256'] and json.loads(q['image_json'])['sha256']==proof['native_sha256']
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
 nr=r.copy();nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=new_card['file'] if new_card else names[0] if keep_image else '')
 for c,text in zip('abcd',options):nr[c]=text
 newrows.append(nr)
assert Counter(r['kesulitan']for r in rows)==Counter(r['kesulitan']for r in newrows)
for f in (ROOT/folder).iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-92-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='92',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'so1-04-ordered.txt'),draft_sha256=sha(HERE/'so1-04.txt'),ordering_sha256=sha(stage/'ORDERING.json'),questions=100,media_native_sha256=sha(stage/'MEDIA-NATIVE.json'),media_source_sha256=sha(stage/'MEDIA-SOURCE.json'),media_design_sha256=sha(stage/'MEDIA-DESIGN.json'),entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)


review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,
findings='All100 originals and revised items read. Corrected relative viewpoint ambiguity, unsupported routes inferred from positions, legend meanings not universal, map direction vs physical elevation, scale and symbol size, incomplete map data, and incorrect starting-reference direction. Replaced unsafe actual travel, rivers, roads, school entry and bridge contexts with fictional tabletop maps and tokens. No real school layouts, addresses or operational security/evasion. Old #68 map label overflow replaced, verified supplemental mapping exact. #64 delimiter corrected; #25/#31/#67/#83 grid labels adapted to cells, #75/#87 crossing lines redesigned; #22/#43/#46/#63/#65/#68/#81/#85/#95/#97 avoid giving full image data in stem.',
images={'source_image_references':1,'kept_numbers':[],'new_numbers':sorted(map(int,design['cards'])),'new_source_count':40,'media_design_sha256':sha(stage/'MEDIA-DESIGN.json'),'media_source_sha256':sha(stage/'MEDIA-SOURCE.json'),'media_native_sha256':sha(stage/'MEDIA-NATIVE.json'),'visual_review':'Old #68 viewed, label exceeds box and stem repeats its data; replaced. All40 new images viewed in ten contacts; adaptive grid labels and crossing networks fixed and changed contacts re-viewed. Checked orientation, symbols and legend, paths and stated constraints. Native pixel/hash matches. No original asset deleted.', 'cards':design['cards'],'files_deleted':0},
research={'curriculum_path':'docs/kurikulum/pengayaan-sd/kelas-01-sd/pengayaan-sosial-olimpiade-ips.md','natgeo_prek1':'https://education.nationalgeographic.org/resource/places-in-the-park/','maps_conventions':'https://education.nationalgeographic.org/resource/map/','geography_ks1':'https://www.gov.uk/government/publications/national-curriculum-in-england-geography-programmes-of-study/national-curriculum-in-england-geography-programmes-of-study','guide_read':'National Geographic PreK–1 lines35–42,52–66,97–112 basic symbols and direction; map reference lines49–56,61–75 legend, grid, orientation and scale; England KS1 lines117–120 comparative geography pedagogy. Local Fase A enrichment, no foreign mandated curriculum, all maps original fictitious classroom game drawings, not routes in real settings.'},
difficulty_alignment={'status':'reviewed','ordering_sha256':sha(stage/'ORDERING.json'),'draft_tiers':'30 position and legend recognition;30 relative directions and connections;40 rotated orientation, multi-constraint routes, independent position and facing, distance, inverse paths, incomplete evidence and scale','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 existing questions only; remaining pending.','IDs, option IDs, key positions, scopes, status and difficulty preserved. 40 new illustrations replacing one old reference.','No original or unrelated media removed.','Difficulty editorial, not empirical competition calibration.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'92','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
