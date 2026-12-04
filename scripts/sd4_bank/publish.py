"""Check then publish one explicitly reviewed material through the native bank importer."""
from pathlib import Path
import json,subprocess,sys
from package import ROOT,destination,MASTER_CODES
subject=sys.argv[1];n=int(sys.argv[2]);p=destination(subject,n);review=json.loads((p/'review.json').read_text());assert review['status']=='siap_impor'and review['semantic_review_completed']
audit=['python3',str(ROOT/'scripts/audit_bank_material.py'),str(p/'impor.csv'),'--mapel',MASTER_CODES.get(subject,subject),'--kelas','sd_4']
if subject=='bahasa-indonesia'and n==8:audit.append('--case-sensitive-options')
a=subprocess.run(audit,capture_output=True,text=True)
if a.returncode:raise RuntimeError(a.stdout+a.stderr)
cmd=['php',str(ROOT/'scripts/import_reviewed_sd_material.php'),'kelas-04-sd',subject,p.name]
result=subprocess.run(cmd+['check'],capture_output=True,text=True)
if result.returncode:raise RuntimeError(result.stdout+result.stderr)
preflight=json.loads(result.stdout)
if(p/'import-receipt.json').exists():
 prior=json.loads((p/'import-receipt.json').read_text());assert prior['status']=='published'and prior['sha256_csv']==review['sha256_csv'];print(json.dumps({'status':'already_published','subject':subject,'material':n,'preflight':preflight},ensure_ascii=False));sys.exit()
result=subprocess.run(cmd+['apply'],capture_output=True,text=True)
if result.returncode:raise RuntimeError(result.stdout+result.stderr)
d=json.loads(result.stdout);assert d['readback_exact_matches']==100;print(json.dumps({k:v for k,v in d.items()if k not in['question_ids','fingerprints']},ensure_ascii=False))
