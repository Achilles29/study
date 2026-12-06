"""Seal the individually authored/re-read Seni Tari1 material08 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-64';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-tari/08-pertunjukan-dan-apresiasi'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
assert packet['exact_published_matches']==100 and len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
ordering=json.loads((stage/'ORDERING.json').read_text());by_number={x['number']:x for x in ordering['slots']}
for line in(HERE/'st1-08-ordered.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==6
 n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
from PIL import Image,ImageChops
manifest=json.loads((stage/'MEDIA-SOURCE.json').read_text());native=json.loads((stage/'MEDIA-NATIVE.json').read_text());design=json.loads((stage/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='64' and manifest['folder']==folder and native['manifest_sha256']==sha(stage/'MEDIA-SOURCE.json')
assert set(manifest['files'])==set(native['files'])=={x['file'] for x in design['cards'].values()}
design['cards']={str(n):dict(design['cards'][str(x['authored_number'])],authored_number=x['authored_number']) for n,x in by_number.items()if str(x['authored_number']) in design['cards']}
assert set(map(int,design['cards']))=={a['number'] for a in authored if '[GAMBAR:1]' in a['prompt'] and a['number']!=3}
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
 keep_image=a['number']==3;assert not keep_image or (names==['08-panggung-penonton.png'] and q['image_json'])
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
 dest=BACK/'stage-64-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='64',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'st1-08-ordered.txt'),draft_sha256=sha(HERE/'st1-08.txt'),ordering_sha256=sha(stage/'ORDERING.json'),questions=100,media_native_sha256=sha(stage/'MEDIA-NATIVE.json'),media_source_sha256=sha(stage/'MEDIA-SOURCE.json'),media_design_sha256=sha(stage/'MEDIA-DESIGN.json'),entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)






review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,
findings='Original repeated general ethical and safety responses. Old #3 actual four abstract viewer dots, #14 lacks individual floor markers, #26 actual four figures and caption no clapping, #34 lacks entrance route, #54 lacks sequence. #32/#35/#38/#42/#45 ask person, key not precise; #41/#46 electrical hazard stop and report; #61/#65 treat applause timing as universal although context varies; #64 unrelated premise; #72/#74/#76/#80 no actual observable clue; #73 circle does not guarantee visibility; #75 simultaneous ending not stated; #82/#83/#87/#95 undefined room route; #84/#91–99 teacher inspection not absolute guarantee; #90/#100 ordinary departure not emergency. Two images opened; keep original #3 only after correct count question. Rewritten for role exchange, program, agreed cue, theme and interpretation using evidence, motifs, movement/time/space, contextual cultural appreciation, constructive comments and inclusive performances, teacher-led preparations.',
selected_post_reading_corrections_draft_numbers={'3':'Original stage and four viewer dots, used count not unsupported sitting-body or actual gesture.','4':'Different visible areas, no unsupported waiting-label claim.','12':'Four seats not three, explicit filled circle legend.','15':'P distinct fields.','18':'All four symbols defined in stem.','22':'Actual middle open posture, plausible alternative forms.','25':'Ask labeled stage preceding Salam, not claim hand gesture literally bows.','29':'Star legend for Q&A.','34':'Check/star legend given, Daun next.','37':'First all still at4.','45':'Image required, P progressively opens.','49':'Correct title four choices three stages.','55':'Actual rencana N O pause and latihan N pause O.','60':'Two constraints (two waves then two pauses) distinct from37.','63':'Replaced extraneous count with completion of paired feedback and performance.','64':'Q all order and adjacent appreciation.','71':'Actual counts lambaian 2 vs1.','74':'S N U O.','78':'R four distinct groups with response after each pair; reduced text font for fit.','82':'P two exact begin/show/end/appreciation sequences.','90':'Q R2 U1 L2.','91':'Replaced extraneous arithmetic with fair feedback distinction.','95':'S only middle reach changes; marks & endpoints same.','99':'Evaluate story, no single mandatory posture.','100':'All program phases in order.'},
images={'source_image_references':5,'kept_numbers':[3],'new_numbers':sorted(map(int,design['cards'])),'new_source_count':23,'media_design_sha256':sha(stage/'MEDIA-DESIGN.json'),'media_source_sha256':sha(stage/'MEDIA-SOURCE.json'),'media_native_sha256':sha(stage/'MEDIA-NATIVE.json'),'visual_review':'Both old illustrations opened; keep #3 actual viewer dots, detach #14/#26/#34/#54 mismatched refs; preserve files. 23 new schematics visually reviewed. #49 title and #78 text fit revised and re-viewed. Native pixel and hash checks. All visuals matched intended question/key/explanation.','cards':design['cards'],'files_deleted':0},
research={'curriculum_path':'docs/kurikulum/kelas-01-sd/seni-tari.md','official_guide_2025':'https://repositori.kemendikdasmen.go.id/33632/1/21.%20Final%20Panduan%20Mata%20Pelajaran%20Seni%20Tari_12_09_2025_Revisi%203.pdf','teacher_guide':'https://repositori.kemendikdasmen.go.id/35924/1/Seni_Tari_BG_KLS_I_Rev.pdf','guide_read':'Actual 2025 lines639–669,1130–1210 (ethics, expression, audience and performer, observation, constructive feedback). Teacher grade1 actual6466–6525,6735–6785,6804–6817 (class show, role exchange, infer theme with evidence, applause and appreciation of every group, reflection). Local semester2.','limits':'Applause follows event context, safety and accessibility always matter. Fictional schematics not venue maps or safety guarantee. Written questions not physical assessment or empirical competition calibration.'},
difficulty_alignment={'status':'verified','ordering_sha256':sha(stage/'ORDERING.json'),'draft_tiers':'30 recognition,30 intermediate,40 reasoning','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 existing questions reviewed and rewritten; remaining bank pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. One existing image reference retained, 23 original diagrams added.','No previous original or unrelated image files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'64','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
