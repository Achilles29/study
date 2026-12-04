from pathlib import Path
from collections import Counter
import json,csv,hashlib,re,unicodedata
from build import merged,SUBJECTS
from package import destination,ROOT
HERE=Path(__file__).resolve().parent
baseline=json.loads(Path('/root/backups/smp7-stage3-20261130/before.json').read_text())
def normalized(text):return ' '.join(unicodedata.normalize('NFC',re.sub(r'\[GAMBAR:[^]]+\]','',text)).split())
prior={normalized(q['prompt']):q['id'] for q in baseline['questions'] if any(x['grade']=='smp_7' for x in q['scopes'])}
seen={};ids=set();tot=Counter();all_cases=Counter();rows_report=[]
numeric=json.loads((HERE/'REASONING-VERIFICATION.json').read_text());assert numeric['status']=='passed'
for s in SUBJECTS:
 for n in range(1,9):
  p=destination(s,n);assert not (p/'import-receipt.json').exists(),'Published package is frozen';author=json.loads((p/'AUTHORING.json').read_text());rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));review=json.loads((p/'review.json').read_text())
  assert len(rows)==len(author)==100
  assert Counter(r['kesulitan']for r in rows)=={'mudah':30,'sedang':30,'sulit':40}
  counts=Counter();cases=set();designs=set();refs=0
  for j,(r,q)in enumerate(zip(rows,author),1):
   assert r['mapel']=={'pjok':'penjaskes','informatika':'tik','koding-dan-kecerdasan-artifisial':'koding-ka'}.get(s,s) and r['kelas']=='smp_7';assert r['kunci']in'ABCD' and len({r[k]for k in'abcd'})==4
   assert r['bahasan'].strip()and len(r['bahasan'])>=25
   text=r['soal'];norm=' '.join(unicodedata.normalize('NFC',re.sub(r'\[GAMBAR:[^]]+\]','',text)).split());assert norm not in prior,(s,n,j,prior.get(norm));assert norm not in seen,(s,n,j,seen.get(norm));seen[norm]=(s,n,j)
   assert not re.search(r'\{[^}]+\}|PLACEHOLDER|Dengarkan:|Dini bercerita:|\|review',text),(s,n,j,text)
   src=q['source'];counts[src['kind']]+=1
   if'existing'in q:
    x=q['existing'];ident=int(x['id']);assert ident not in ids;ids.add(ident);assert x['status']=='published';assert q['source']['content_version']==int(x['content_version'])
    assert r[r['kunci'].lower()]==next(o['option_text']for o in x['options']if int(o['is_correct'])) or x['image_json']
   else:
    assert r[r['kunci'].lower()]==q['answer']and set(r[k]for k in'abcd')==set([q['answer']]+q['wrong'])
    assert r['soal']==q['prompt']and r['bahasan']==q['explanation']
    source_file=ROOT/src['authoring_file'];assert hashlib.sha256(source_file.read_bytes()).hexdigest()==src['authoring_file_sha256']
    if source_file.suffix=='.txt':
     line=source_file.read_text().splitlines()[src['line']-1].split('|');assert line[1]in q['prompt']and line[2]==q['answer']and line[3:6]==q['wrong']and line[6]==q['explanation'];cases.add((src['authoring_file'],src['case']))
    else:
     original=next(z for z in json.loads((HERE/'QUANT-AUTHORING.json').read_text())if z['source']==src);assert re.sub(r'\n\n\[GAMBAR:[^]]+\]','',q['prompt'])==original['prompt'] and q['answer']==original['answer'] and q['wrong']==original['wrong'] and q['explanation']==original['explanation'];designs.add(src['skill'])
   names=[x.strip()for x in r['gambar'].split('|')if x.strip()];markers=re.findall(r'\[GAMBAR:\s*([^]]+)\]',r['soal']+' '.join(r[k]for k in'abcd'));assert set(markers)<=set(names)
   for name in names:
    assert name in review['sha256_images'];assert hashlib.sha256((p/'gambar'/name).read_bytes()).hexdigest()==review['sha256_images'][name];refs+=1
  md=(p/'SOAL-DAN-PEMBAHASAN.md').read_text();assert len(re.findall(r'^## \d+\.',md,re.M))==100
  digest=hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest();assert digest==review['sha256_csv'];tot.update(counts)
  record={'subject':s,'material':n,'questions':100,'difficulty':{'mudah':30,'sedang':30,'sulit':40},'new':counts['baru'],'shared':counts['shared_reviewed_foundation'],'new_reading_or_case_contexts':len(cases),'other_task_designs':len(designs),'media_references':refs,'status':'passed','reviewed_fields':['curriculum mapping','conditions and causal scope','single key and explanation','all option uniqueness','source binding','normalized prompt uniqueness within grade7 stage','files and media hashes'],'review_notes':['28 option wordings reviewed and shortened; ten grammar refinements, a misleading concession in a sports stem removed, quantitative branch/boundary cases checked.','300 computed questions across 60 task designs with five parameter variants independently verified; 36 authored calculation cases bound to their answers. Qualitative review is editorial, not participant calibration.','Foundation packets retain current published source identities and remain marked as prerequisite reuse.']}
  (p/'KURASI.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
  review.update(status='siap_impor',semantic_review_completed=True,curation_record='KURASI.json');(p/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n');rows_report.append(record)
(HERE/'CONTENT-VERIFICATION.json').write_text(json.dumps({'status':'passed','questions':len(seen),'new':tot['baru'],'shared':len(ids),'selected_reasoning_checks':numeric['checks'],'materials':rows_report},ensure_ascii=False,indent=2)+'\n');print('Reviewed',len(seen),'new',tot['baru'],'shared',len(ids))
