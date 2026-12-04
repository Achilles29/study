from core import *
import subprocess,sys
mode=sys.argv[1];assert mode in['check','apply']
ver=json.loads((HERE/'CONTENT-VERIFICATION.json').read_text());assert ver['status']=='passed'and ver['questions']==4800
if mode=='apply':
 pre=json.loads((HERE/'PREFLIGHT.json').read_text());assert len(pre)==48 and all(e['status']=='ready'for e in pre)
results=[]
for e in ver['materials']:
 g,s,n=e['grade'],e['subject'],e['material'];p=destination(g,s,n);topic=parent(g,s,n).name;h=digest(p/'impor.csv')
 if(p/'import-receipt.json').exists():
  assert mode=='apply';r=json.loads((p/'import-receipt.json').read_text());assert r['sha256_csv']==h and r['status']=='published';results.append({**r,'target_grade':g,'material':n});continue
 r=subprocess.run(['php','scripts/import_smp_quality_g9_20261201.php',f'kelas-0{g}-smp',s,topic,mode],cwd=ROOT,text=True,capture_output=True)
 (HERE/f'{mode}-g{g}-{s}-{n:02}.log').write_text(r.stdout+r.stderr);assert r.returncode==0,(g,s,n,r.stdout[-1500:],r.stderr[-500:])
 lines=[x for x in r.stdout.splitlines()if x.startswith('{')];assert lines,(g,s,n);record=json.loads(lines[-1]);assert record['sha256_csv']==h
 if mode=='check':assert(record['expected_new'],record['expected_reused'])==(e['new'],e['reused']),(e,record)
 else:assert(record['new'],record['reused'])==(e['new'],e['reused'])and record['readback_exact_matches']==100
 results.append({**record,'target_grade':g,'material':n});print(mode,g,s,n,record['status'],flush=True)
save(HERE/('PREFLIGHT.json'if mode=='check'else'PUBLISHED.json'),results)
