"""Seal the individually authored/re-read Pancasila1 material01 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-25';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/pendidikan-pancasila/01-bendera-merah-putih'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
receipt=json.loads((ROOT/folder/'import-receipt.json').read_text());assert receipt['sha256_csv']==sha(path)
receipt_ids=list(map(int,receipt['question_ids']));assert len(receipt_ids)==len(set(receipt_ids))==100
for i,ident in enumerate(packet['ids']):assert ident is None or ident==receipt_ids[i]
packet['ids']=receipt_ids
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
for line in(HERE/'p1-01.txt').read_text().splitlines():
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
 keep_image=a['number']==2;assert bool('[GAMBAR:1]'in a['prompt'])==keep_image
 assert not keep_image or q['image_json']
 e=dict(id=ident,number=a['number'],competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=keep_image,reason='Rancang ulang soal monoton; variasikan kompetensi dan konteks, benahi pengecoh serta kunci, hilangkan konteks/gambar tidak cocok.')
 entries.append(e)
 nr=r.copy();nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=r['gambar']if keep_image else'')
 for c,text in zip('abcd',options):nr[c]=text
 newrows.append(nr)
assert Counter(r['kesulitan']for r in rows)==Counter(r['kesulitan']for r in newrows)
for f in (ROOT/folder).iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-25-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='25',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'p1-01.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_review_extent='All100 old prompts, choices, keys, explanations and two source illustrations read. Frequent equivalent colour/order questions even at hard level; many distractors unrelated or obviously destructive. Old65 did not specify timing/dependencies to support priority, old78 and others overgeneralize identity from similar colours alone, old95 calls the flag lambang negara rather than bendera negara. New items distinguish name, shape, equal fields, identity, colour vs other objects, Proklamasi and commemoration, representations vs actual flag, respect and care, safe participation, roles, constraints, limited inference and corrective feedback. Some harder items combine multiple stated criteria and concrete choices instead of memorising legal articles. Original card #2 retained only as labelled learning card, not exact official flag, #7 redundant card detached, both original files preserved. No new ID.',selected_post_reading_corrections={'2':'Recognize printed colour labels are pedagogic; not printed onto actual flag for hoisting.','6':'Distinguish rectangle from equal-sided square by dimensions.','11':'Explicitly both Indonesian children; no inferred citizenship from region.','16':'Include condition and colour, not intact alone.','33':'Explicit equal fields and appropriate shape/size.','38':'Distinguish anniversary from other national commemorations.','46':'Same colours are not proof of specific country.','62':'Use stated eligibility and resource limit; no assumption damaged flags are fit.','65':'Child participates within reach; teacher assists higher space.','69':'Loose paper pieces can be rearranged without rotating title.','71':'Compare evidential strength, not assume colour uniquely implies Indonesia.','79':'Accommodation and respectful participation instead of unsafe demand.','82':'Specify red above for A, not ambiguous colour ordering.','84':'Explicit deadline and later use for table.','85':'Do not infer malicious intent from accidental damage.','86':'All materials explicitly supplied including tablecloth.','87':'Distinguish missing information from wrong label.','91':'Distinguish safe action before activity and during flag honour.','95':'Wrong installation is not evidence of damage.','96':'Official shape vs optional representation; no blanket illegality claim.','98':'Connect history and present without conflating events.'},images={'source_image_references':2,'kept_numbers':[2],'detached_numbers':[7],'visual_review':'Both source pictures opened and pixelwise source/native identity verified. They are near-identical illustrated cards labelled MERAH and PUTIH, wide aspect ratio around2.27:1 rather than the official3:2 and stylised pinkish-red. Question2 explicitly identifies the card as teaching illustration and asks which colour labels are not added to actual flag for hoisting. Question7 detached the repetitive illustration; originals preserved. Article4(4) permits representations with different material, shape and size, so no claim illustration violates law.','files_deleted':0},research={'curriculum_path':'docs/kurikulum/kelas-01-sd/pendidikan-pancasila.md','official_guide':'https://repositori.kemendikdasmen.go.id/33626/1/2.%20Final%20Panduan%20Mata%20Pelajaran%20Pendidikan%20Pancasila_12_09_2025_Revisi%203.pdf','guide_read':'Panduan Pendidikan Pancasila2025 Fase A lines240–244,1666–1700,1769–1800; grade1 example includes mengenal bendera negara. Local curriculum sequence is a design, not rigid national chapter or semester.','current_cp_confirmation':'https://www.kemendikdasmen.go.id/siaran-pers/15636-capaian-pembelajaran-baru-telah-terbit-yang-berubah-hanya-mata-pelajaran-agama-dan-budi-pekerti','confirmation_read':'23 June2026 lines90–98, 020/2026 changes only religious CP; other subjects remain under046/2025.','law':'https://www.peraturan.go.id/files/UU%2024%20Tahun%202009.pdf','law_read':'Articles2–5,7,13–15,22,24. Official name, rectangular 3 length to2 height, equal red-over-white fields, distinct representation provisions, flag pusaka and 17 August, other national commemorations, respectful raising/lowering, actual flag condition and no lettering. No penalties or complex ceremonial protocols. Questions do not claim accidental damage indicates deliberate disrespect.','limits':'Age-appropriate recognition and respectful practice, not legal memorization or formal competition calibration. Basic number models only support recognition of flag proportion.'},limits=['100 existing questions reviewed and rewritten; rest of bank remains pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved; one media reference retained and one detached without deleting images.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'25','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
