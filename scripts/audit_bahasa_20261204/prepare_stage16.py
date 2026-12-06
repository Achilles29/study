"""Seal the individually authored/re-read BI1 math1 material08 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-16';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/matematika/08-data-gambar-sederhana'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
receipt=json.loads((ROOT/folder/'import-receipt.json').read_text());assert receipt['sha256_csv']==sha(path)
receipt_ids=list(map(int,receipt['question_ids']));assert len(receipt_ids)==len(set(receipt_ids))==100
for i,ident in enumerate(packet['ids']):assert ident is None or ident==receipt_ids[i]
packet['ids']=receipt_ids
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
for line in(HERE/'math1-08.txt').read_text().splitlines():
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
 keep_image=a['number']in[1,7,15,21,27,31,38,46,52,60,61,65,70,74,77,81,85,89,93,100];assert bool('[GAMBAR:1]'in a['prompt'])==keep_image
 assert not keep_image or q['image_json']
 e=dict(id=ident,number=a['number'],competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=keep_image,reason='Rancang ulang soal monoton; variasikan kompetensi dan konteks, benahi pengecoh serta kunci, hilangkan konteks/gambar tidak cocok.')
 entries.append(e)
 nr=r.copy();nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=r['gambar']if keep_image else'')
 for c,text in zip('abcd',options):nr[c]=text
 newrows.append(nr)
assert Counter(r['kesulitan']for r in rows)==Counter(r['kesulitan']for r in newrows)
for f in (ROOT/folder).iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-16-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='16',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'math1-08.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_review_extent='All100 old prompts, options, keys and explanations examined. All100 refer to just five distinct picture hashes, every chart shows four fruit categories and ten selections. Easy/medium repeat six patterns, hard eight including direct count/least category, often claiming a number of children although legend only indicates one selection. All five visual variants opened and 100 source/native image pairs checked pixelwise. New items span collecting data, grouping, tally, pictogram, comparison, missing/corrected records, duplicate choices, legends, category constraints and limited inference; some use text symbols, some text lists and 20 retain the original charts with varied questions.',selected_post_reading_corrections={'25':'Use classification by explicit function instead of generic addition.','28':'Show pictogram and compare changed row lengths.','42':'Clarify one record per watered pot per day.','47':'Use book category consistently.','56':'Ask for a count record instead of a pictogram if options are counts.','67':'Specify exactly nine observed children.','70':'Require actual additional selections rather than unexplained symbols.','77':'Explicit one-choice assumption.','89':'Require additional selections rather than fabricating marks.','100':'Specify that three equal categories include bananas.','78':'Correct typo Krayon.','86':'Specify the two independent grouping schemes.','88':'Replace repeated conclusion with conditional maximum problem.','94':'Correct total to14 and ensure unique valid tuple.','99':'Infer equal additions from total, then read largest group.'},images={'kept_numbers':[1,7,15,21,27,31,38,46,52,60,61,65,70,74,77,81,85,89,93,100],'visual_review':'Five picture variants in counts order apel/pisang/jeruk/anggur: A1/2/3/4, B2/3/4/1, C3/4/1/2, D4/3/2/1, E1/4/3/2. One colored circle means one choice, not necessarily one child unless prompt specifies. 20 references kept (four per variant). 80 repetitive references detached without deleting original assets. Some other questions use inline Unicode pictograms or tallies.','files_deleted':0},research={'curriculum_path':'docs/kurikulum/kelas-01-sd/matematika.md','pdf_sha256':sha(Path('/root/backups/sd-quality-20261127/research/panduan-matematika.pdf')),'actually_read':'Panduan matematika2025 extracted lines716–723, Fase A analysis of data; local semester2 topic4.','limits':'Sort, group, compare, present data by tallies and pictograms with at most four categories. Simple two-to-one symbol scale used only with explicit legend and even counts; optional enrichment not claimed national class1 mandated. No empirical Olympiad calibration.'},limits=['One additional material reauthored; rest of bank remains pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved;20 retained media references and80 detached without deleting files.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'16','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
