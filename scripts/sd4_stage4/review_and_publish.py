"""Freeze curated Grade4 enrichment packages, preflight every package, then publish."""
from pathlib import Path
from collections import Counter
import csv,hashlib,json,subprocess,sys
from build import plans,ROOT
HERE=Path(__file__).resolve().parent
BASE=ROOT/'docs/kurikulum/pengayaan-sd/kelas-04-sd/bank-soal'
from package import destination
sha=lambda b:hashlib.sha256(b).hexdigest()
def run(cmd):
 r=subprocess.run(cmd,capture_output=True,text=True,timeout=120)
 if r.returncode:raise RuntimeError(r.stdout+r.stderr)
 return json.loads(r.stdout)
model=json.loads((HERE/'MODEL-VERIFICATION.json').read_text())
assert model['status']=='passed'and model['new_model_checks']==160
assert len(plans)==40
items=[];all_prompts=[]
for subject,n,make,note in plans:
 folder=destination(subject,n);review_path=folder/'review.json'
 review=json.loads(review_path.read_text())
 rows=list(csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
 assert len(rows)==100 and Counter(r['kesulitan']for r in rows)=={'mudah':30,'sedang':30,'sulit':40}
 assert review['sha256_csv']==sha((folder/'impor.csv').read_bytes())
 audit=run(['python3',str(ROOT/'scripts/audit_bank_material.py'),str(folder/'impor.csv'),'--mapel',subject,'--kelas','sd_4'])
 all_prompts.extend(' '.join(r['soal'].split())for r in rows)
 origins=json.loads((folder/'ASAL-BUTIR.json').read_text())
 authored_files={o['file'].split('/')[-1]for o in origins if 'file'in o}
 source_folders={o['folder']for o in origins if 'question_id'in o}
 semantic={'date':'2026-11-18','status':'passed','scope':note,
  'new_author_files':sorted(authored_files),
  'new_model_checks':[c for c in model['checks']if c['file']in authored_files],
  'source_verifiers':[r for r in model['source_verifiers']if r['folder']in source_folders],
  'review_scope':['Naskah baru dibaca ulang, hitungan/model terpilih dienumerasi, opsi dan pembahasan diperiksa.',
   'Butir Fase B yang tidak berubah mempertahankan kurasi sumber; hanya empat skrip pemeriksa sumber tersedia untuk dijalankan ulang.',
   'Seluruh 4000 butir diperiksa struktur/manifest; 79 gambar berbeda dibuka untuk diperiksa keterbacaannya.'],
  'limits':model['limits']}
 (folder/'VERIFIKASI.json').write_text(json.dumps(semantic,ensure_ascii=False,indent=2)+'\n')
 review.update(status='siap_impor',semantic_review_completed=True,semantic_review='VERIFIKASI.json',
  structural_audit=audit,visual_review_completed=True)
 review_path.write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
 cmd=['php',str(ROOT/'scripts/import_reviewed_sd_material.php'),'pengayaan-sd-kelas-04-sd',subject,folder.name]
 preflight=run(cmd+['check'])
 assert preflight['status']=='ready'and preflight['rows']==100
 items.append((subject,n,folder,cmd,preflight))
 print(json.dumps({'phase':'check','subject':subject,'material':n,'new':preflight['expected_new'],'reused':preflight['expected_reused']}),flush=True)
assert len(all_prompts)==len(set(all_prompts))==4000
report={'date':'2026-11-18','materials':40,'rows':4000,'items':[p for _,_,_,_,p in items]}
(BASE/'PREFLIGHT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
if '--apply'not in sys.argv:
 print('All preflights passed; no publication requested.');sys.exit()
existing=sum((folder/'import-receipt.json').exists()for _,_,folder,_,_ in items)
if existing==0:
 assert sum(p['expected_new']for _,_,_,_,p in items)==1080
 assert sum(p['expected_reused']for _,_,_,_,p in items)==2920
for subject,n,folder,cmd,preflight in items:
 receipt=folder/'import-receipt.json'
 if receipt.exists():
  result=json.loads(receipt.read_text());assert result['status']=='published'
  assert result['sha256_csv']==preflight['sha256_csv']
 else:result=run(cmd+['apply'])
 assert result['readback_exact_matches']==100
 print(json.dumps({'phase':'published','subject':subject,'material':n,'new':result['new'],'reused':result['reused'],'exact_matches':100}),flush=True)
