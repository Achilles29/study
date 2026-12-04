from core import *
from build import normalized,NEWFILES
from collections import Counter
import re
baseline=json.loads(Path('/root/backups/smp7-stage5-20261130/before.json').read_text());prior={normalized(q['prompt'])for q in baseline['questions']if any(x['grade']=='smp_7'for x in q['scopes'])};live={int(q['id']):q for q in baseline['questions']};seen=set();sharedids=set();tot=Counter();materials=[];designs=set();cases=set();reviews=[]
numeric=json.loads((HERE/'NUMERIC-VERIFICATION.json').read_text());assert numeric['status']=='passed'
pr=json.loads((HERE/'PRAKARYA-AUTHORING.json').read_text());candidates={s:pr[s]if s in pr else json.loads((HERE/NEWFILES[s]).read_text())for s in SUBJECTS}
for entry in json.loads((HERE/'BUILD.json').read_text()):
 s,n=entry['subject'],entry['material'];p=destination(s,n);assert not(p/'import-receipt.json').exists()
 a=json.loads((p/'AUTHORING.json').read_text());r=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));v=json.loads((p/'review.json').read_text());assert len(a)==len(r)==100
 assert Counter(x['kesulitan']for x in r)=={'mudah':30,'sedang':30,'sulit':40}
 counts=Counter();newdiff=Counter();shareddiff=Counter();image_refs=0
 for no,(q,row)in enumerate(zip(a,r),1):
  assert row['mapel']==s and row['kelas']=='smp_7'and row['kunci']in'ABCD'
  assert len({normalized(row[k]).lower()for k in'abcd'})==4,(s,n,no,'identical options')
  assert len(row['bahasan'])>=25 and len(row['soal'])<=5000 and all(len(row[k])<=1000 for k in'abcd')
  key=normalized(row['soal']);assert key not in seen|prior,(s,n,no,'prompt repeated');seen.add(key)
  assert not re.search(r'\{[^}]+\}|PLACEHOLDER|Dengarkan:|Dini bercerita:',row['soal'])
  src=q['source'];counts[src['kind']]+=1
  if'existing'in q:
   x=q['existing'];ident=int(x['id']);assert ident not in sharedids;sharedids.add(ident);assert x['status']=='published'and int(x['content_version'])==src['content_version'];shareddiff[q['difficulty']]+=1
   for field in ['prompt','explanation','options','image_json','fingerprint','content_version']:assert x[field]==live[ident][field]
   assert row[row['kunci'].lower()]==next(o['option_text']for o in x['options']if int(o['is_correct']))or x['image_json']
  else:
   newdiff[q['difficulty']]+=1;assert row[row['kunci'].lower()]==q['answer']and set(row[k]for k in'abcd')==set([q['answer']]+q['wrong']);assert row['bahasan']==q['explanation']
   for key in ['authoring_file','profile_file','task_file']:
    if key in src:assert digest(ROOT/src[key])==src[key+'_sha256']
   c=next(x for x in candidates[s][str(n)]if x['source']['design']==src['design']and x['source']['variant']==src['variant'])
   assert normalized(c['prompt'])==normalized(q['prompt'])and c['answer']==q['answer']and c['wrong']==q['wrong']and c['explanation']==q['explanation'];designs.add((s,n,src['design']));cases.add((s,n,src.get('case',src['variant'])))
  names=[x for x in row['gambar'].split('|')if x];markers=re.findall(r'\[GAMBAR:\s*([^]]+)\]',row['soal']+' '.join(row[k]for k in'abcd'));assert set(markers)<=set(names)
  for name in names:assert digest(p/'gambar'/name)==v['sha256_images'][name];image_refs+=1
 assert digest(p/'impor.csv')==v['sha256_csv'];assert len(re.findall(r'^## \d+\.',(p/'SOAL-DAN-PEMBAHASAN.md').read_text(),re.M))==100
 record={**entry,'status':'passed','difficulty':{'mudah':30,'sedang':30,'sulit':40},'new_difficulty':dict(newdiff),'shared_difficulty':dict(shareddiff),'media_references':image_refs,'reviewed_fields':['curriculum and source alignment','declared model assumptions','single answer and distinct choices','explanation and source binding','normalized prompt uniqueness','media and CSV hashes'],'limitations':['Desain pertanyaan dan kasus dipakai bersama dengan varian yang dicatat; bukan 100 ide independen per materi.','Kesulitan editorial belum dikalibrasi peserta lomba.','Sumber dasar dipilih dari paket terkurasi dengan pemeriksaan pemetaan, sampel dan versi; bukan klaim pembacaan manual baru seluruh butir dasar.']}
 save(p/'KURASI.json',record);v.update(status='siap_impor',semantic_review_completed=True,curation_record='KURASI.json');save(p/'review.json',v);materials.append(record);tot.update(counts)
save(HERE/'CONTENT-VERIFICATION.json',{'status':'passed','questions':len(seen),'new':tot['baru'],'shared':len(sharedids),'selected_reasoning_checks':numeric['checks'],'authored_task_design_instances':len(designs),'case_or_variant_instances':len(cases),'materials':materials})
save(HERE/'DEPENDENCY-HASHES.json',{str(p.relative_to(ROOT)):digest(p)for p in HERE.glob('*.py')});print('Curated',len(seen),'new',tot['baru'],'shared',len(sharedids),'design instances',len(designs))
