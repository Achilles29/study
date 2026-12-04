"""Preflight all eight reviewed packages, then publish with checksummed native imports."""
from pathlib import Path
import json,subprocess,hashlib,sys
from build_pancasila import ROOT,HERE,SUBJECT,destination
report=json.loads((HERE/'PANCASILA-REVIEW.json').read_text())
assert report['status']=='passed'and report['questions_bound_to_reviewed_sources']==800
def run(cmd):
 r=subprocess.run(cmd,capture_output=True,text=True,timeout=120)
 if r.returncode:raise RuntimeError(r.stdout+r.stderr)
 return json.loads(r.stdout)
all_checks=[]
for material in report['materials']:
 n=material['number'];folder=destination(SUBJECT,n);digest=hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest()
 assert material['csv_sha256']==digest
 review=json.loads((folder/'review.json').read_text());assert review['sha256_csv']==digest
 record={'date':'2026-11-21','status':'passed','material':n,'questions':100,'new':40,'shared':60,'csv_sha256':digest,
  'alignment':material['alignment'],'structure':material['structure'],'targeted_checks':[c for c in report['targeted_checks']if c['material']==n],
  'editorial_review':['Soal dasar, kunci dan kaitan dengan materi ditinjau dari isi bank terkini; gambar sumber dibuka.','Kasus sulit ditulis khusus kelas 5, ditinjau kembali untuk batas simpulan, hak, tanggung jawab, kesetaraan dan satu kunci.','Semua sebelas gambar berbeda paket diperiksa; tiga gambar dasar tetap memakai sumber yang sama.','Draf status papan informasi diperjelas agar jawaban kemajuan tidak menambahkan fakta yang belum disebut.'],
  'limits':report['limits']}
 (folder/'KURASI.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
 review.update(status='siap_impor',date='2026-11-21',semantic_review_completed=True,subject_alignment_verified=True,natural_language_review_completed=True,review_record='KURASI.json')
 (folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
 cmd=['php',str(ROOT/'scripts/import_reviewed_sd_material.php'),'kelas-05-sd',SUBJECT,folder.name]
 check=run(cmd+['check']);assert check['status']=='ready'and check['rows']==100
 if not(folder/'import-receipt.json').exists():assert check['expected_new']==40 and check['expected_reused']==60
 all_checks.append((folder,cmd,check));print(json.dumps({'phase':'check','material':n,'new':check['expected_new'],'reused':check['expected_reused']}),flush=True)
base=destination(SUBJECT,1).parent
if not(base/'PREFLIGHT.json').exists():
 (base/'PREFLIGHT.json').write_text(json.dumps({'date':'2026-11-21','status':'passed','materials':8,'questions':800,'checks':[c for _,_,c in all_checks]},ensure_ascii=False,indent=2)+'\n')
if '--apply'in sys.argv:
 for folder,cmd,check in all_checks:
  if(folder/'import-receipt.json').exists():receipt=json.loads((folder/'import-receipt.json').read_text())
  else:receipt=run(cmd+['apply'])
  assert receipt['status']=='published'and receipt['readback_exact_matches']==100 and receipt['sha256_csv']==check['sha256_csv']
  assert receipt['new']==40 and receipt['reused']==60
  print(json.dumps({'phase':'published','material':folder.name,'new':40,'reused':60}),flush=True)
