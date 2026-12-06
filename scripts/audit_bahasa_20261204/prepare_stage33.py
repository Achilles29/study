"""Seal the individually authored/re-read PJOK1 material01 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-33';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/pjok/01-gerak-lokomotor-aman'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
receipt=json.loads((ROOT/folder/'import-receipt.json').read_text());assert receipt['sha256_csv']==sha(path)
receipt_ids=list(map(int,receipt['question_ids']));assert len(receipt_ids)==len(set(receipt_ids))==100
for i,ident in enumerate(packet['ids']):assert ident is None or ident==receipt_ids[i]
packet['ids']=receipt_ids
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
for line in(HERE/'pj1-01.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==6
 n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
entries=[];newrows=[]
for a,r,ident in zip(authored,rows,packet['ids']):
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
 keep_image=a['number']==61;assert bool('[GAMBAR:1]'in a['prompt'])==keep_image
 assert not keep_image or q['image_json']
 e=dict(id=ident,number=a['number'],competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=keep_image,reason='Rancang ulang soal monoton; variasikan kompetensi dan konteks, benahi pengecoh serta kunci, hilangkan konteks/gambar tidak cocok.')
 entries.append(e)
 nr=r.copy();nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=r['gambar']if keep_image else'')
 for c,text in zip('abcd',options):nr[c]=text
 newrows.append(nr)
assert Counter(r['kesulitan']for r in rows)==Counter(r['kesulitan']for r in newrows)
for f in (ROOT/folder).iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-33-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='33',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'pj1-01.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,findings='Old questions mostly repeat safety prohibitions, route checks and obvious distractors, especially at difficult level; little variation in actual locomotor concepts. Old #3 jumping not necessarily horizontal displacement, #2 speed alone insufficient to distinguish running from walking, #91 adds time when teacher did not require speed. Revisions emphasize actual displacement, type versus direction, path shape, speed, ordinary gait, task sequences, controlled movement, observation and evidence, inclusion, teacher-supervised safety; retain and meaningfully use original image #61.',selected_post_reading_corrections={'2':'Ordinary run has flight phase; not only faster than walking.','3':'Explicit jump to different location.','13':'Forward direction stated.','17':'Same movement, change tempo.','26':'Explicit landing target.','33':'Distinguish jumping in place from reaching different marker.','37':'Teacher-approved adapted movement, no inference of ability.','43':'Walking indoors still locomotor if displacement.','49':'Two photos establish location, not gait.','52':'Task goal, not maximum distance.','58':'Approved outside route explicitly leads to drinking place.','61':'Read text on actual card; not repeat all contents in stem.','68':'Comparable participants, same length, tempo, observations.','70':'Separate turns, no use of B before opened.','76':'Return to start does not erase displacement during movement.','81':'Both permitted route segments explicitly two-way.','87':'Two variables change together; no isolated causal claim.','88':'Different movement supports with explicit ordinary crawling example.','91':'Observations correspond to aim, not speed unless specified.','93':'Repeated long sound does not mean restart while moving.','100':'Later evidence covers one criterion; other two need reassessment.'},images={'source_image_references':1,'kept_numbers':[61],'detached_numbers':[],'visual_review':'Original 1000x400 source opened: Jalur latihan, A Kering, ada tas; B Basah, kosong; C Kering, kosong, diizinkan. Source/native pixels matched. The stem requires reading the conditions from the card, not duplicated labels in text.'},research={'curriculum_path':'docs/kurikulum/kelas-01-sd/pjok.md','official_guide':'https://repositori.kemendikdasmen.go.id/33612/1/6.%20Panduan%20Mata%20Pelajaran%20PJOK.pdf','guide_read':'PDF layout extraction lines774–797,1028–1056,1215–1290: Fase A fundamental locomotor/nonlocomotor/manipulative movement, body/space/effort/relationship, simple strategies, authentic/formative observation, symbols/images, reflection, fair play and finding trusted adult help. Project Pintar local grade1 grouping.','limits':'Written questions assess conceptual knowledge, strategy and reflection, not actual performance or clinical health. All movement under teacher guidance; no exercise plans or hazardous procedures. Difficulty editorial, not empirical Olympiad calibration.'},limits=['100 existing questions reviewed and rewritten; rest of bank remains pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. One original image retained, no files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'33','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
