"""Seal the individually authored/re-read Seni Tari1 material05 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-61';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/seni-tari/05-ekspresi-wajah-sederhana'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
assert packet['exact_published_matches']==100 and len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
ordering=json.loads((stage/'ORDERING.json').read_text());by_number={x['number']:x for x in ordering['slots']}
for line in(HERE/'st1-05-ordered.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==6
 n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
from PIL import Image,ImageChops
manifest=json.loads((stage/'MEDIA-SOURCE.json').read_text());native=json.loads((stage/'MEDIA-NATIVE.json').read_text());design=json.loads((stage/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='61' and manifest['folder']==folder and native['manifest_sha256']==sha(stage/'MEDIA-SOURCE.json')
assert set(manifest['files'])==set(native['files'])=={x['file'] for x in design['cards'].values()}
design['cards']={str(n):dict(design['cards'][str(x['authored_number'])],authored_number=x['authored_number']) for n,x in by_number.items()if str(x['authored_number']) in design['cards']}
assert set(map(int,design['cards']))=={a['number'] for a in authored if '[GAMBAR:1]' in a['prompt'] and a['number'] not in {2,52}}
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
 keep_image=a['number'] in {2,52};assert not keep_image or (names==[{2:'05-kartu-ekspresi.png',52:'05-urutan-ekspresi.png'}[a['number']]] and q['image_json'])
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
 dest=BACK/'stage-61-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='61',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'st1-05-ordered.txt'),draft_sha256=sha(HERE/'st1-05.txt'),ordering_sha256=sha(stage/'ORDERING.json'),questions=100,media_native_sha256=sha(stage/'MEDIA-NATIVE.json'),media_source_sha256=sha(stage/'MEDIA-SOURCE.json'),media_design_sha256=sha(stage/'MEDIA-DESIGN.json'),entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)



review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,
findings='Original repeated generic face-per-feeling blocks. Old #2/#5/#8/#12/#15/#22/#25 ask visible features but return generic meaning; #16 rindu conflated with sad; #27 ambiguous which of two expressions; #52/#55/#58 cause of expression not given; #68 searching vs finding mismatch; #72/#74/#78 unrelated premise and key introduces absent details; #79 arbitrary exact two interpretations; #82/#84 missing concrete cards; #92 planned meeting not proof of emotion. Old two images viewed, ten references: #2 simple smile/frown/round mouths same eyes; #52 first two faces identical despite different labels, third smile. Retain #2 and #52 with comparison questions based on visible shapes, detach eight other references. Rewritten for observable shape, agreed fictional role/character and context, not determining real-person feelings. Include body gesture, tempo, stage transitions, clues, acting intention, inclusion and constructive feedback.',
selected_post_reading_corrections_draft_numbers={'2':'Read actual three mouth shapes and identical eye dots; no absent eyebrows.','7':'Distinguish performer and role.','23':'Ask actual last mouth shape.','25':'Removed clue stating first/last same.','29':'Eyes open in both (distinct smaller dots vs ring eyes), brows change, mouth remains; explicit gaze cue.','38':'Changed redundant role/self item to targeted timing rehearsal.','42':'P and S have closed eyes plus different mouths.','47':'Removed inadvertent non-Indonesian token before staging.','52':'Actual original two identical frown faces with distinct labels.','56':'Removed duplicate label/key clues; image needed.','60':'S two smiles right-left.','64':'P all open N-O-S.','69':'Replaced duplicate context item with two planned change focus tasks.','71':'R changes mouth only.','74':'Q both hands near, O→S.','78':'S pattern N N O S S.','80':'Reframed repeated same smile contexts to addition of preceding scene.','82':'Count 3 both smile after A round at 2.','90':'R open eyes, S→N, right on both.','95':'Only second card change.','98':'Two differing role endings rather than repeated smile interpretation.','100':'All constraints checked.'},
images={'source_image_references':10,'kept_numbers':[2,52],'new_numbers':sorted(map(int,design['cards'])),'new_source_count':21,'media_design_sha256':sha(stage/'MEDIA-DESIGN.json'),'media_source_sha256':sha(stage/'MEDIA-SOURCE.json'),'media_native_sha256':sha(stage/'MEDIA-NATIVE.json'),'visual_review':'Both source cards viewed. Retain #2 and #52 only matching actual simple facial shapes. All 21 original schematic drawings viewed and checked against stem, options and key, #29 reworked and separately re-viewed. Native pixel equality and hashes checked.','cards':design['cards'],'files_deleted':0},
research={'curriculum_path':'docs/kurikulum/kelas-01-sd/seni-tari.md','official_guide_2025':'https://repositori.kemendikdasmen.go.id/33632/1/21.%20Final%20Panduan%20Mata%20Pelajaran%20Seni%20Tari_12_09_2025_Revisi%203.pdf','teacher_guide':'https://repositori.kemendikdasmen.go.id/35924/1/Seni_Tari_BG_KLS_I_Rev.pdf','guide_read':'Actual text 2025 lines639–664 (Fase A communication, artistic expression of ideas and feelings, ethics),1110–1150 (constructive feedback, respect), 2023 teacher lines4990–5030 (story prompting and mimik),2350,2412,2517 (express ideas/feelings). Local semester2 topic rather than nationally prescribed emotion-classification taxonomy.','limits':'All facial cards schematic fiction, no inference of real identity, personality, or mental state. Different expressive styles acceptable. Written questions cannot assess actual dance performance, no empirical olympiad calibration.'},
difficulty_alignment={'status':'verified','ordering_sha256':sha(stage/'ORDERING.json'),'draft_tiers':'30 recognition,30 intermediate,40 reasoning','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 existing questions reviewed and rewritten; remaining bank pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. Two original image references retained, 21 original diagrams added.','No previous original or unrelated image files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'61','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
