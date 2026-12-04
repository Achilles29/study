from core import *
from build import normalized,candidates
from collections import Counter
import re
live={int(q['id']):q for q in json.loads(Path('/root/backups/smp8-remaining-20261201/before.json').read_text())['questions']};prior={normalized(q['prompt'])for q in live.values()if any(s['grade']=='smp_8'for s in q['scopes'])}
verification=json.loads((HERE/'NUMERIC-VERIFICATION.json').read_text());assert verification['status']=='passed';checks={(r['subject'],r['material'],r['design'])for r in verification['records']}
new=candidates();seen=set();ids=set();records=[];newdiff=Counter();sharediff=Counter();selected_checks=0
for e in json.loads((HERE/'BUILD.json').read_text()):
 s,n=e['subject'],e['material'];p=destination(s,n);assert not(p/'import-receipt.json').exists();a=json.loads((p/'AUTHORING.json').read_text());rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));v=json.loads((p/'review.json').read_text());assert len(a)==len(rows)==100
 assert Counter(r['kesulitan']for r in rows)=={'mudah':30,'sedang':30,'sulit':40};nd=Counter();sd=Counter()
 for no,(q,r)in enumerate(zip(a,rows),1):
  assert r['mapel']==CODES.get(s,s)and r['kelas']=='smp_8'and r['kunci']in'ABCD';assert len({normalized(r[k])for k in'abcd'})==4,(s,n,no,'duplicate options')
  if len({normalized(r[k]).lower()for k in'abcd'})<4:assert 'existing'in q and int(q['existing']['id'])==77522 and 'kapital'in r['bahasan']
  assert len(r['bahasan'])>=25 and len(r['soal'])<=5000 and all(len(r[k])<=1000 for k in'abcd')
  key=normalized(r['soal']);assert key not in seen|prior,(s,n,no,'duplicate prompt');seen.add(key);assert not re.search(r'\{[A-Za-z_]\w*\}|PLACEHOLDER|Dengarkan:|Dini bercerita:',r['soal'])
  src=q['source']
  if'existing'in q:
   ident=int(src['question_id']);assert ident not in ids;ids.add(ident);x=q['existing'];assert x['status']=='published'and int(x['content_version'])==src['content_version']
   for field in ['prompt','explanation','options','fingerprint','content_version','image_json']:assert x[field]==live[ident][field]
   sourcefolder=ROOT/src['folder'];receipt=json.loads((sourcefolder/'import-receipt.json').read_text());assert int(receipt['question_ids'][src['number']-1])==ident
   sd[q['difficulty']]+=1
  else:
   assert digest(ROOT/src['authoring_file'])==src['authoring_file_sha256'];candidate=next(x for x in new[s][str(n)]if x['source']['design']==src['design']);assert normalized(candidate['prompt'])==normalized(q['prompt'])
   assert candidate['answer']==q['answer']==r[r['kunci'].lower()]and q['explanation']==r['bahasan']==candidate['explanation'];assert q['wrong']==candidate['wrong']and set(r[k]for k in'abcd')==set([q['answer']]+q['wrong'])
   if q.get('certificate')and q['certificate']['kind']!='qualitative':assert(s,n,src['design'])in checks;selected_checks+=1
   nd[q['difficulty']]+=1
  names=[x for x in r['gambar'].split('|')if x];markers=re.findall(r'\[GAMBAR:\s*([^]]+)\]',r['soal']+' '.join(r[k]for k in'abcd'));assert set(markers)<=set(names)
  for name in names:assert digest(p/'gambar'/name)==v['sha256_images'][name]
 assert digest(p/'impor.csv')==v['sha256_csv'];assert len(re.findall(r'^## \d+\.',(p/'SOAL-DAN-PEMBAHASAN.md').read_text(),re.M))==100
 record={**e,'status':'passed','difficulty':{'mudah':30,'sedang':30,'sulit':40},'new_difficulty':dict(nd),'shared_difficulty':dict(sd),'review_scope':['Soal baru: pengecekan rancangan, syarat, jawaban dan pembahasan; 687 hasil hitung diuji dengan perhitungan/penelusuran terpisah.','Soal pakai ulang: keterlacakan paket terkurasi, versi, opsi dan kunci diperiksa seluruhnya; kesesuaian sumber per materi serta sampel semantik ditinjau. Bukan pembacaan manual ulang seluruh 12.483 butir.','Prasyarat lintas kelas dan variasi/testlet dicatat terbuka. Label sulit bersifat editorial, belum dikalibrasi peserta olimpiade.']};save(p/'KURASI.json',record);v.update(status='siap_impor',semantic_review_completed=True,semantic_review_scope=record['review_scope'],curation_record='KURASI.json');save(p/'review.json',v);records.append(record);newdiff.update(nd);sharediff.update(sd)
assert len(records)==152 and len(seen)==15200 and len(ids)==12483 and selected_checks==verification['checks']
save(HERE/'CONTENT-VERIFICATION.json',dict(status='passed',questions=len(seen),new=sum(r['new']for r in records),shared=len(ids),candidate_calculation_checks=verification['checks'],published_candidate_calculations_checked=selected_checks,new_difficulty=dict(newdiff),shared_difficulty=dict(sharediff),materials=records));print('Curated',len(seen),'shared',len(ids),'independent calculations',selected_checks)
