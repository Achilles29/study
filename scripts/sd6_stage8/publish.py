"""Native preflight for all 8 packages before applying the authorized publication."""
from pathlib import Path
import sys,json,hashlib,subprocess
from build import *
R=json.loads((HERE/'CONTENT-REVIEW.json').read_text());assert R['status']=='passed'and R['questions_bound_to_sources']==800
BASE=ROOT/'docs/kurikulum/pengayaan-sd/kelas-06-sd/bank-soal'
def run(cmd):
 p=subprocess.run(cmd,capture_output=True,text=True,timeout=120)
 if p.returncode:raise RuntimeError(p.stdout+p.stderr)
 return json.loads(p.stdout)
# Confirm the wrapper still rejects unsupported paths before opening application state.
for invalid in ['kelas-02-sd','kelas-07-sd','pengayaan-sd-kelas-07-sd','../kelas-06-sd']:
 p=subprocess.run(['php',str(ROOT/'scripts/import_reviewed_sd_material.php'),invalid,'matematika','01-topik','check'],capture_output=True,text=True)
 assert p.returncode!=0 and 'Rejected arguments'in p.stderr,(invalid,p.stdout)
checks=[]
for m in R['materials']:
 s,n=m['subject'],m['number'];folder=destination(s,n);digest=hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest();assert digest==m['csv_sha256']
 review=json.loads((folder/'review.json').read_text());assert review['sha256_csv']==digest
 if not(folder/'import-receipt.json').exists():
  record={'date':'2026-11-27','status':'passed','subject':s,'material':n,'questions':100,'new':m['new'],'shared':m['shared'],'csv_sha256':digest,'alignment':m['alignment'],'structure':m['structure'],
   'targeted_checks':[c for c in R['targeted_semantic_checks']if c['subject']==s and c['material']==n],
   'computational_checks':[c for c in R['independent_computational_checks']if c['subject']==s and c['material']==n],
   'content_verification':'../../VERIFIKASI-ISI-TAHAP-8.json','editorial_findings_fixed':R['editorial_findings_fixed'],'source_review_limits':R['source_review_limits'],'limits':R['limits'],
   'images_visually_reviewed':[dict(im,file=str(Path(im['file']).relative_to(ROOT)))for im in R['images_opened_and_context_matched']if im['subject']==s and im['material']==n]}
  (folder/'KURASI.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
  review.update(status='siap_impor',date='2026-11-27',semantic_review_completed=True,subject_alignment_verified=True,natural_language_review_completed=True,review_record='KURASI.json')
  (folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
 cmd=['php',str(ROOT/'scripts/import_reviewed_sd_material.php'),'pengayaan-sd-kelas-06-sd',s,folder.name];check=run(cmd+['check'])
 assert check['status']=='ready'and check['rows']==100 and check['sha256_csv']==digest
 if not(folder/'import-receipt.json').exists():assert(check['expected_new'],check['expected_reused'])==(m['new'],m['shared']),(m,check)
 checks.append((m,folder,cmd,check));print(json.dumps({'phase':'check','subject':s,'material':n,'new':check['expected_new'],'shared':check['expected_reused']}),flush=True)
if not(BASE/'PREFLIGHT-TAHAP-8.json').exists():
 (BASE/'PREFLIGHT-TAHAP-8.json').write_text(json.dumps({'date':'2026-11-27','status':'passed','materials':8,'questions':800,'checks':[c for _,_,_,c in checks]},ensure_ascii=False,indent=2)+'\n')
if '--apply'in sys.argv:
 for m,folder,cmd,check in checks:
  receipt=json.loads((folder/'import-receipt.json').read_text())if(folder/'import-receipt.json').exists()else run(cmd+['apply'])
  assert receipt['status']=='published'and receipt['readback_exact_matches']==100 and receipt['sha256_csv']==check['sha256_csv']
  assert(receipt['new'],receipt['reused'])==(m['new'],m['shared'])
  print(json.dumps({'phase':'published','subject':m['subject'],'material':m['number'],'new':receipt['new'],'shared':receipt['reused']}),flush=True)
