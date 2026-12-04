"""Exact source/database/media comparison after Grade5 stage-one publication."""
from pathlib import Path
from collections import Counter
from PIL import Image,ImageChops
import csv,json,hashlib,re

ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/'docs/kurikulum/kelas-05-sd/bank-soal'
SUBJECTS=['matematika','bahasa-indonesia','ipas']
snapshot=json.loads(Path('/tmp/sd5-current-bank.json').read_text())
live=[q for q in snapshot['questions']if q['subject']in SUBJECTS]
by_key={(int(q['id']),q['subject']):q for q in live}
before=json.loads(Path('/root/backups/sd5-stage1-20261119/before-grade5.json').read_text())
assert len(before['questions'])==322
prior_ids={int(q['id'])for q in before['questions']}
all_by_id={int(q['id']):q for q in snapshot['questions']}
all_by_scope={(int(q['id']),q['subject']):q for q in snapshot['questions']}
fields=['id','prompt','explanation','status','content_version','fingerprint','image_json','question_difficulty','subject','grade','scope_difficulty','options']
for old in before['questions']:
 current=all_by_scope[int(old['id']),old['subject']]
 for field in fields:assert old[field]==current[field],(old['id'],field,'prior-stage changed')

ids=[];stems=[];visual_stems=[];fingerprints=[];levels=Counter();materials=[];source_files=set();stored_images=set();references=0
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
   assert q['status']=='published'and q['grade']=='sd_5'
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
   ids.append(int(ident));stems.append(q['prompt']);visual_stems.append((q['prompt'],tuple(im['sha256']for im in images)));fingerprints.append(fp);levels[row['kesulitan']]+=1
  shared_core=len(prior_ids&set(receipt['question_ids']))
  materials.append({'subject':subject,'material':folder.name,'status':'published','questions':100,'exact_database_content_matches':100,'new':receipt['new'],'reused':receipt['reused'],'shared_with_prior_grade5':shared_core,'additional_unique_grade5':100-shared_core,'sha256_csv':receipt['sha256_csv']})

assert len(ids)==len(set(ids))==len(set(visual_stems))==len(set(fingerprints))==2400
assert len(set(stems))==2392 # Five different net images share each of two question stems.
assert levels=={'mudah':720,'sedang':720,'sulit':960}
prior_ids={int(q['id'])for q in before['questions']}
overlap=prior_ids&set(ids)
assert not overlap and len(prior_ids)==322 and len(prior_ids|set(ids))==2722
assert len(all_by_id)==2722 and len(all_by_scope)==len(snapshot['questions'])==2722
assert sum(q['status']=='published'for q in all_by_id.values())==2675
assert sum(q['status']=='draft'for q in all_by_id.values())==47
assert sum(m['new']for m in materials)==2400
assert sum(m['reused']for m in materials)==0
old_counts={r['code']:int(r['published'])for r in before['grade_counts']}
counts={r['code']:int(r['published'])for r in snapshot['grade_counts']}
assert counts['sd_5']==2675
for code in ['sd_1','sd_2','sd_3','sd_4']:assert counts[code]==old_counts[code],code

# Preserve pre-existing Grade3/4 content and all their scopes.
old4=json.loads(Path('/root/backups/sd5-stage1-20261119/before-grade4.json').read_text())['questions']
new4={(int(q['id']),q['subject']):q for q in json.loads(Path('/tmp/sd5-stage1-sd_4-preservation.json').read_text())['questions']}
assert len(old4)==len(new4)==11200
for old in old4:
 for field in fields:assert old[field]==new4[int(old['id']),old['subject']][field],(old['id'],field,'Grade4 changed')
old3=json.loads(Path('/root/backups/sd5-stage1-20261119/before-grade3.json').read_text())
new3={int(q['id']):q for q in json.loads(Path('/tmp/sd5-stage1-sd_3-preservation.json').read_text())['questions']}
assert len(old3)==len(new3)==11200
semantic=['id','prompt','explanation','status','content_version','fingerprint','image_json','question_difficulty','options']
for old in old3:
 for field in semantic:assert old[field]==new3[int(old['id'])][field],(old['id'],field,'Grade3 changed')
revision=json.loads((ROOT/'scripts/sd5_stage1/FREQUENCY-REVISION-RECEIPT.json').read_text())
assert revision['status']=='published_revisions'and len(revision['entries'])==4
for entry in revision['entries']:
 q=all_by_id[entry['question_id']]
 assert int(q['content_version'])==entry['new_version']==2
 assert q['fingerprint']==entry['new_fingerprint']and entry['readback_exact_match']
explanations=json.loads((ROOT/'scripts/sd5_stage1/EXPLANATION-REVISION-RECEIPT.json').read_text())
assert explanations['status']=='published_revisions'and len(explanations['entries'])==115
for entry in explanations['entries']:
 q=all_by_id[entry['question_id']]
 assert int(q['content_version'])==entry['new_version']==2
 assert q['fingerprint']==entry['fingerprint']and entry['readback_exact_match']
report={'date':'2026-11-20','status':'complete','scope':'Kelas 5 tahap 1: Matematika, Bahasa Indonesia, IPAS.',
 'active_materials':24,'verified_questions':2400,'unique_question_ids':2400,'unique_question_stems_including_images':2400,'distinct_text_only_stems':2392,
 'exact_database_content_matches':2400,'difficulty':dict(levels),'new_items':2400,'reused_items':0,'native_versioned_frequency_refinements':4,'native_explanation_position_refinements':115,
 'prior_grade5_scopes_preserved':322,'prior_grade5_unique_questions_preserved':322,'prior_grade5_published_preserved':275,'prior_grade5_drafts_preserved':47,
 'total_grade5_unique_active_questions':2675,'total_grade5_scope_rows':2722,
 'grade3_content_questions_unchanged':11200,'grade4_scopes_and_content_unchanged':11200,
 'published_grade_counts':counts,
 'media':{'source_image_files':len(source_files),'distinct_stored_images':len(stored_images),'question_image_references':references},
 'checks':['CSV SHA dan manifest cocok dengan bukti impor.',
 'Seluruh prompt, opsi berurutan, kunci, pembahasan, mapel, kelas, tingkat dan media sesuai berkas final.',
 'Semua 2400 ID baru; tidak berbagi ID dengan bank lama atau kelas lain.',
 'Gambar dapat dibaca, hash dan piksel sesuai sumber.',
 'Soal jaring-jaring dengan perintah sama dinilai bersama gambar berbeda; seluruh 2400 pasangan teks/media unik.',
 'Seluruh cakupan serta isi lama kelas 5 tetap sama; isi kelas 3 dan kelas 4 tetap sama.'],
 'limits':['Tahap ini hanya tiga mapel prioritas, bukan seluruh mata pelajaran kelas 5.',
 'Kesulitan editorial belum dikalibrasi empiris; model dan kurasi bukan jaminan mutlak.',
 'Soal pilihan ganda tidak menggantikan asesmen praktik menulis, pidato, dan penyelidikan.'],
 'errors':[],'materials':materials}
assert len(stored_images)==23 and references==28
(BASE/'AUDIT-TAHAP-1.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items()if k!='materials'},ensure_ascii=False,indent=2))
