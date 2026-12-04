"""Exact source/database/media comparison after stage-three publication."""
from pathlib import Path
from collections import Counter
from PIL import Image,ImageChops
import csv,json,hashlib,re

ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/'docs/kurikulum/kelas-04-sd/bank-soal'
SUBJECTS=['seni-musik','seni-rupa','seni-tari']
snapshot=json.loads(Path('/tmp/sd4-current-bank-final.json').read_text())
live=[q for q in snapshot['questions']if q['subject']in SUBJECTS]
by_key={(int(q['id']),q['subject']):q for q in live}
before=json.loads(Path('/root/backups/sd4-stage3-20261118/before-grade4.json').read_text())
assert len(before['questions'])==4800
all_by_id={int(q['id']):q for q in snapshot['questions']}
fields=['id','prompt','explanation','status','content_version','fingerprint','image_json','question_difficulty','subject','grade','scope_difficulty','options']
for old in before['questions']:
 current=all_by_id[int(old['id'])]
 for field in fields:assert old[field]==current[field],(old['id'],field,'prior-stage changed')

ids=[];stems=[];fingerprints=[];levels=Counter();materials=[];source_files=set();stored_images=set();references=0
sha=lambda b:hashlib.sha256(b).hexdigest()
for subject in SUBJECTS:
 folders=sorted(p.parent for p in (BASE/subject).glob('*/import-receipt.json'))
 assert len(folders)==8
 for folder in folders:
  receipt=json.loads((folder/'import-receipt.json').read_text())
  review=json.loads((folder/'review.json').read_text())
  provenance=json.loads((folder/'ASAL-BUTIR.json').read_text())
  rows=list(csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
  assert len(rows)==len(receipt['question_ids'])==len(provenance)==100
  assert receipt['status']=='published'and review['status']=='siap_impor'and review['semantic_review_completed']
  assert sha((folder/'impor.csv').read_bytes())==receipt['sha256_csv']==review['sha256_csv']
  assert Counter(r['kesulitan']for r in rows)=={'mudah':30,'sedang':30,'sulit':40}
  for name,digest in review['sha256_images'].items():
   f=folder/'gambar'/name;assert sha(f.read_bytes())==digest
   with Image.open(f)as im:im.verify()
   source_files.add(str(f.relative_to(BASE)))
  for number,(row,ident,fp,origin)in enumerate(zip(rows,receipt['question_ids'],receipt['fingerprints'],provenance),1):
   q=by_key[int(ident),subject]
   assert q['status']=='published'and q['grade']=='sd_4'
   assert q['fingerprint']==fp and q['scope_difficulty']==row['tingkat']
   assert q['question_difficulty']=={'mudah':'easy','sedang':'medium','sulit':'hard'}[row['kesulitan']]
   assert q['explanation']==row['bahasan']
   names=[n.strip()for n in row['gambar'].split('|')if n.strip()]
   def markers(t):
    def replacement(m):
     ref=m[1].strip();i=int(ref)-1 if ref.isdigit()else names.index(ref)
     assert 0<=i<len(names)
     return '[GAMBAR:'+str(i+1)+']'
    return re.sub(r'\[GAMBAR:\s*([^\]]+)\s*\]',replacement,t)
   assert q['prompt']==markers(row['soal']),(subject,folder.name,number,'prompt')
   assert len(q['options'])==4 and sum(int(o['is_correct'])for o in q['options'])==1
   for letter,option in zip('abcd',q['options']):
    assert option['option_text']==markers(row[letter])
    assert int(option['is_correct'])==int(letter.upper()==row['kunci'])
   if 'question_id'in origin:
    assert int(ident)==origin['question_id']and fp==origin['fingerprint']
    assert int(q['content_version'])==origin['content_version']
   bundle=json.loads(q['image_json'])if q['image_json']else None
   images=[bundle]+bundle.get('additional_images',[])if bundle else[]
   assert len(images)==len(names)
   for name,im in zip(names,images):
    f=Path('/www/study-private/lesson-images')/im['storage_key']
    assert sha(f.read_bytes())==im['sha256']
    with Image.open(f)as stored,Image.open(folder/'gambar'/name)as source:
     assert stored.size==source.size
     assert ImageChops.difference(stored.convert('RGB'),source.convert('RGB')).getbbox()is None
    stored_images.add(im['sha256']);references+=1
   assert '[SUARA:'not in q['prompt']
   ids.append(int(ident));stems.append(q['prompt']);fingerprints.append(fp);levels[row['kesulitan']]+=1
  materials.append({'subject':subject,'material':folder.name,'status':'published','questions':100,'exact_database_content_matches':100,'new':receipt['new'],'shared_phase_b':receipt['reused'],'sha256_csv':receipt['sha256_csv']})

assert len(live)==len(by_key)==len(ids)==len(set(ids))==len(set(stems))==len(set(fingerprints))==2400
assert levels=={'mudah':720,'sedang':720,'sulit':960}
prior_ids={int(q['id'])for q in before['questions']}
assert not(prior_ids&set(ids))and len(prior_ids|set(ids))==7200
assert len(all_by_id)==len(snapshot['questions'])==7200
assert sum(m['new']for m in materials)==730
assert sum(m['shared_phase_b']for m in materials)==1670
old_counts={r['code']:int(r['published'])for r in before['grade_counts']}
counts={r['code']:int(r['published'])for r in snapshot['grade_counts']}
assert counts['sd_1']==old_counts['sd_1']==10400
assert counts['sd_3']==old_counts['sd_3']==11200
assert counts['sd_4']==7200

# A fresh Grade3 snapshot is compared with the pre-import copy to check shared content.
old3=json.loads(Path('/root/backups/sd4-stage3-20261118/before-grade3.json').read_text())
new3={int(q['id']):q for q in json.loads(Path('/tmp/sd3-current-bank-sd14.json').read_text())}
assert len(old3)==len(new3)==11200
semantic=['id','prompt','explanation','status','content_version','fingerprint','image_json','question_difficulty','options']
for old in old3:
 for field in semantic:assert old[field]==new3[int(old['id'])][field],(old['id'],field,'Grade3 changed')

report={'date':'2026-11-18','status':'complete','scope':'Urutan 3 kelas 4: Seni Musik, Seni Rupa, Seni Tari.','active_materials':24,'verified_questions':2400,'unique_question_ids':2400,'unique_text_stems':2400,'exact_database_content_matches':2400,'difficulty':dict(levels),'new_items':730,'shared_phase_b_items':1670,'prior_stage_questions_preserved':4800,'no_overlap_with_prior_stage_ids':True,'total_grade4_unique_questions':7200,'grade3_content_questions_unchanged':11200,'published_grade_counts':counts,'media':{'source_image_files':len(source_files),'distinct_stored_images':len(stored_images),'question_image_references':references,'new_original_diagrams':7},'checks':['CSV SHA and approved review match frozen import receipts.','Every prompt, ordered option, key, explanation, difficulty and scope matches published bank.','Shared IDs/content versions retained; no duplicate clone, no overlap with stages1/2.','Image hashes readable; stored pixels equal attached sources.','Prior-stage Grade4 and Grade3 semantic content unchanged.'],'limits':['Editorial/finite-model verification is not an absolute guarantee or empirical difficulty calibration.','Knowledge/visual reasoning exercises do not replace arts practice or portfolios.'],'errors':[],'materials':materials}
(BASE/'AUDIT-TAHAP-3.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items()if k!='materials'},ensure_ascii=False,indent=2))
