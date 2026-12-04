"""Read-only publication checks; never reruns question authors or imports."""
from core import *
from collections import Counter
import ast,re,subprocess

AUDIT=ROOT/'docs/kurikulum/kelas-08-smp/audit-mutu-20261201'
report=json.loads((HERE/'AUDIT-FINAL.json').read_text())
assert report['status']=='complete'
manifest=[];authors={};markdown=[];new=reused=replacements=0;image_refs=0
for e in report['materials']:
 p=ROOT/e['folder'];r=json.loads((p/'review.json').read_text());receipt=json.loads((p/'import-receipt.json').read_text())
 rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')))
 a=json.loads((p/'AUTHORING.json').read_text());origins=json.loads((p/'ASAL-BUTIR.json').read_text())
 assert len(rows)==len(a)==len(origins)==len(receipt['question_ids'])==100
 assert Counter(x['kesulitan']for x in rows)=={'mudah':30,'sedang':30,'sulit':40}
 assert r['import_status']==receipt['status']=='published' and r['semantic_review_completed']
 assert receipt['readback_exact_matches']==100
 sha=digest(p/'impor.csv');assert sha==r['sha256_csv']==receipt['sha256_csv']==(p/'impor.csv.sha256').read_text().split()[0]
 assert dict(receipt['sha256_images'])==r['sha256_images']
 text=(p/'SOAL-DAN-PEMBAHASAN.md').read_text();assert len(re.findall(r'^## \d+\. ',text,re.M))==100
 assert len(re.findall(r'^\*\*Kunci: [ABCD]\.\*\*',text,re.M))==100
 names=set()
 for i,(x,o,row) in enumerate(zip(a,origins,rows),1):
  assert o=={'number':i,**{('source_number'if k=='number'else k):v for k,v in x['source'].items()}}
  if 'existing' not in x:
   f=ROOT/x['source']['authoring_file'];h=digest(f);assert h==x['source']['authoring_file_sha256'];authors[str(f.relative_to(ROOT))]=h
  for name in filter(None,row['gambar'].split('|')):
   assert digest(p/'gambar'/name)==r['sha256_images'][name]
   assert '(gambar/'+name+')'in text
   names.add(name);image_refs+=1
 assert names==set(r['sha256_images'])
 assert names==({f.name for f in(p/'gambar').iterdir()if f.is_file()}if(p/'gambar').exists()else set())
 assert sum('existing'not in x for x in a)==e['new']==r['new_items']==receipt['new']
 assert e['reused']==r['shared_items']==receipt['reused']
 new+=e['new'];reused+=e['reused']
 if e['grade']==8:
  changes=json.loads((p/'PENGGANTIAN-ID.json').read_text())['entries'];assert len(changes)==e['new'];replacements+=len(changes)
  original=parent(8,e['subject'],e['material']);oldreceipt=json.loads((original/'import-receipt.json').read_text())
  assert digest(original/'impor.csv')==oldreceipt['sha256_csv']
  prior=(BACK/f"material-readme__{e['subject']}__{e['material']}.md").read_text()
  assert (original/'README.md').read_text().endswith(prior.rstrip()+'\n')
 markdown.extend([p/'README.md',p/'SOAL-DAN-PEMBAHASAN.md'])
 manifest.append(dict(folder=e['folder'],csv_sha256=sha,question_markdown_sha256=digest(p/'SOAL-DAN-PEMBAHASAN.md'),receipt_sha256=digest(p/'import-receipt.json')))
assert len(manifest)==48 and(new,reused,replacements,image_refs)==(2822,1978,770,26)
assert len(authors)==6

def progress(path):
 return list(csv.DictReader(path.open(encoding='utf-8-sig')))
before=progress(BACK/'docs__kurikulum__bank-soal-progres.csv');after=progress(ROOT/'docs/kurikulum/bank-soal-progres.csv')
assert len(before)==len(after)
folders8={r['folder']for r in S8};folders9={r['folder']for r in S9};c8=c9=0
for old,actual in zip(before,after):
 expected=old.copy()
 if old['folder']in folders8:expected['folder']+='/revisi-20261201';c8+=1
 elif old['folder']in folders9:expected['status']='aktif';c9+=1
 assert actual==expected,(old['folder'],'Unexpected progress edit')
assert(c8,c9)==(24,24)
for grade,count in [('kelas-08-smp',168),('kelas-09-smp',24)]:
 active=[r for r in after if r['kelas']==grade and r['status']=='aktif'];assert len(active)==count

for backup in BACK.glob('doc__*'):
 target=ROOT/backup.name[len('doc__'):].replace('__','/');assert target.read_bytes().startswith(backup.read_bytes().rstrip())
 markdown.append(target)
markdown.extend(AUDIT.glob('*.md'))
markdown.extend([ROOT/'docs/kurikulum/kelas-09-smp/bank-soal/README.md'])
for grade in[8,9]:
 markdown.extend(parent(grade,s,1).parent/'README.md'for s in SUBJECTS)
linkcount=0
for p in set(markdown):
 text=p.read_text()
 # Historical catalogue sections predate this work; verify only our appended section.
 if '<!-- smp-quality-g9-20261201 -->'in text:text=text.split('<!-- smp-quality-g9-20261201 -->')[-1]
 for ref in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',text):
  if re.match(r'^(?:https?://|mailto:|#)',ref):continue
  ref=ref.split('#')[0]
  if not ref:continue
  target=p.parent/ref
  if target==AUDIT/'VERIFIKASI-BERKAS.json':continue
  assert target.exists(),(str(p.relative_to(ROOT)),ref)
  linkcount+=1
pyfiles=list(HERE.glob('*.py'))
for p in pyfiles:ast.parse(p.read_text(),filename=str(p))
phpfiles=[ROOT/'scripts/import_smp_quality_g9_20261201.php',ROOT/'application/controllers/cli/Import_smp_quality_g9_20261201.php',ROOT/'application/controllers/cli/Revise_smp_quality_20261201.php',HERE/'retire.php',HERE/'snapshot.php']
for p in phpfiles:
 run=subprocess.run(['php','-l',str(p)],text=True,capture_output=True);assert run.returncode==0,(p,run.stdout)

# These commands must reject before any mutation, proving published packages stay frozen.
freezes=[(['php','scripts/import_smp_quality_g9_20261201.php','kelas-09-smp','matematika',parent(9,'matematika',1).name,'apply'],'Published material is frozen'),(['php',str(HERE/'retire.php'),'apply'],'Completed revision is frozen')]
freezechecks=[]
for command,message in freezes:
 run=subprocess.run(command,cwd=ROOT,text=True,capture_output=True)
 assert run.returncode!=0 and message in run.stdout+run.stderr
 freezechecks.append(dict(guard=message,status='passed'))
result=dict(status='passed',date='2026-12-01',packages=48,questions=4800,new_questions=2822,reused_questions=1978,replacement_slots=770,images_references=26,source_author_files=authors,progress_folder_changes=24,progress_status_changes=24,unrelated_progress_rows_preserved=True,original_published_csv_preserved=24,links_checked=linkcount,python_ast_files=len(pyfiles),php_lint_files=len(phpfiles),freeze_guards=freezechecks,materials=manifest)
save(AUDIT/'VERIFIKASI-BERKAS.json',result);save(HERE/'FINAL-MANIFEST.json',result)
print(json.dumps({k:v for k,v in result.items()if k not in['materials','source_author_files']},ensure_ascii=False))
