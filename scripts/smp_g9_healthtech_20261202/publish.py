from core import *
import subprocess,sys
s=sys.argv[1];n=int(sys.argv[2]);assert s in SUBJECTS and 1<=n<=8
p=destination(s,n);assert not(p/'import-receipt.json').exists(),'Published material is frozen'
review=json.loads((p/'review.json').read_text());assert review['status']=='siap_impor'and review['semantic_review_completed']
records=[]
for mode in['check','apply']:
 run=subprocess.run(['php','scripts/import_smp_g9_healthtech_20261202.php','kelas-09-smp',s,p.name,mode],cwd=ROOT,text=True,capture_output=True)
 (HERE/f'{mode}-{s}-{n:02}.log').write_text(run.stdout+run.stderr)
 assert run.returncode==0,(s,n,mode,run.stdout[-1800:],run.stderr[-500:])
 result=json.loads(next(x for x in reversed(run.stdout.splitlines())if x.startswith('{')))
 assert result['sha256_csv']==digest(p/'impor.csv')
 if mode=='check':assert result['status']=='ready'and result['expected_new']==100 and result['expected_reused']==0
 else:assert result['status']=='published'and result['new']==100 and result['reused']==0 and result['readback_exact_matches']==100
 records.append(result)
save(HERE/f'PUBLISHED-{s}-{n:02}.json',records)
review.update(import_status='published',readback_exact_matches=100);save(p/'review.json',review)
print(s,n,'published100; exact readback100')
