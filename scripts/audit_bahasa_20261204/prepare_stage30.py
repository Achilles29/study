"""Seal the individually authored/re-read Pancasila1 material06 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-30';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/pendidikan-pancasila/06-identitas-diri-dan-teman'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
receipt=json.loads((ROOT/folder/'import-receipt.json').read_text());assert receipt['sha256_csv']==sha(path)
receipt_ids=list(map(int,receipt['question_ids']));assert len(receipt_ids)==len(set(receipt_ids))==100
for i,ident in enumerate(packet['ids']):assert ident is None or ident==receipt_ids[i]
packet['ids']=receipt_ids
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
for line in(HERE/'p1-06.txt').read_text().splitlines():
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
 keep_image=a['number']==10;assert bool('[GAMBAR:1]'in a['prompt'])==keep_image
 assert not keep_image or q['image_json']
 e=dict(id=ident,number=a['number'],competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=keep_image,reason='Rancang ulang soal monoton; variasikan kompetensi dan konteks, benahi pengecoh serta kunci, hilangkan konteks/gambar tidak cocok.')
 entries.append(e)
 nr=r.copy();nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=r['gambar']if keep_image else'')
 for c,text in zip('abcd',options):nr[c]=text
 newrows.append(nr)
assert Counter(r['kesulitan']for r in rows)==Counter(r['kesulitan']for r in newrows)
for f in (ROOT/folder).iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-30-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='30',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'p1-06.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_review_extent='All100 previous prompts, choices, keys, explanations and one image read. Useful identity/privacy/evidence themes existed, but many repeated names/hobbies and implausible negative choices even at difficult level. Old61 used nonexistent Bima, old67 Alya, old74 Damar in options unrelated to prompt; old10 generic privacy question did not use its visual, old19 label treated as straightforward ownership without considering loans. Revisions distinguish self-described identity, name/panggilan, preference vs ability, shared traits vs identity, multiple/changing hobbies, origin vs individual choices, language, consent/private information, equal worth, family variation, respectful correction, inclusive participation, communication needs, source/evidence, and criteria-based choices. Fictional cases only; not requesting real child data. One original image used for reading an explicit interest-card label rather than guessing from appearance.',selected_post_reading_corrections={'8':'Equal access to safe activities regardless of gender.','10':'Use actual label BUKU based on stated interest reading; do not infer from background colour or generic face.','12':'Learning is not evidence of mastery or ownership.','16':'Equal respect irrespective of household structure.','17':'Shared nickname not unique identity.','19':'Name label can help identify owner; current bearer may borrow.','21':'Prior residence does not determine birthplace or ancestry.','27':'Consent to one item does not cover other data.','28':'Respect beliefs without compelled disclosure or participation.','34':'Hobby can be described without performance.','35':'Telephone number not needed for class introduction.','37':'Travel experience is not birthplace evidence.','42':'Language use does not mean mastery of every word or teaching.','47':'Verify returned item without accusing.','49':'No preferred family structure.','53':'Left/right handedness does not limit access.','58':'Visible approach and wait for response, not assume rejection from hearing aid.','59':'Name alone cannot determine belief.','60':'Update chosen hobby on request, not infer prior interest vanished.','61':'Three participants and three roles matched, no unrelated name.','62':'Correct personal data not necessarily shareable.','65':'Confirm same-name cards privately, use agreed non-sensitive identifier.','70':'Consent for artwork is not consent for personal photo.','74':'Only known present/future choices stated.','77':'Use labels + owner confirmation, not guess.','80':'Only name and current story choice needed.','83':'Identify explicit hobby/learning statements, not unstated sports preference.','84':'Correct name and respect privacy separately.','86':'Accessible self-description without replacing owner voice.','87':'New choice can be discussed without removing another role.','89':'Accuracy, courtesy and consent all necessary.','90':'Use agreed circle/triangle markers, no unnecessary personal data.','94':'Verify interest and consent.','95':'Several shared traits cannot prove one person.','96':'Keep past information unless amended; add learning not mastery.','100':'Two cards require specific corrections.'},images={'source_image_references':1,'kept_numbers':[10],'detached_numbers':[],'visual_review':'Opened original #10, four generic illustrated person cards labelled GAMBAR, BOLA, BUKU, MUSIK with different background colours. Source/native pixels matched. Revised prompt uses BUKU because fictional child explicitly says likes reading, not because child looks a certain way. No extra file required.'},research={'curriculum_path':'docs/kurikulum/kelas-01-sd/pendidikan-pancasila.md','official_guide':'https://repositori.kemendikdasmen.go.id/33626/1/2.%20Final%20Panduan%20Mata%20Pelajaran%20Pendidikan%20Pancasila_12_09_2025_Revisi%203.pdf','guide_read':'Fase A guide lines770–869 (identity, hobby, gender, language, beliefs, equal worth, respect and no discrimination; safe contextual experience, cards, group projects, reflection), prior example ATP class1 hobby/gender and class2 further language/belief. Local grade1 introductory examples use concepts concretely within Fase A, no mandatory disclosure.','current_cp_confirmation':'https://www.kemendikdasmen.go.id/siaran-pers/15636-capaian-pembelajaran-baru-telah-terbit-yang-berubah-hanya-mata-pelajaran-agama-dan-budi-pekerti','limits':'Civic identity, equal respect, consent and inference rather than language grammar or personal profiling. No real child data gathered or requested; no forced disclosure. Age-appropriate conceptual questions, actual conduct/reflective activities still needed; no empirical competition calibration.'},limits=['100 existing questions reviewed and rewritten; rest of bank remains pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. One source image retained and no files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'30','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
