"""Seal the individually authored/re-read Pancasila1 material07 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-31';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/pendidikan-pancasila/07-menghargai-perbedaan'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
receipt=json.loads((ROOT/folder/'import-receipt.json').read_text());assert receipt['sha256_csv']==sha(path)
receipt_ids=list(map(int,receipt['question_ids']));assert len(receipt_ids)==len(set(receipt_ids))==100
for i,ident in enumerate(packet['ids']):assert ident is None or ident==receipt_ids[i]
packet['ids']=receipt_ids
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
for line in(HERE/'p1-07.txt').read_text().splitlines():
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
 keep_image=a['number']==3;assert bool('[GAMBAR:1]'in a['prompt'])==keep_image
 assert not keep_image or q['image_json']
 e=dict(id=ident,number=a['number'],competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=keep_image,reason='Rancang ulang soal monoton; variasikan kompetensi dan konteks, benahi pengecoh serta kunci, hilangkan konteks/gambar tidak cocok.')
 entries.append(e)
 nr=r.copy();nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=r['gambar']if keep_image else'')
 for c,text in zip('abcd',options):nr[c]=text
 newrows.append(nr)
assert Counter(r['kesulitan']for r in rows)==Counter(r['kesulitan']for r in newrows)
for f in (ROOT/folder).iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-31-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='31',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'p1-07.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_review_extent='All100 old prompts, choices, keys, explanations and one original picture read. Repeated generic respect/refusal/turns and obviously harmful distractors even difficult; old3 image of generic people with Indonesian words does not establish different languages, old38 negative stem ambiguous between unsupported inference and meta-statement, old78 unrelated Mira in answer. Revised equal dignity, practical inclusion across preferences, communication, faith/cultural practices, participation and accessible supports, limits of consent, respectful disagreements, help without control, nonjudgmental evidence, mediation and anti-bullying adult support, safety and food constraints, multi-criterion participation, timing and roles. Used original picture3 by actual title and words, not inferred identities. Fictional scenarios, no real personal data.',selected_post_reading_corrections={'3':'Read actual poster title and words; no inference about language/identity from shapes or colours.','8':'Clear small group access with open spot.','11':'Respect refusal of offered assistance.','12':'Match learning support to need, not identity labels.','20':'Teacher-authorized adaptation; no specific health exercise advice.','24':'Skin colour not a criterion for belonging.','25':'Adult checks food suitability; no sharing unknown ingredients.','31':'Not knowing a cultural game does not justify ranking it.','37':'Permission to view is not permission to touch.','38':'Positive evidence-focused question replaces ambiguous negative stem.','44':'Fairness may require different supports.','46':'Validate discomfort, clarify meaning/intent with teacher.','47':'Available safe activity for all.','50':'Apology + actual behavior change.','52':'Explicit available group spot.','53':'No disclosure of beliefs required.','57':'Adult manages known food allergy, no clinical guidance.','61':'Three different needs, combine larger card and explanation.','62':'Respect alternative role without forcing cultural disclosure.','63':'Support affected child and alert teacher; only intervene verbally if safe.','65':'Learning with consent vs imitation to humiliate.','66':'Two dates and flexible task sharing.','67':'Permission to view but neither touch nor photograph.','68':'Current criterion requires accessible example; reconsider later.','69':'Neither identical nor different choices guarantee or prevent harmony.','70':'Role alternatives partially match but miss a stated condition.','71':'Approved individual food choices not swapped.','73':'Mistake in learning vs deliberate mockery.','74':'Different functional spaces, not identity segregation.','78':'Respect self-depiction; no unrelated names.','80':'Compare rules then agree and explain before play.','81':'Explicit time-specific availability of table.','82':'Safe identified food and shared participation.','84':'Different access needs; options miss at least one.','88':'Three specified criteria and exact readiness.','89':'Conditional willingness not unconditional consent.','94':'Understand task before meaningful opportunity to speak.','96':'Two different failures of inclusion and respect; both corrected.','100':'Three explicit constraints, each wrong option misses one.'},images={'source_image_references':1,'kept_numbers':[3],'detached_numbers':[],'visual_review':'Original image #3 opened: title Berbeda tetap bersama, subtitle Rukun dalam keberagaman, four generic person symbols, word bubbles RUKUN HAI TEMAN AYO, BERSAMA below. Source/native pixels matched. Prompt asks message from image text, not infer language or group identity from colours/appearance. No new media required.'},research={'curriculum_path':'docs/kurikulum/kelas-01-sd/pendidikan-pancasila.md','official_guide':'https://repositori.kemendikdasmen.go.id/33626/1/2.%20Final%20Panduan%20Mata%20Pelajaran%20Pendidikan%20Pancasila_12_09_2025_Revisi%203.pdf','guide_read':'Previously read 2025 Fase A guide lines770–869 (identity, hobbies, gender, language, beliefs, equal worth, tolerance, anti-discrimination and collaboration; contextual cards/projects, role play and reflection), prior ATP examples grade1 interest/identity, grade2 language/faith. Project Pintar grade1 concrete introductory scope within phase A and existing local curriculum.','current_cp_confirmation':'https://www.kemendikdasmen.go.id/siaran-pers/15636-capaian-pembelajaran-baru-telah-terbit-yang-berubah-hanya-mata-pelajaran-agama-dan-budi-pekerti','limits':'Civic respect and inclusion, not profiling, forced disclosure, religious instruction or medical/technical advice. Behaviors may reflect several values; no exclusive attribution. Written scenarios are not actual conduct assessments; difficulty editorial, not empirically Olympiad-calibrated.'},limits=['100 existing questions reviewed and rewritten; rest of bank remains pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. One original image retained, no files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'31','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
