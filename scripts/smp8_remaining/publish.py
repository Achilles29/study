"""Guarded native check/apply. Never rewrite a published material."""
from pathlib import Path
import subprocess,json,sys,hashlib
from core import destination,ROOT,gradefolder
HERE=Path(__file__).resolve().parent
mode=sys.argv[1]if len(sys.argv)==2 else'';assert mode in ['check','apply']
verified=json.loads((HERE/'CONTENT-VERIFICATION.json').read_text());assert verified['status']=='passed'and verified['questions']==15200
if mode=='apply':
 pre=json.loads((HERE/'PREFLIGHT.json').read_text());assert len(pre)==152 and all(x['status']=='ready'for x in pre)
result=[]
for entry in verified['materials']:
 s,n=entry['subject'],entry['material'];p=destination(s,n);digest=hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest()
 assert json.loads((p/'review.json').read_text())['status']=='siap_impor'
 if mode=='apply':assert next(x['sha256_csv']for x in pre if x['subject']==s and x['topic']==p.name)==digest
 receipt=p/'import-receipt.json'
 if receipt.exists():
  assert mode=='apply';existing=json.loads(receipt.read_text());assert existing['sha256_csv']==digest and existing['status']=='published';result.append(existing);print('Already committed:',s,n,flush=True);continue
 r=subprocess.run(['php','scripts/import_reviewed_smp8_remaining_material.php',gradefolder(s),s,p.name,mode],cwd=ROOT,text=True,capture_output=True)
 (HERE/f'{mode}-{s}-{n:02}.log').write_text(r.stdout+r.stderr)
 assert r.returncode==0,(mode,s,n,r.stdout[-2500:],r.stderr[-1000:])
 lines=[l for l in r.stdout.splitlines()if l.startswith('{')];assert lines,(s,n,r.stdout[-1000:]);item=json.loads(lines[-1]);result.append(item)
 assert item['sha256_csv']==digest
 if mode=='check':assert item['expected_new']==entry['new']and item['expected_reused']==entry['shared']
 else:assert item['new']==entry['new']and item['reused']==entry['shared']and item['readback_exact_matches']==100
 print(mode,s,n,item['status'],'new',entry['new'],'shared',entry['shared'],flush=True)
(HERE/('PREFLIGHT.json'if mode=='check'else'PUBLISHED.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
