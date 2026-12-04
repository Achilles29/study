from core import *
from collections import Counter
from urllib.parse import unquote
import ast,re,subprocess
BASE=ROOT/'docs/kurikulum/kelas-08-smp/bank-soal';ENR=ROOT/'docs/kurikulum/pengayaan-smp/kelas-08-smp/bank-soal';BACK=Path('/root/backups/smp8-remaining-20261201')
audit=json.loads((BASE/'AUDIT-SISA-19.json').read_text());assert audit['status']=='complete'and audit['exact_database_content_matches']==15200
before=list(csv.DictReader((BACK/'docs__kurikulum__bank-soal-progres.csv').open(encoding='utf-8-sig')));after=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')));assert len(before)==len(after)
allowed={r['folder']for r in SCOPE};changed=[]
for a,b in zip(before,after):
 if a!=b:
  assert b['folder']in allowed and b['kelas']=='kelas-08-smp'and b['status']=='aktif';assert {k:v for k,v in a.items()if k!='status'}=={k:v for k,v in b.items()if k!='status'};changed.append(b['folder'])
assert len(changed)==152 and set(changed)==allowed
for f in ['scripts/import_reviewed_smp8_batch1_material.php','application/controllers/cli/Import_reviewed_smp8_batch1_material.php']:
 assert (ROOT/f).read_bytes()==(BACK/f.replace('/','__')).read_bytes(),f
for relative in ['docs/kurikulum/bank-soal-progres.md','docs/kurikulum/README.md','docs/kurikulum/kelas-08-smp/bank-soal/README.md']:
 backup=BACK/relative.replace('/','__');assert (ROOT/relative).read_bytes().startswith(backup.read_bytes()),relative
links=0;blocks=0;media=0;keys=Counter();new=shared=0;allids=set();fingerprints=set()
for s in SUBJECTS:
 for n in range(1,9):
  p=destination(s,n);r=json.loads((p/'import-receipt.json').read_text());v=json.loads((p/'review.json').read_text());a=json.loads((p/'AUTHORING.json').read_text());origin=json.loads((p/'ASAL-BUTIR.json').read_text());k=json.loads((p/'KURASI.json').read_text())
  assert r['status']==v['import_status']=='published'and v['readback_exact_matches']==100 and k['status']=='passed'
  assert digest(p/'impor.csv')==r['sha256_csv']==v['sha256_csv'];assert len(r['question_ids'])==len(r['fingerprints'])==100
  assert not(allids&set(r['question_ids']));allids.update(r['question_ids']);assert not(fingerprints&set(r['fingerprints']));fingerprints.update(r['fingerprints'])
  rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));assert len(rows)==100 and Counter(row['kesulitan']for row in rows)=={'mudah':30,'sedang':30,'sulit':40}
  for q,x,row in zip(a,origin,rows):
   assert {('source_number'if key=='number'else key):value for key,value in q['source'].items()}=={key:value for key,value in x.items()if key!='number'}
   if'existing'not in q:assert digest(ROOT/q['source']['authoring_file'])==q['source']['authoring_file_sha256']
   keys[row['kunci']]+=1
  md=(p/'SOAL-DAN-PEMBAHASAN.md').read_text();assert len(re.findall(r'^## \d+\.',md,re.M))==100;blocks+=100;new+=r['new'];shared+=r['reused']
  assert (p/'README.md').exists()and(p.parent/'README.md').exists()
  actual={p.name for p in (p/'gambar').glob('*')}if(p/'gambar').exists()else set();assert actual==set(v['sha256_images']),(p,'orphaned image')
  for name,h in v['sha256_images'].items():assert digest(p/'gambar'/name)==h;media+=1
for base in [BASE,ENR]:
 for p in base.rglob('*.md'):
  for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',p.read_text()):
   if re.match(r'^(?:https?://|mailto:|#)',target):continue
   path=unquote(target.split('#')[0].split(' "')[0]);resolved=(p.parent/path).resolve();assert resolved.exists()or resolved==BASE/'VERIFIKASI-BERKAS-SISA-19.json',(p,target);links+=1
for p in HERE.glob('*.py'):ast.parse(p.read_text(),filename=str(p))
php=[]
for f in ['scripts/import_reviewed_smp8_remaining_material.php','application/controllers/cli/Import_reviewed_smp8_remaining_material.php','scripts/smp8_remaining/snapshot.php']:
 r=subprocess.run(['php','-l',f],cwd=ROOT,text=True,capture_output=True);assert r.returncode==0,(f,r.stdout,r.stderr);php.append(f)
assert blocks==15200 and(new,shared)==(2717,12483)and len(allids)==len(fingerprints)==15200
active=[r for r in after if r['kelas']=='kelas-08-smp'and r['status']=='aktif'];assert len(active)==168 and len({r['mapel']for r in active})==21
report=dict(status='passed',question_blocks=blocks,new=new,shared=shared,changed_progress_rows=len(changed),cumulative_grade8_active_materials=168,cumulative_grade8_completed_subjects=21,local_links=links,answer_positions=dict(keys),image_manifest_entries=media,prior_importers_unchanged=True,prior_docs_preserved_as_prefix=True,csv_and_source_bindings_match=True,python_syntax_passed=True,php_lint_passed=php)
save(BASE/'VERIFIKASI-BERKAS-SISA-19.json',report);save(HERE/'FINAL-MANIFEST.json',report);print(json.dumps(report,ensure_ascii=False))
