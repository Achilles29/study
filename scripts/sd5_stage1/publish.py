"""Approve checksummed Grade5 stage-one packages; preflight all before any apply."""
from pathlib import Path
import csv,json,hashlib,subprocess,sys
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
BASE=ROOT/'docs/kurikulum/kelas-05-sd/bank-soal';SUBJECTS=['matematika','bahasa-indonesia','ipas']
def run(cmd):
 r=subprocess.run(cmd,capture_output=True,text=True,timeout=120)
 if r.returncode:raise RuntimeError(r.stdout+r.stderr)
 return json.loads(r.stdout)
numeric=json.loads((HERE/'NUMERIC-REVIEW.json').read_text());content=json.loads((HERE/'CONTENT-REVIEW.json').read_text())
assert numeric['status']==content['status']=='passed'and numeric['numeric_certificates_passed']==800
progress=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
chosen=[r for r in progress if r['jalur']=='inti'and r['kelas']=='kelas-05-sd'and r['mapel']in SUBJECTS]
assert len(chosen)==24
preflights=[];prompts=[]
for row in chosen:
 folder=ROOT/row['folder'];subject=row['mapel'];n=int(row['nomor_materi'])
 audit_cmd=['python3',str(ROOT/'scripts/audit_bank_material.py'),str(folder/'impor.csv'),'--mapel',subject,'--kelas','sd_5']
 if subject=='bahasa-indonesia'and n==8:audit_cmd+=['--case-sensitive-options']
 audit=run(audit_cmd)
 items=json.loads((folder/'AUTHORING.json').read_text())
 rows=list(csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
 assert len(items)==len(rows)==100
 by_prompt={it['prompt']:it for it in items}
 for r in rows:
  it=by_prompt[r['soal']];assert r[r['kunci'].lower()]==it['answer']and r['bahasan']==it['explanation']
  prompts.append(' '.join(r['soal'].split()).casefold())
 review=json.loads((folder/'review.json').read_text())
 digest=hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest();assert digest==review['sha256_csv']
 for file,expected in review['sha256_images'].items():assert hashlib.sha256((folder/'gambar'/file).read_bytes()).hexdigest()==expected
 record={'date':'2026-11-20','status':'passed','subject':subject,'grade':'sd_5','material':row['materi'],'semester':row['semester'],'questions':100,
  'csv_sha256':digest,'structure':audit,'scope_bound_items':100,'numeric_certificates':100 if subject=='matematika'else 0,
  'targeted_checks':[c for c in content['checks']if c['subject']==subject and c['material']==n],
  'editorial_review':['Mapel dan materi dicocokkan dengan rancangan kelas 5/Fase C.','Naskah, pilihan, satu kunci dan pembahasan ditinjau saat penulisan dan kurasi ulang.','Keadaan angka/syarat dan keterbacaan gambar diperiksa; kesalahan draf dicatat pada acuan kurasi.'],
  'limits':content['limits']}
 (folder/'KURASI.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
 review.update(status='siap_impor',date='2026-11-20',semantic_review_completed=True,subject_alignment_verified=True,natural_language_review_completed=True,review_record='KURASI.json')
 (folder/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
 cmd=['php',str(ROOT/'scripts/import_reviewed_sd_material.php'),'kelas-05-sd',subject,folder.name]
 preflight=run(cmd+['check']);assert preflight['status']=='ready'and preflight['rows']==100
 preflights.append((folder,cmd,preflight))
 print(json.dumps({'phase':'check','subject':subject,'material':n,'new':preflight['expected_new'],'reused':preflight['expected_reused']}),flush=True)
assert len(prompts)==len(set(prompts))==2400
report={'date':'2026-11-20','status':'passed','materials':24,'rows':2400,'new':sum(p['expected_new']for _,_,p in preflights),'reused':sum(p['expected_reused']for _,_,p in preflights),'checks':[p for _,_,p in preflights]}
if not(BASE/'PREFLIGHT.json').exists()or not any(BASE.glob('*/*/import-receipt.json')):(BASE/'PREFLIGHT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
if '--apply'not in sys.argv:
 print(json.dumps({k:v for k,v in report.items()if k!='checks'}));sys.exit()
for folder,cmd,preflight in preflights:
 if(folder/'import-receipt.json').exists():
  receipt=json.loads((folder/'import-receipt.json').read_text());assert receipt['sha256_csv']==preflight['sha256_csv']
 else:receipt=run(cmd+['apply'])
 assert receipt['status']=='published'and receipt['readback_exact_matches']==100
 print(json.dumps({'phase':'published','subject':receipt['subject'],'material':folder.name,'new':receipt['new'],'reused':receipt['reused'],'exact_matches':100}),flush=True)
