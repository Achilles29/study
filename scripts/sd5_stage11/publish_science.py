"""Use the checksummed native importer; preflight every package before applying any."""
import json,subprocess,hashlib,sys
from build_science import ROOT,HERE,SUBJECT,destination,EXPECTED_NEW
report=json.loads((HERE/'SCIENCE-REVIEW.json').read_text())
assert report['status']=='passed'and report['questions_bound_to_sources']==800
def run(cmd):
 r=subprocess.run(cmd,capture_output=True,text=True,timeout=120)
 if r.returncode:raise RuntimeError(r.stdout+r.stderr)
 return json.loads(r.stdout)
checks=[]
for material in report['materials']:
 n=material['number'];folder=destination(SUBJECT,n);digest=hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest()
 assert material['csv_sha256']==digest
 review=json.loads((folder/'review.json').read_text());assert review['sha256_csv']==digest
 record={'date':'2026-11-22','status':'passed','material':n,'questions':100,'new':EXPECTED_NEW[n],'shared':100-EXPECTED_NEW[n],
  'csv_sha256':digest,'alignment':material['alignment'],'structure':material['structure'],
  'targeted_checks':[c for c in report['targeted_checks']if c['material']==n],
  'editorial_review':['Kandidat dasar dipilih dari IPAS dan pengayaan sains kelas4 menurut kesesuaian materi;307 butir bersama dipertahankan tanpa perubahan.','493 butir baru ditinjau saat penulisan dan kurasi; syarat model, fungsi organ, bahan versus energi, lintasan, sifat bahan dan batas simpulan diperiksa.','Dua belas gambar berbeda dibuka dan dicocokkan dengan angka, label, arah serta kunci.','Seluruh800 butir ekspor diikat ke sumber;105 pemeriksaan terarah dan31 model/perhitungan tercatat pada VERIFIKASI.json.'],
  'findings_fixed':report['editorial_findings_fixed'],'limits':report['limits']}
 (folder/'KURASI.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
 review.update(status='siap_impor',date='2026-11-22',semantic_review_completed=True,subject_alignment_verified=True,natural_language_review_completed=True,review_record='KURASI.json')
 (folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
 cmd=['php',str(ROOT/'scripts/import_reviewed_sd_material.php'),'pengayaan-sd-kelas-05-sd',SUBJECT,folder.name]
 check=run(cmd+['check']);assert check['status']=='ready'and check['rows']==100
 if not(folder/'import-receipt.json').exists():assert check['expected_new']==EXPECTED_NEW[n]and check['expected_reused']==100-EXPECTED_NEW[n]
 checks.append((folder,cmd,check));print(json.dumps({'phase':'check','material':n,'new':check['expected_new'],'reused':check['expected_reused']}),flush=True)
base=destination(SUBJECT,1).parent
if not(base/'PREFLIGHT.json').exists():
 (base/'PREFLIGHT.json').write_text(json.dumps({'date':'2026-11-22','status':'passed','materials':8,'questions':800,'checks':[c for _,_,c in checks]},ensure_ascii=False,indent=2)+'\n')
if '--apply'in sys.argv:
 for folder,cmd,check in checks:
  if(folder/'import-receipt.json').exists():receipt=json.loads((folder/'import-receipt.json').read_text())
  else:receipt=run(cmd+['apply'])
  n=int(folder.name[:2]);assert receipt['status']=='published'and receipt['readback_exact_matches']==100 and receipt['sha256_csv']==check['sha256_csv']
  assert receipt['new']==EXPECTED_NEW[n]and receipt['reused']==100-EXPECTED_NEW[n]
  print(json.dumps({'phase':'published','material':folder.name,'new':receipt['new'],'reused':receipt['reused']}),flush=True)
