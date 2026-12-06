"""Seal the individually authored/re-read Seni Tari1 material01 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-57';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-tari/01-gerak-tubuh-dan-ruang-aman'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
assert packet['exact_published_matches']==100 and len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
ordering=json.loads((stage/'ORDERING.json').read_text());by_number={x['number']:x for x in ordering['slots']}
for line in(HERE/'st1-01-ordered.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==6
 n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
from PIL import Image,ImageChops
manifest=json.loads((stage/'MEDIA-SOURCE.json').read_text());native=json.loads((stage/'MEDIA-NATIVE.json').read_text());design=json.loads((stage/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='57' and manifest['folder']==folder and native['manifest_sha256']==sha(stage/'MEDIA-SOURCE.json')
assert set(manifest['files'])==set(native['files'])=={x['file'] for x in design['cards'].values()}
design['cards']={str(n):dict(design['cards'][str(x['authored_number'])],authored_number=x['authored_number']) for n,x in by_number.items()if str(x['authored_number']) in design['cards']}
assert set(map(int,design['cards']))=={a['number'] for a in authored if '[GAMBAR:1]' in a['prompt'] and a['number'] not in {9,16,26}}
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
 keep_image=a['number'] in {9,16,26};assert not keep_image or (names==[{9:'01-tari-gerak-di-tempat.png',16:'01-tari-jejak-langkah.png',26:'01-tari-ruang-aman.png'}[a['number']]] and q['image_json'])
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
 dest=BACK/'stage-57-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='57',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'st1-01-ordered.txt'),draft_sha256=sha(HERE/'st1-01.txt'),ordering_sha256=sha(stage/'ORDERING.json'),questions=100,media_native_sha256=sha(stage/'MEDIA-NATIVE.json'),media_source_sha256=sha(stage/'MEDIA-SOURCE.json'),media_design_sha256=sha(stage/'MEDIA-DESIGN.json'),entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,
findings='Original 100 strongly repetitive. Old #2/#5/#8 ask body parts with movement-category answers; #4/#6 do not specify location; #17/#20 conflate return with no travel; #31–60 reuse generic safety responses; #52 fall requires stopping and alerting teacher; #66 answer not matched to scenario; #70 impossible to guarantee closing count before space clears; #75/#78 cannot require restarting when discomfort; #86 refers to absent diagram; #89 unsupported assumption that count can be altered. Rewritten to distinguish pose, motion, direction, body parts, space, movement from everyday actions, fixed/changed elements, artistic expression, inclusive adaptations, evidence and supervised safety. No claim that schematic validates physical safety.',
selected_post_reading_corrections_draft_numbers={'4':'Same figure and feet; only arms change.','8':'Q bent leg, no answer supplied in stem.','9':'Original card actual labels and arrow.','12':'Green start white finish, P left.','16':'Old card has textual sequence, not footprints.','19':'Specify position of child, not immovable floor marker.','20':'Q wider.','25':'P entire required circle inside.','26':'Read actual green and red path, not crowd or bag.','29':'P loop A to B back to A; Q ends B.','40':'Fixed separators and one separate marker per child.','43':'A→B→C, D spare.','46':'Original did not have 3 routes; actual new visual shows 3 route options.','48':'Returning to origin does not preclude travel.','52':'Removed captions that gave solution; A/B markers and figures.','58':'Replace tautological instruction recall with repeated orientation.','59':'Stop and tell teacher, not force restart or diagnose.','60':'New picture actually shows a bag; answer identifies obstacle and waits for teacher.','64':'S two dashed circles separate and inside.','68':'Direction adjustment of palms maintains gesture in place.','73':'Fixed separators; inclusive seated adaptation.','77':'Alternate route still needs teacher inspection.','78':'Narrative order and hand-spacing motif.','82':'R arrows right, separate, inside; no fictitious endpoint dots.','84':'Fixed separators comparison, not judging bodies.','89':'Start open for closing first, reverse sequence.','93':'Safety and stop take precedence over schedule.','94':'Mirror left/right relation, not repeated journey inference.','96':'Q three labeled stages.','100':'Fixed separators, teacher-governed path.'},
images={'source_image_references':5,'kept_numbers':[9,16,26],'new_numbers':sorted(map(int,design['cards'])),'new_source_count':14,'media_design_sha256':sha(stage/'MEDIA-DESIGN.json'),'media_source_sha256':sha(stage/'MEDIA-SOURCE.json'),'media_native_sha256':sha(stage/'MEDIA-NATIVE.json'),'visual_review':'Existing #9 pose/arrow, #16 textual ordered cards, #26 straight green route/red turn, #46 duplicate image and #60 same source reviewed; keep #9,16,26 and use new visuals for #46,60. All fourteen original diagrams visually examined in full/contact sheets: #4 both arms,8 Q,12 P,20 Q,25 P,29 Q,34 pose2,43 B,46 R,52 Q,60 bag,64 S,82 R,96 Q. Reopened #52 after removing answer captions. Native pixel equality and manifest hashes checked.','cards':design['cards'],'files_deleted':0},
research={'curriculum_path':'docs/kurikulum/kelas-01-sd/seni-tari.md','official_guide_2025':'https://repositori.kemendikdasmen.go.id/33632/1/21.%20Final%20Panduan%20Mata%20Pelajaran%20Seni%20Tari_12_09_2025_Revisi%203.pdf','teacher_guide':'https://repositori.kemendikdasmen.go.id/35924/1/Seni_Tari_BG_KLS_I_Rev.pdf','guide_read':'2025 actual text lines639–656,968–1006,1077–1098,1120–1148 (movement, space, time, energy, in-place and travelling, transformation of daily movement, guided reflection). 2023 teacher guide lines2300–2370,2460–2518; local grade1 topic sequence.','limits':'Fase A spans grade1–2; local introductory grade1 semester1. Written questions cannot assess actual performance, health, or validate room safety. Adult guidance for physical dance, inclusive alternatives. Hard tag editorial reasoning, not national competition calibration.'},
difficulty_alignment={'status':'verified','ordering_sha256':sha(stage/'ORDERING.json'),'draft_tiers':'30 recognition,30 intermediate,40 reasoning','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 existing questions reviewed and rewritten; remaining bank pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. Three existing diagrams retained and fourteen original diagrams added.','No original or unrelated image files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'57','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
