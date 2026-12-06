"""Seal the individually authored/re-read PJOK1 material02 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-34';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/pjok/02-gerak-nonlokomotor-dan-keseimbangan'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
receipt=json.loads((ROOT/folder/'import-receipt.json').read_text());assert receipt['sha256_csv']==sha(path)
receipt_ids=list(map(int,receipt['question_ids']));assert len(receipt_ids)==len(set(receipt_ids))==100
for i,ident in enumerate(packet['ids']):assert ident is None or ident==receipt_ids[i]
packet['ids']=receipt_ids
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
for line in(HERE/'pj1-02.txt').read_text().splitlines():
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
 dest=BACK/'stage-34-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='34',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'pj1-02.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,findings='The first 60 original rows use 10-row blocks of identical options and explanations with superficial changes of names/phrasing. Many distractors are absurd or unsafe. Original #85 explanation says the last option has a different count while D is the key, #88 uses returning without stating initial position. Revisions expand nonlocomotor concepts, body parts, supports, orientation, reach/tempo, positions and sequences, comparisons of criteria, observation, adapted participation and teacher-supported safety. Retain image #61 and make it meaningful.',selected_post_reading_corrections={'2':'Separate extension from flexion.','9':'Observed teacher example, no child one-foot challenge.','17':'Arm-space rather than foot position only.','29':'Explicit written hypothetical cards, no missing image.','33':'Explicit described examples rather than unavailable pictures.','34':'Reach vs direction/type.','35':'Initial position given.','44':'Swing vs circular motion.','49':'Still photo not duration evidence.','61':'Read original card panel; distinguish safe support from permission to repeat.','64':'Three movements, explicit initial/final position.','68':'Compare same motion and participant across approved tempos.','72':'Unknown foot placement cannot be assumed.','76':'Same ending does not imply same movement throughout.','82':'Track each side independently.','87':'Two simultaneous changes cannot isolate cause.','88':'Two joints change differently while feet remain in place.','90':'Infer from stated conditions, not give solution in stem.','93':'Identify conflicting locomotor movement and replace with in-place one.','94':'Explicit teacher observation between photos and feet remain in place.','95':'P has both elbow movements but wrong side.','97':'Distinguish preparation and completion.','100':'Consistent term ayunan, one new observation does not prove other criteria.'},images={'source_image_references':1,'kept_numbers':[61],'detached_numbers':[],'visual_review':'Original 1000x400 source opened: Menjaga keseimbangan, panel 1 Tubuh mulai condong; panel 2 Kembali menumpu dengan aman. Source/native pixels matched. New stem asks actual next panel and adult guidance before repeating, no technique inferred from text-only card.'},research={'curriculum_path':'docs/kurikulum/kelas-01-sd/pjok.md','official_guide':'https://repositori.kemendikdasmen.go.id/33612/1/6.%20Panduan%20Mata%20Pelajaran%20PJOK.pdf','guide_read':'PDF layout extraction already read for stage33, lines774–797,1028–1056,1215–1290: Fase A fundamental locomotor/nonlocomotor/manipulative movement, body/space/effort/relationship, strategies, formative/authentic observation, adaptation and safe help. Project Pintar local grade1 grouping.','limits':'Written questions assess conceptual knowledge, strategy and reflection, not actual physical skill. No hazardous practice or clinical advice. Teacher guidance and comfortable adaptations. Difficulty editorial, not empirical Olympiad calibration.'},limits=['100 existing questions reviewed and rewritten; rest of bank remains pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. One original image retained, no files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'34','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
