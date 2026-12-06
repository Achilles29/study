"""Seal the individually authored/re-read PJOK1 material06 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-38';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/pjok/06-kebersihan-tubuh'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
receipt=json.loads((ROOT/folder/'import-receipt.json').read_text());assert receipt['sha256_csv']==sha(path)
receipt_ids=list(map(int,receipt['question_ids']));assert len(receipt_ids)==len(set(receipt_ids))==100
for i,ident in enumerate(packet['ids']):assert ident is None or ident==receipt_ids[i]
packet['ids']=receipt_ids
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
for line in(HERE/'pj1-06.txt').read_text().splitlines():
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
 dest=BACK/'stage-38-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='38',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'pj1-06.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,findings='First60 originals repeat 10-row choice/explanation blocks and unsafe or implausible distractors. Old #5 splash of clean water not necessarily dirty, #71 ambiguous whether rinse completed, #94 references absent images. Revisions broaden daily hygiene, hands and nails, clothes and towels, storage, oral care, cough etiquette, accessible facilities, body boundaries and adult help. No clinical diagnosis, medication, chemical methods, pathogen-specific procedures or absolute health guarantees.',selected_post_reading_corrections={'5':'After toilet wash, even no visible dirt.','7':'Sweat/dirt specified rather than clean-water splash.','13':'Tissue for nose/mouth, dispose and clean hands.','19':'Trusted adult and ability to communicate boundaries.','22':'Include backs and between fingers.','23':'After breakfast, before bed reference.','26':'Inner elbow if no tissue, wash afterwards.','29':'Use labeled appropriate product, no mixing.','30':'Hygiene helps, no guaranteed disease prevention.','31':'Post-toilet wash again even if before meal.','34':'Labels distinguish personal tools.','43':'Dropped towel may change condition.','46':'Accessible facilities/adult support.','48':'Privacy and assistance compatible.','54':'Gentle face care and clean hands.','55':'Report tooth pain, not diagnose or treat.','57':'Personal brush dropped, ask for clean suitable one.','61':'Actual cards D-B-C-A, no invented visual.','66':'Two daily dental times individually.','68':'20 seconds applies to rubbing with soap, not total wash.','71':'Previous stages explicitly completed.','74':'Wrinkles vs cleanliness and dryness.','79':'Privacy and trusted adult help.','80':'Avoid unknown unlabeled liquids.','85':'Illness is not proof of poor hygiene.','87':'Report discomfort; no diagnosis.','90':'Trusted adult and safe place when uncomfortable.','94':'Compare written evidence, no absent illustrations.','98':'Evidence of stages, not assumption about unobserved action.','100':'Current readiness of hands, table and utensils assessed separately.'},images={'source_image_references':1,'kept_numbers':[61],'detached_numbers':[],'visual_review':'Original 1000x400 opened title Kartu cuci tangan belum urut; A Keringkan, B Sabuni dan gosok, C Bilas, D Basahi. Source/native pixels matched. New question requires reading actual letter labels.'},research={'curriculum_path':'docs/kurikulum/kelas-01-sd/pjok.md','official_guide':'https://repositori.kemendikdasmen.go.id/33612/1/6.%20Panduan%20Mata%20Pelajaran%20PJOK.pdf','guide_read':'PDF layout extraction previously read for Fase A lines774–797,1028–1056,1215–1290, healthy living and seeking trusted adult help, local grade1 grouping.','handwashing':'https://www.cdc.gov/clean-hands/about/index.html actual read lines39–59, key times, wet, soap, rub all surfaces for at least20 seconds, rinse, dry.','kemenkes_ctps':'https://ayosehat.kemkes.go.id/kapan-sih-waktu-yang-tepat-untuk-mencuci-tangan-pakai-sabun search extract, full open unavailable.','kemenkes_dental':'https://kemkes.go.id/app_asset/file_content_download/17169067256655eae5553985.98376730.pdf#page=373 search extract SKI2023 confirms after breakfast and before sleep; https://keslan.kemkes.go.id/view_artikel/3189/pencegahan-penyakit-gigi-dan-mulut-agar-terhindar-dari-karies-gigi search extract.','kemenkes_cough':'https://keslan.kemkes.go.id/read/3702/rsup-dr-m-djamil-ajak-pasien-terapkan-etika-batuk-dan-bersin-yang-benar actual read lines37–41 tissue/inner elbow/disposal/wash hands.','kemenkes_hygiene':'https://ayosehat.kemkes.go.id/list-perangkat-ajar/menjaga-kebersihan-diri search extract; full open unavailable.','limits':'General age-appropriate preventive hygiene, no diagnosis or treatment, product quantities, pathogen-specific or hazardous procedures. Children deserve privacy, access and adult support. No actual clinical assessment; difficulty editorial, not empirical Olympiad calibration.'},limits=['100 existing questions reviewed and rewritten; rest of bank remains pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. One original image retained, no files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'38','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
