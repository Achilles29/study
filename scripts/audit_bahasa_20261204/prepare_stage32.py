"""Seal the individually authored/re-read Pancasila1 material08 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-32';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/pendidikan-pancasila/08-lingkungan-dan-gotong-royong'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
receipt=json.loads((ROOT/folder/'import-receipt.json').read_text());assert receipt['sha256_csv']==sha(path)
receipt_ids=list(map(int,receipt['question_ids']));assert len(receipt_ids)==len(set(receipt_ids))==100
for i,ident in enumerate(packet['ids']):assert ident is None or ident==receipt_ids[i]
packet['ids']=receipt_ids
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
for line in(HERE/'p1-08.txt').read_text().splitlines():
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
 dest=BACK/'stage-32-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='32',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'p1-08.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_review_extent='All100 old prompts, choices, keys, explanations and one original image read. Repeated cleanup and generic safety choices even hard, few actual local environment features or NKRI context. Original #3 visual overlaps stylized trees/building, asks generic plant care rather than using visible text. Old61 allergy requires approved roles by adults; old69 drain cleaning is adult task; old83 checked vs unverified and old100 separate completion evidence are valuable kept as principles. Revised physical/social surroundings, local facilities and signs, public/private use, home/school as NKRI, collective care and maintenance, roles, prevention, safe participation, permissions, resource sharing, limited evidence, accessibility, schedules and explicit multi-criteria. No detailed hazardous procedure or plant diagnosis.',selected_post_reading_corrections={'3':'Ask purpose of visible SAMPAH label, not assume exact stylized tree placement.','5':'Explicit school in Indonesia, part of NKRI.','9':'Different natural surroundings not different citizenship or value.','12':'Direct joint goal vs individual activity.','16':'Adult handles broken glass; child reports from safe place.','17':'Permission for private yard with adult support.','18':'Use water appropriately, safe reachable switch or adult.','19':'Natural vs constructed surroundings.','25':'Local facility sign and function.','26':'Mixed backgrounds can work together.','30':'Local care as concrete civic responsibility.','31':'Specific observations, no generalization that every village/city is alike.','32':'Report observation, ask adult before deciding plant care.','33':'Count safe contribution, not only heavy work.','39':'Tap after use only if safe/allowed; otherwise adult.','42':'Give newcomer accurate facility information.','45':'Explicit equal resources and needs.','46':'Recheck after change.','47':'Report condition not culpability or intent.','51':'Collective goal does not waive private permission.','52':'Use task records before repeated care.','61':'Approved separate safe role for child avoiding dust.','62':'Report unsafe route/drain and use adult-approved route; no child drain work.','63':'Approved interim bin, access kept clear.','66':'Reuse authorized clean paper; discard others as directed.','68':'Unknown plot not permission to remove plants.','70':'Match arrival/departure availability to two needed tasks.','72':'Closed hazard zone handled by adults.','73':'Prevent repeated litter through reminders/roles/check.','74':'Plant care does not establish path safety.','75':'Respect supervised area boundaries.','77':'Safe visitor area; care extends beyond home.','78':'Distinguish maintenance from unjustified exclusion.','83':'Unassigned and uninspected are distinct; do not assume completed.','84':'Three explicit placement criteria.','86':'Credit actual contribution.','87':'Sequential use of shared tool.','89':'Cleanup and unknown responsibility separate.','91':'Accessible route and readable sign.','93':'Clean does not necessarily mean safe.','97':'Consent before helping in private space.','98':'Checked pots do not establish watering; report only verified actions.','99':'Use permitted reusable material as needed.','100':'Two known requirements, third not verified.'},images={'source_image_references':1,'kept_numbers':[3],'detached_numbers':[],'visual_review':'Original image #3 opened: title Merawat lingkungan, subtitle Lingkungan dijaga bersama, stylized building and round trees partly overlapping roof, visible blue container labelled SAMPAH. Pixels matched source/native. New question uses visible label only, not infer exact plant position or site layout. No new media required.'},research={'curriculum_path':'docs/kurikulum/kelas-01-sd/pendidikan-pancasila.md','official_guide':'https://repositori.kemendikdasmen.go.id/33626/1/2.%20Final%20Panduan%20Mata%20Pelajaran%20Pendidikan%20Pancasila_12_09_2025_Revisi%203.pdf','guide_read':'Fase A PDF lines870–972: physical and social environment, school and home as NKRI, public functions, care, cooperation and classroom/environment projects, safe concrete tasks, observations and reflection. Earlier ATP examples grade1 local environment recognition/care and describing cooperation. Project Pintar local grouping within common Fase A.','current_cp_confirmation':'https://www.kemendikdasmen.go.id/siaran-pers/15636-capaian-pembelajaran-baru-telah-terbit-yang-berubah-hanya-mata-pelajaran-agama-dan-budi-pekerti','limits':'Civic responsibility, cooperation and local observations, not botanical treatment, repair instructions or hazardous cleanup training. Health/safety under adult supervision. Written questions do not assess conduct directly; no empirical competition calibration.'},limits=['100 existing questions reviewed and rewritten; rest of bank remains pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. One original image retained, no files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'32','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
