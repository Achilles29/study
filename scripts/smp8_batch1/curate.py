from core import *
from build import normalized
from collections import Counter
import re
live={int(q['id']):q for q in json.loads(Path('/root/backups/smp8-batch1-20261130/before.json').read_text())['questions']};prior={normalized(q['prompt'])for q in live.values()if any(s['grade']=='smp_8'for s in q['scopes'])}
math=json.loads((HERE/'MATH-VERIFICATION.json').read_text());science=json.loads((HERE/'SCIENCE-VERIFICATION.json').read_text());assert math['status']==science['status']=='passed'
checks={('matematika',r['material'],r['design'],r['variant'])for r in math['records']}|{('ipa',r['material'],r['design'],r['variant'])for r in science['records']}
candidates={'matematika':json.loads((HERE/'MATH-NEW.json').read_text()),'ipa':json.loads((HERE/'SCIENCE-NEW.json').read_text())};seen=set();ids=set();records=[];newdiff=Counter();sharediff=Counter();selected_checks=0
for e in json.loads((HERE/'BUILD.json').read_text()):
 s,n=e['subject'],e['material'];p=destination(s,n);assert not(p/'import-receipt.json').exists();a=json.loads((p/'AUTHORING.json').read_text());rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));v=json.loads((p/'review.json').read_text());assert len(a)==len(rows)==100
 assert Counter(r['kesulitan']for r in rows)=={'mudah':30,'sedang':30,'sulit':40};nd=Counter();sd=Counter()
 for no,(q,r)in enumerate(zip(a,rows),1):
  assert r['mapel']==s and r['kelas']=='smp_8'and r['kunci']in'ABCD';assert len({normalized(r[k]).lower()for k in'abcd'})==4
  assert len(r['bahasan'])>=25 and len(r['soal'])<=5000 and all(len(r[k])<=1000 for k in'abcd')
  key=normalized(r['soal']);assert key not in seen|prior,(s,n,no,'duplicate prompt');seen.add(key);assert not re.search(r'\{[A-Za-z_]\w*\}|PLACEHOLDER|Dengarkan:|Dini bercerita:',r['soal'])
  src=q['source']
  if'existing'in q:
   ident=int(src['question_id']);assert ident not in ids;ids.add(ident);x=q['existing'];assert x['status']=='published'and int(x['content_version'])==src['content_version']
   for field in ['prompt','explanation','options','fingerprint','content_version','image_json']:assert x[field]==live[ident][field]
   sd[q['difficulty']]+=1
  else:
   assert digest(ROOT/src['authoring_file'])==src['authoring_file_sha256'];candidate=next(x for x in candidates[s][str(n)]if x['source']['design']==src['design']and x['source']['variant']==src['variant']);assert normalized(candidate['prompt'])==normalized(q['prompt'])
   assert candidate['answer']==q['answer']==r[r['kunci'].lower()]and q['explanation']==r['bahasan']==candidate['explanation'];assert q['wrong']==candidate['wrong']and set(r[k]for k in'abcd')==set([q['answer']]+q['wrong'])
   if q.get('certificate'):assert(s,n,src['design'],src['variant'])in checks;selected_checks+=1
   nd[q['difficulty']]+=1
  names=[x for x in r['gambar'].split('|')if x];markers=re.findall(r'\[GAMBAR:\s*([^]]+)\]',r['soal']+' '.join(r[k]for k in'abcd'));assert set(markers)<=set(names)
  for name in names:assert digest(p/'gambar'/name)==v['sha256_images'][name]
 assert digest(p/'impor.csv')==v['sha256_csv'];assert len(re.findall(r'^## \d+\.',(p/'SOAL-DAN-PEMBAHASAN.md').read_text(),re.M))==100
 record={**e,'status':'passed','difficulty':{'mudah':30,'sedang':30,'sulit':40},'new_difficulty':dict(nd),'shared_difficulty':dict(sd),'notes':['Cakupan materi,syarat model,opsi,kunci,penjelasan dan asal diperiksa.','Seluruh hitungan baru yang dipilih memiliki pemeriksaan terpisah; jawaban kualitatif ditinjau editorial.','Asal prasyarat dan varian desain dinyatakan; tidak mengklaim seluruh sumber dibaca manual ulang atau ide independen.','Kesulitan editorial belum dikalibrasi peserta olimpiade.']};save(p/'KURASI.json',record);v.update(status='siap_impor',semantic_review_completed=True,curation_record='KURASI.json');save(p/'review.json',v);records.append(record);newdiff.update(nd);sharediff.update(sd)
save(HERE/'CONTENT-VERIFICATION.json',{'status':'passed','questions':len(seen),'new':sum(r['new']for r in records),'shared':len(ids),'candidate_calculation_checks':math['checks']+science['checks'],'published_candidate_calculations_checked':selected_checks,'new_difficulty':dict(newdiff),'shared_difficulty':dict(sharediff),'materials':records});print('Curated',len(seen),'shared',len(ids),'selected calculations',selected_checks)
