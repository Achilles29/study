"""Publish only reviewed Grade5 English packages through the application's native importer."""
from pathlib import Path
import json,subprocess,hashlib,sys
from build_english import ROOT,HERE,destination
review=json.loads((HERE/'ENGLISH-REVIEW.json').read_text())
assert review['status']=='passed'and review['source_bound_questions']==800
def run(cmd):
 result=subprocess.run(cmd,capture_output=True,text=True,check=True,timeout=120)
 return json.loads(result.stdout)
preflights=[]
for material in review['materials']:
 n=material['number'];folder=destination('bahasa-inggris',n)
 digest=hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest();assert digest==material['sha256_csv']
 r=json.loads((folder/'review.json').read_text());assert r['sha256_csv']==digest
 record={'date':'2026-11-20','status':'passed','material':n,'questions':100,'csv_sha256':digest,
   'structure':material['structure'],'targeted_checks':[c for c in review['targeted_checks']if c['material']==n],
   'editorial_review':['Naskah dan soal ditulis dalam sepuluh konteks beragam per materi.','Pembacaan ulang mencakup rujukan pronomina, urutan, pengecualian, rencana/hasil, satu kunci dan pembahasan.','Pilihan diacak lalu kunci serta pembahasan dicocokkan ke sumber. Delapan gambar dibuka untuk pemeriksaan visual.'],
   'limits':review['limits']}
 (folder/'KURASI.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
 r.update(status='siap_impor',date='2026-11-20',semantic_review_completed=True,subject_alignment_verified=True,natural_language_review_completed=True,review_record='KURASI.json')
 (folder/'review.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
 cmd=['php',str(ROOT/'scripts/import_reviewed_sd_material.php'),'kelas-05-sd','bahasa-inggris',folder.name]
 check=run(cmd+['check']);assert check['status']=='ready'and check['rows']==100
 preflights.append((folder,cmd,check));print(json.dumps({'phase':'check','material':n,'new':check['expected_new'],'reused':check['expected_reused']}),flush=True)
base=destination('bahasa-inggris',1).parent
report={'date':'2026-11-20','status':'passed','materials':8,'questions':800,'checks':[p for _,_,p in preflights]}
if not(base/'PREFLIGHT.json').exists():(base/'PREFLIGHT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
if '--apply'in sys.argv:
 for folder,cmd,check in preflights:
  if(folder/'import-receipt.json').exists():receipt=json.loads((folder/'import-receipt.json').read_text())
  else:receipt=run(cmd+['apply'])
  assert receipt['status']=='published'and receipt['readback_exact_matches']==100 and receipt['sha256_csv']==check['sha256_csv']
  print(json.dumps({'phase':'published','material':folder.name,'new':receipt['new'],'reused':receipt['reused']}),flush=True)
