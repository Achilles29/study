"""Seal the individually authored/re-read PJOK1 material07 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-39';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/pjok/07-pilihan-makan-dan-minum-sehat'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
receipt=json.loads((ROOT/folder/'import-receipt.json').read_text());assert receipt['sha256_csv']==sha(path)
receipt_ids=list(map(int,receipt['question_ids']));assert len(receipt_ids)==len(set(receipt_ids))==100
for i,ident in enumerate(packet['ids']):assert ident is None or ident==receipt_ids[i]
packet['ids']=receipt_ids
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
for line in(HERE/'pj1-07.txt').read_text().splitlines():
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
 keep_image=a['number']==81;assert bool('[GAMBAR:1]'in a['prompt'])==keep_image
 assert not keep_image or q['image_json']
 e=dict(id=ident,number=a['number'],competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=keep_image,reason='Rancang ulang soal monoton; variasikan kompetensi dan konteks, benahi pengecoh serta kunci, hilangkan konteks/gambar tidak cocok.')
 entries.append(e)
 nr=r.copy();nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=r['gambar']if keep_image else'')
 for c,text in zip('abcd',options):nr[c]=text
 newrows.append(nr)
assert Counter(r['kesulitan']for r in rows)==Counter(r['kesulitan']for r in newrows)
for f in (ROOT/folder).iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-39-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='39',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'pj1-07.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,findings='First60 originals repeat stock option/explanation blocks, old44 unreadable date not properly addressed, many hard rows are arithmetic counts rather than health concepts. Original81 equal-color quarters are a category illustration, not actual dietary proportion. Revisions emphasize adequate nourishment, hydration and access, local food diversity, examples of food groups and functions, basic food safety, label reading, adult support for individual needs and no shame. No weight loss, calorie tracking, food restriction, rigid portions or clinical treatment.',selected_post_reading_corrections={'1':'Food supports energy and growth, no guaranteed health.','4':'Protein in fish as one nutrient, not all needs.','7':'Different local staple foods.','9':'Breakfast supports adequate intake; other meals still needed.','12':'Safe source explicitly verified by adult.','16':'Support eating when hungry.','17':'Adult review of unfamiliar ingredients.','19':'Packaging condition and information.','21':'Respect traditional food choices.','26':'Snacks can support adequate intake.','29':'Access to food without shaming.','35':'Respect special food needs, no testing by tasting.','39':'Same group does not imply identical nutrient composition.','43':'Fresh produce washed with clean running water, adult handles preparation.','44':'Date unreadable, ask adult.','46':'Support forgotten food, no shame.','48':'Report discomfort, no diagnosis.','53':'Adapted food options rather than forced tasting.','60':'One meal not evidence of all nutritional needs.','63':'Separate safe water and clean container.','66':'Animal and plant protein examples.','68':'Do not force swapping.','74':'No inference of health from size of lunch.','77':'Adult offers food ready to eat if other not ready.','81':'Read actual category labels only; not portion diagram.','82':'Mixed dish includes different groups in given example.','85':'Count groups not amounts consumed.','87':'Food group does not imply exact nutrient equality.','92':'Cek KLIK all four checks, not absolute safety claim.','93':'Classify example cards, no prescriptive amounts.','94':'One observation cannot establish daily intake.','95':'Prepared utensil vs hands, correct both while preserving food access.','99':'Support extra food when hungry and individual ingredient needs.','100':'Maintain water and food access while checking special needs.'},images={'source_image_references':1,'kept_numbers':[81],'detached_numbers':[],'visual_review':'Original 1000x400 source opened: title Contoh ragam makanan pada satu piring, equal colored unlabelled sectors and text: Makanan pokok nasi, Lauk ikan, Sayur bayam, Buah pepaya. Source/native pixels matched. New question explicitly says group illustration, not portion sizes. No official Isi Piringku ratio inference.'},research={'curriculum_path':'docs/kurikulum/kelas-01-sd/pjok.md','official_guide':'https://repositori.kemendikdasmen.go.id/33612/1/6.%20Panduan%20Mata%20Pelajaran%20PJOK.pdf','guide_read':'Previously read Fase A lines774–797 and 1028–1056; healthy living and recognizing nutritious foods, local grade1 grouping.','kemenkes_children':'https://bapelkescikarang.kemkes.go.id/infopublik/Buletin%20OASE%20Edisi%2014%20Tahun%202025.pdf#page=18 actual read lines560–562; age6–9, increasing needs, variety, breakfast and adequate food/drinking water.','kemenkes_groups':'https://ayosehat.kemkes.go.id/pub/files/3ceac4c33f422939ca2e1ce9dfe66595.pdf#page=89 actual read line4429 food groups, https://ayosehat.kemkes.go.id/isi-piringku-kebutuhan-gizi-harian-seimbang search extract (full open unavailable) varied staples/lauk/veg/fruit and safe water. No adult numeric portion or water target adopted.','bpom':'https://www.pom.go.id/katabpom/cek-klik and https://makassar.pom.go.id/berita/bbpom-di-makassar-kenalkan-cekklik-dan-keamanan-pangan-kepada-siswa-sdn-kip-bara-baraya-ii-melalui-kegiatan-outing-class search extract, packaging label permit expiry checks.','produce':'https://www.fda.gov/food/buy-store-serve-safe-food/selecting-and-serving-produce-safely?facet=app&mode=light search extract general running water and no soap; adult supervises.','allergy':'https://www.cdc.gov/school-health-conditions/food-allergies/ search extract school plans, adult support; no treatment or clinical guidance.','limits':'General age-appropriate nourishment and practical food safety. No restriction, body comparison, weight loss, calorie amount, rigid portions, supplements, clinical advice, pathogen or contamination methods. Difficulty editorial, not empirical Olympiad calibration.'},limits=['100 existing questions reviewed and rewritten; rest of bank remains pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. One original image retained, no files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'39','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
