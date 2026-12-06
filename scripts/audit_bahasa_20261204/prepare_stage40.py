"""Seal the individually authored/re-read PJOK1 material08 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-40';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/pjok/08-istirahat-dan-keselamatan-bermain'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
receipt=json.loads((ROOT/folder/'import-receipt.json').read_text());assert receipt['sha256_csv']==sha(path)
receipt_ids=list(map(int,receipt['question_ids']));assert len(receipt_ids)==len(set(receipt_ids))==100
for i,ident in enumerate(packet['ids']):assert ident is None or ident==receipt_ids[i]
packet['ids']=receipt_ids
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
for line in(HERE/'pj1-08.txt').read_text().splitlines():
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
 keep_image=a['number']==71;assert bool('[GAMBAR:1]'in a['prompt'])==keep_image
 assert not keep_image or q['image_json']
 e=dict(id=ident,number=a['number'],competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=keep_image,reason='Rancang ulang soal monoton; variasikan kompetensi dan konteks, benahi pengecoh serta kunci, hilangkan konteks/gambar tidak cocok.')
 entries.append(e)
 nr=r.copy();nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=r['gambar']if keep_image else'')
 for c,text in zip('abcd',options):nr[c]=text
 newrows.append(nr)
assert Counter(r['kesulitan']for r in rows)==Counter(r['kesulitan']for r in newrows)
for f in (ROOT/folder).iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-40-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='40',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'pj1-08.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,findings='First60 originals use repeated 10-row blocks of identical choices and explanations. Old sleep questions lack varied concrete decisions and age-specific guidance; old67 partial pair count ambiguous, old87 explanation incorrectly says first order for answer B, old63 shade/safety not fully specified. Revisions address adequate sleep, regular routines, rest, water and food access, weather and space, equipment, adult supervision, current-state evidence, reporting, inclusive participation and safe decisions. No clinical procedures or dangerous instructions.',selected_post_reading_corrections={'2':'Age6–12 9–12 hours per24, general guidance.','5':'Hydration and break, adult.','11':'Shade helps, not substitute for water.','14':'Call teacher, provide space, no injury treatment.','19':'Helmet for ordinary supervised cycling; protective gear not guarantee.','25':'Food, rest both needed.','31':'Adequate sleep does not remove need for breaks.','36':'Weather changes invalidate stale readiness.','37':'Stillness not proof of comfort.','45':'Protective equipment specific to activity.','46':'Inclusive safe space and adaptation.','47':'Report continuing dizziness, no diagnosis.','54':'Sleep supports learning, no guarantee.','55':'Stop and notify adult about heat discomfort.','61':'Complete feasible evening activities without delaying sleep.','62':'Total sleep 9+1=10 hours in24, not diagnosis.','63':'All three shade, safe and adult supervision criteria explicit.','64':'Missing confirmation, adult follows up.','67':'Use individual names, not ambiguous pair count.','68':'Food, water and rest access.','71':'Read actual labels of three options in image.','74':'Same sleep duration does not establish same current comfort.','78':'Report both place and health concerns.','82':'Adult handles broken item.','84':'Call teacher from safe place.','86':'Accessible route and adult guidance.','87':'Two conditions changed simultaneously.','88':'Set overlap from two participant lists.','89':'Follow updated rest-location and stop cue.','93':'Distinguish physically seen but not marked vs not seen.','98':'Either reason to stop suffices.','100':'New location checked, other criteria still needed.'},images={'source_image_references':1,'kept_numbers':[71],'detached_numbers':[],'visual_review':'Original 1000x400 source opened: Pilihan tempat bermain, A Jalur kendaraan, B Ruang datar aman, berizin, C Tangga. Source/native pixels matched. Uses actual written labels, not unsupported visual inference.'},research={'curriculum_path':'docs/kurikulum/kelas-01-sd/pjok.md','official_guide':'https://repositori.kemendikdasmen.go.id/33612/1/6.%20Panduan%20Mata%20Pelajaran%20PJOK.pdf','guide_read':'Previously read Fase A lines774–797 and1028–1056, safe activity, healthy habits, trusted adults and assessing observed behavior; local grade1 grouping.','sleep':'https://www.cdc.gov/healthy-schools/sleep/ actual read lines27–53,82–86 age6–12 9–12h per24 and routine; https://keslan.kemkes.go.id/view_artikel/3237/manfaat-tidur-siang-untuk-anak actual read lines55–66 same age range/recommendation. Other clinical claims not used.','child_safety':'https://www.cdc.gov/early-care/safety/index.html actual read lines26–44 supervision/injury prevention; https://www.cdc.gov/heads-up/prevention/ search excerpt appropriate equipment and supervision.','heat':'https://www.cdc.gov/extreme-heat/risk-factors/extreme-heat-and-children.html search extract child cooling/hydration adult support and https://portugues.cdc.gov/early-care/communication-resources/outdoor-play-and-safety-for-children-in-ece.html search extract shade, rest, water. No clinical heat treatment or numerical activity prescription.','limits':'General age-appropriate rest and safety education, teacher/adult support. No harmful activity, violent methods, clinical treatment, exercise or weight-loss plans. Written questions do not assess real physical ability or clinical status; difficulty editorial, not empirical Olympiad calibration.'},limits=['100 existing questions reviewed and rewritten; rest of bank remains pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. One original image retained, no files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'40','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
