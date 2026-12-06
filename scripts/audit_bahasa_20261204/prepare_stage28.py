"""Seal the individually authored/re-read Pancasila1 material04 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-28';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/pendidikan-pancasila/04-nilai-pancasila-di-keluarga'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
receipt=json.loads((ROOT/folder/'import-receipt.json').read_text());assert receipt['sha256_csv']==sha(path)
receipt_ids=list(map(int,receipt['question_ids']));assert len(receipt_ids)==len(set(receipt_ids))==100
for i,ident in enumerate(packet['ids']):assert ident is None or ident==receipt_ids[i]
packet['ids']=receipt_ids
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
for line in(HERE/'p1-04.txt').read_text().splitlines():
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
 keep_image=False;assert not names and not q['image_json'] and '[GAMBAR:' not in a['prompt']
 e=dict(id=ident,number=a['number'],competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=keep_image,reason='Rancang ulang soal monoton; variasikan kompetensi dan konteks, benahi pengecoh serta kunci, hilangkan konteks/gambar tidak cocok.')
 entries.append(e)
 nr=r.copy();nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=r['gambar']if keep_image else'')
 for c,text in zip('abcd',options):nr[c]=text
 newrows.append(nr)
assert Counter(r['kesulitan']for r in rows)==Counter(r['kesulitan']for r in newrows)
for f in (ROOT/folder).iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-28-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='28',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'p1-04.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_review_extent='All100 old prompts, choices, keys and explanations read, no source images. Existing contexts more varied than earlier packets but repeated waiting turns, rest, helping and implausibly harmful distractors even at difficult level. Old72 places a grade1 child in charge of another beside stairs, old64 child medication storage and old67/89 electrical hazards warrant adult responsibility. The useful old91 knows who dropped object but not intent is retained as evidence principle. New items include gratitude, beliefs and worship, diversity, human dignity, respect/consent, fairness by agreement and by needs, helping without taking over, deliberation, keeping promises, care, resources, family roles/capabilities, actual dialogue, stated evidence limits and multiple constraints. Harder options revised as partial plausible decisions where possible. No direct moral classification asserting one action uniquely indicates one sila.',selected_post_reading_corrections={'3':'Gratitude expressed according to beliefs; no compulsory identical prayer.','9':'Offer company, respect not wanting to disclose.','11':'Avoid gender and hobby stereotypes.','15':'Respect different worship without forced participation.','25':'Age-safe light task, heavy object to adults.','30':'Safe reachable switch only or remind adult.','33':'Fairness considers ability and injury rather than forced equality.','35':'Observed outcome not proof of who caused it.','41':'Respect refusal of touch; support still possible.','45':'Explicit equal allocation agreement.','49':'Respect no; alternative available.','50':'Adult handles and secures medicine.','55':'Known food allergy, ask adult before sharing; no clinical advice.','61':'Use explicit deadline and sequential access.','62':'One transfer satisfies equal distribution.','63':'Compare relevant distance/time, not arbitrary selection.','66':'Use both available ideas; partial alternatives miss stated goal.','67':'Urgent help request before nonurgent game question.','69':'Apology followed by agreed repair.','72':'All children have age-safe roles; adults handle heavy cabinet.','73':'Worship and recreation coordinated with known time or space.','74':'All parties understand and have a chance to respond.','78':'Explicit roles, time, shared product and clearing table; partial plausible options.','82':'Revisit agreement when health changes; no pressure.','85':'No gender-based household/interest assumption.','86':'Access needs differ; match both.','90':'Four sheets allocated explicitly; partial proposals miss needs/cadance.','95':'Helping does not create entitlement to belongings.','97':'Personal boundaries and trusted adult support.','100':'Compare three stated goals; each distractor misses one.'},images={'source_image_references':0,'kept_numbers':[],'visual_review':'No original picture. Each prompt is self-contained; no implied picture, audio or unseen activity. No new picture required for text scenarios.'},research={'curriculum_path':'docs/kurikulum/kelas-01-sd/pendidikan-pancasila.md','official_guide':'https://repositori.kemendikdasmen.go.id/33626/1/2.%20Final%20Panduan%20Mata%20Pelajaran%20Pendidikan%20Pancasila_12_09_2025_Revisi%203.pdf','guide_read':'Fase A guide lines608–675 (contextual practice, cooperation, respect, sharing, reflection, assessment), lines3181–3209 and3211–3255 (examples of ATP, grade2 application in example; flexible sequence). Project Pintar grade1 packet introduces concrete familiar family values within common Fase A, not claim nationally fixed grade1 chapter.','current_cp_confirmation':'https://www.kemendikdasmen.go.id/siaran-pers/15636-capaian-pembelajaran-baru-telah-terbit-yang-berubah-hanya-mata-pelajaran-agama-dan-budi-pekerti','limits':'Family values and civic reasoning appropriate to early Fase A. No moral scoring of real families or assessment of religious observance. Simple numerical allocation supports fairness. Multiple choices do not measure actual conduct; practice/reflection needed. No empirical competition calibration.'},limits=['100 existing questions reviewed and rewritten; rest of bank remains pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. No original or new images.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'28','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
