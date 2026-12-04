"""Read back all published content and images before advancing curriculum progress."""
from pathlib import Path
from collections import Counter
from PIL import Image,ImageChops
import csv,json,re,hashlib,os
from build import *
BASE=ROOT/'docs/kurikulum/pengayaan-sd/kelas-06-sd/bank-soal'
old=json.loads((BACKUP/'before-grade6.json').read_text());live=json.loads(Path('/tmp/sd6-stage8-current-bank.json').read_text());assert len(old['questions'])==10400
key=lambda q:(int(q['id']),q['subject']);by_scope={key(q):q for q in live['questions']}
fields=['id','prompt','explanation','status','content_version','fingerprint','image_json','question_difficulty','subject','grade','scope_difficulty','options','rights_status','source_note']
preserved={}
for grade,expected in [(3,11200),(4,11200),(5,12322)]:
 previous=json.loads((BACKUP/f'before-grade{grade}.json').read_text())['questions'];current={key(q):q for q in json.loads(Path(f'/tmp/sd6-stage8-sd_{grade}-preservation.json').read_text())['questions']}
 assert len(previous)==len(current)==expected
 for q in previous:
  for field in fields:assert current[key(q)][field]==q[field],(grade,q['id'],field,'Prior content changed')
 preserved[str(grade)]=len(previous)
for q in old['questions']:
 for field in fields:assert by_scope[key(q)][field]==q[field],(6,q['id'],field,'Earlier grade6 content changed')
preserved['6_stages1_2_3_4_5_6_7']=10400
assert len({int(q['id'])for q in live['questions']})==11200
ids=[];fps=[];prompts=[];newids=[];sharedids=[];images=set();refs=0;materials=[]
for s in SUBJECTS:
 for n in range(1,9):
  folder=destination(s,n);rows=list(csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')));receipt=json.loads((folder/'import-receipt.json').read_text());review=json.loads((folder/'review.json').read_text());origin=json.loads((folder/'ASAL-BUTIR.json').read_text());digest=hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest()
  expect_shared=len(foundations(s,n));assert receipt['status']=='published'and(receipt['new'],receipt['reused'])==(100-expect_shared,expect_shared)and receipt['readback_exact_matches']==100
  assert len(rows)==len(origin)==len(receipt['question_ids'])==100
  assert digest==receipt['sha256_csv']==review['sha256_csv']
  assert Counter(r['kesulitan']for r in rows)=={'mudah':30,'sedang':30,'sulit':40}
  for row,ident,fp,source in zip(rows,receipt['question_ids'],receipt['fingerprints'],origin):
   q=by_scope[int(ident),MASTER_CODES.get(s,s)];assert q['status']=='published'and q['grade']=='sd_6'
   assert q['fingerprint']==fp and q['explanation']==row['bahasan']and q['scope_difficulty']==row['tingkat']
   assert q['question_difficulty']=={'mudah':'easy','sedang':'medium','sulit':'hard'}[row['kesulitan']]
   names=[name for name in row['gambar'].split('|')if name]
   def canonical(t):return re.sub(r'\[GAMBAR:\s*([^\]]+)\s*\]',lambda m:'[GAMBAR:'+str(names.index(m[1].strip())+1)+']',t)
   assert q['prompt']==canonical(row['soal'])and len(q['options'])==4 and sum(int(o['is_correct'])for o in q['options'])==1
   for letter,option in zip('abcd',q['options']):
    assert option['option_text']==canonical(row[letter])and int(option['is_correct'])==int(letter.upper()==row['kunci'])
   if source['kind']=='shared_reviewed_foundation':
    assert int(ident)==source['question_id']and fp==source['fingerprint']and int(q['content_version'])==source['content_version'];sharedids.append(int(ident))
   else:
    assert source['grade']=='sd_6'and int(q['content_version'])==1;newids.append(int(ident))
   bundle=json.loads(q['image_json'])if q['image_json']else None;attachments=[bundle]+bundle.get('additional_images',[])if bundle else[]
   assert len(attachments)==len(names)
   for name,im in zip(names,attachments):
    src=folder/'gambar'/name;stored=Path('/www/study-private/lesson-images')/im['storage_key']
    assert hashlib.sha256(src.read_bytes()).hexdigest()==review['sha256_images'][name]
    assert hashlib.sha256(stored.read_bytes()).hexdigest()==im['sha256']
    with Image.open(src)as a,Image.open(stored)as b:assert a.size==b.size and ImageChops.difference(a.convert('RGB'),b.convert('RGB')).getbbox()is None
    images.add(im['sha256']);refs+=1
   ids.append(int(ident));fps.append(fp);prompts.append(q['prompt'])
  materials.append({'subject':s,'number':n,'folder':str(folder.relative_to(ROOT)),'questions':100,'new':100-expect_shared,'shared':expect_shared,'exact_database_content_matches':100,'csv_sha256':digest,'question_ids':receipt['question_ids'],'alignment':ALIGNMENT[s][n]})
assert len(ids)==len(set(ids))==len(set(fps))==len(set(prompts))==800
assert len(newids)==len(set(newids))==500 and len(sharedids)==len(set(sharedids))==300
assert len(live['questions'])==len(by_scope)==11200 and all(q['status']=='published'for q in live['questions'])
assert len(images)==10 and refs==16
beforecounts={q['code']:int(q['published'])for q in old['grade_counts']};aftercounts={q['code']:int(q['published'])for q in live['grade_counts']}
for g in set(beforecounts)|set(aftercounts):assert aftercounts.get(g,0)==beforecounts.get(g,0)+(800 if g=='sd_6'else 0),(g,beforecounts.get(g),aftercounts.get(g))
report=json.loads((HERE/'CONTENT-REVIEW.json').read_text());assert report['status']=='passed'
(BASE/'VERIFIKASI-ISI-TAHAP-8.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
audit={'date':'2026-11-27','status':'complete','scope':'Kelas6 tahap8: Pengayaan Sosial dan Persiapan Olimpiade IPS','active_materials':8,'verified_questions':800,'unique_question_ids':800,'unique_prompts':800,'new_question_ids':500,'shared_foundation_ids':300,'exact_database_content_matches':800,'difficulty':{'mudah':240,'sedang':240,'sulit':320},'new_advanced_contexts':64,'media':{'distinct_images':10,'new_distinct_images':8,'question_image_references':refs,'source_and_stored_pixels_match':True},'prior_grade_scopes_and_content_preserved':preserved,'grade6_total_active_unique_questions':11200,'published_grade_counts':aftercounts,'master_subjects_verified':SUBJECTS,'errors':[],'materials':materials,'limits':report['limits']}
(BASE/'AUDIT-TAHAP-8.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
progress=ROOT/'docs/kurikulum/bank-soal-progres.csv';before=progress.read_bytes()
with progress.open(encoding='utf-8-sig',newline='')as f:r=csv.DictReader(f);headers=r.fieldnames;rows=list(r)
selected=[r for r in rows if r['kelas']=='kelas-06-sd'and r['jalur']=='pengayaan-sd'and r['mapel']in SUBJECTS];assert len(selected)==8
for r in selected:
 r['status']='aktif';folder=ROOT/r['folder'];review=json.loads((folder/'review.json').read_text());review.update(import_status='published',readback_exact_matches=100);(folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
tmp=progress.with_suffix('.csv.sd6-stage8.tmp')
with tmp.open('w',encoding='utf-8',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(rows)
assert progress.read_bytes()==before,'Concurrent progress update; reread before replacing.'
os.replace(tmp,progress)
print(json.dumps({'status':'complete','active_materials':8,'readback':800,'new':500,'shared':300,'distinct_images':10,'prior_scopes_preserved':preserved},ensure_ascii=False))
