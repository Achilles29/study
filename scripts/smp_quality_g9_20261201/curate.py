from core import *
from build import candidates,normalized
from collections import Counter
import re
ver=json.loads((HERE/'NUMERIC-VERIFICATION.json').read_text());assert ver['status']=='passed'
checks={(r['grade'],r['subject'],r['material'],r['design'])for r in ver['records']};constants={(r['grade'],r['subject'],r['material'],r['design'])for r in ver['constant_records']};new=candidates();seen={8:set(),9:set()};records=[];selected_checks=0;constant_bindings=0
for e in json.loads((HERE/'BUILD.json').read_text()):
 g,s,n=e['grade'],e['subject'],e['material'];p=destination(g,s,n);assert not(p/'import-receipt.json').exists();a=json.loads((p/'AUTHORING.json').read_text());rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));review=json.loads((p/'review.json').read_text())
 assert len(a)==len(rows)==100 and Counter(r['kesulitan']for r in rows)=={'mudah':30,'sedang':30,'sulit':40}
 sourceids=set();methods=0;editorial=0
 for q,r in zip(a,rows):
  assert r['mapel']==s and r['kelas']==f'smp_{g}'and r['kunci']in'ABCD'
  assert len({normalized(r[k])for k in'abcd'})==4
  key=normalized(r['soal']);assert key not in seen[g];seen[g].add(key);assert len(r['soal'])<=5000 and len(r['bahasan'])>=25
  assert not re.search(r'\{[A-Za-z_]\w*\}|Dengarkan:|Dini bercerita:|PLACEHOLDER',r['soal'])
  src=q['source']
  if'existing'in q:
   ident=src['question_id'];assert ident not in sourceids;sourceids.add(ident);original=LIVE[ident]
   for field in ['prompt','explanation','options','content_version','fingerprint','image_json']:assert q['existing'][field]==original[field]
   receipt=json.loads((ROOT/src['folder']/'import-receipt.json').read_text());assert int(receipt['question_ids'][src['number']-1])==ident
  else:
   assert digest(ROOT/src['authoring_file'])==src['authoring_file_sha256'];candidate=next(z for z in new[str(g)][s][str(n)]if z['source']['design']==src['design'])
   assert normalized(q['prompt'])==normalized(candidate['prompt']);assert q['answer']==candidate['answer']==r[r['kunci'].lower()]and q['explanation']==r['bahasan']==candidate['explanation']
   assert set(r[k]for k in'abcd')==set([q['answer'],*q['wrong']])
   if q.get('certificate'):
    ck=(g,s,n,src['design'])
    if q['certificate']['kind']=='identity':assert ck in constants;editorial+=1
    else:assert ck in checks;methods+=1
  names=[name for name in r['gambar'].split('|')if name];refs=re.findall(r'\[GAMBAR:\s*([^]]+)\]',r['soal']+' '.join(r[k]for k in'abcd'));assert set(refs)<=set(names)
  for name in names:assert digest(p/'gambar'/name)==review['sha256_images'][name]
 assert digest(p/'impor.csv')==review['sha256_csv']
 notes=['Semua struktur, empat opsi, kunci, sumber, versi, hash, dan duplikasi persis diperiksa.','Peninjauan editorial memeriksa cakupan, bukti, dan batas penafsiran; label sulit belum dikalibrasi pengguna atau kompetisi.','Kasus/testlet serta varian dinyatakan, bukan seluruh soal berupa ide independen.','Kelas9 Matematika materi2–3 merupakan pengayaan transisi FaseE, bukan tuntutan inti CP FaseD.']
 record={**e,'status':'passed','independent_numeric_checks':methods,'constant_bindings_editorial':editorial,'notes':notes};save(p/'KURASI.json',record);review.update(status='siap_impor',semantic_review_completed=True,semantic_review_scope=notes,curation_record='KURASI.json');save(p/'review.json',review);records.append(record);selected_checks+=methods;constant_bindings+=editorial
assert len(records)==48 and len(seen[8])==len(seen[9])==2400
save(HERE/'CONTENT-VERIFICATION.json',dict(status='passed',questions=4800,new=sum(e['new']for e in records),reused=sum(e['reused']for e in records),selected_independent_checks=selected_checks,constant_bindings_editorial=constant_bindings,candidate_independent_checks=ver['checks'],materials=records));print('Curated4800; new',sum(e['new']for e in records),'selected independent checks',selected_checks,'constant bindings',constant_bindings)
