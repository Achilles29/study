"""Final file checks; published content is read only."""
from core import *
from collections import Counter
import re,ast,subprocess

AUDIT=ROOT/'docs/kurikulum/kelas-09-smp/audit-tiga-mapel-20261201';MARK='smp-g9-social-20261201'
audit=json.loads((HERE/'AUDIT-FINAL.json').read_text());assert audit['status']=='complete'
markdown=[];manifest=[];source_hashes={};image_references=0
for r in SCOPE:
 s=r['mapel'];n=int(r['nomor_materi']);p=destination(s,n);receipt=json.loads((p/'import-receipt.json').read_text());review=json.loads((p/'review.json').read_text());auth=json.loads((p/'AUTHORING.json').read_text());origin=json.loads((p/'ASAL-BUTIR.json').read_text());items=read_draft(s,n)
 rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')))
 assert len(rows)==len(auth)==len(origin)==len(items)==100 and auth==items
 assert Counter(x['kesulitan']for x in rows)=={'mudah':30,'sedang':30,'sulit':40}
 assert Counter(x['kunci']for x in rows)==dict.fromkeys('ABCD',25)
 assert receipt['status']==review['import_status']=='published'and receipt['readback_exact_matches']==100
 assert review['semantic_review_completed']and review['sha256_csv']==receipt['sha256_csv']==digest(p/'impor.csv')==(p/'impor.csv.sha256').read_text().split()[0]
 ledger=json.loads((HERE/'EDITORIAL.json').read_text())[s][str(n)];assert ledger['source_sha256']==digest(draft_path(s,n))
 md=(p/'SOAL-DAN-PEMBAHASAN.md').read_text();assert len(re.findall(r'^## \d+\. ',md,re.M))==100
 assert re.findall(r'^\*\*Kunci: ([ABCD])\.\*\*',md,re.M)==[x['kunci']for x in rows]
 assert len(re.findall(r'^- \*\*[ABCD]\.\*\* ',md,re.M))==400
 names=set()
 for i,(q,o,row)in enumerate(zip(items,origin,rows),1):
  src=draft_path(s,n);h=digest(src);source_hashes[str(src.relative_to(ROOT))]=h
  assert o==dict(number=i,kind='original',source_file=str(src.relative_to(ROOT)),source_sha256=h,source_line=q['source_line'])
  assert row['soal']==q['prompt']and row['bahasan']==q['explanation']and row[row['kunci'].lower()]==q['answer']
  assert len({re.sub(r'\s+',' ',row[k]).strip().casefold()for k in'abcd'})==4
  body=row['soal'].rsplit('\n\n',1)[-1]if q.get('testlet')else row['soal'];assert body in md
  assert q['explanation']in md
  for name in filter(None,row['gambar'].split('|')):
   assert digest(p/'gambar'/name)==review['sha256_images'][name]
   assert '(gambar/'+name+')'in md;names.add(name);image_references+=1
 assert names==set(review['sha256_images'])
 assert names==({f.name for f in(p/'gambar').iterdir()if f.is_file()}if(p/'gambar').exists()else set())
 markdown.extend([p/'README.md',p/'SOAL-DAN-PEMBAHASAN.md'])
 manifest.append(dict(subject=s,material=n,folder=str(p.relative_to(ROOT)),sha256_csv=digest(p/'impor.csv'),sha256_markdown=digest(p/'SOAL-DAN-PEMBAHASAN.md'),sha256_receipt=digest(p/'import-receipt.json')))
assert len(manifest)==24 and len(source_hashes)==24 and image_references==20

# The correction preserves the initial publication, changes one CSVcell, and keeps IDs/key.
plan=json.loads((HERE/'COPYEDIT-PLAN.json').read_text());edit=json.loads((HERE/'COPYEDIT-RECEIPT.json').read_text())
oldp=ROOT/plan['original_folder'];newp=destination('bahasa-inggris',8)
oldrows=list(csv.DictReader((oldp/'impor.csv').open(encoding='utf-8-sig')));newrows=list(csv.DictReader((newp/'impor.csv').open(encoding='utf-8-sig')))
assert digest(oldp/'impor.csv')==plan['old_csv_sha256']==json.loads((oldp/'import-receipt.json').read_text())['sha256_csv']
assert[i+1 for i,(a,b)in enumerate(zip(oldrows,newrows))if a!=b]==[17]
assert[k for k in oldrows[16]if oldrows[16][k]!=newrows[16][k]]==[oldrows[16]['kunci'].lower()]
assert json.loads((oldp/'import-receipt.json').read_text())['question_ids']==json.loads((newp/'import-receipt.json').read_text())['question_ids']
assert edit['option_ids_and_key_preserved']and edit['new_version']==2
assert digest(HERE/'drafts/bahasa-inggris-08.txt')==json.loads((HERE/'EDITORIAL.json').read_text())['bahasa-inggris']['8']['original_draft_sha256']

def progress(p):return list(csv.DictReader(p.open(encoding='utf-8-sig')))
before=progress(BACK/'bank-soal-progres.csv');after=progress(ROOT/'docs/kurikulum/bank-soal-progres.csv');assert len(before)==len(after)
scope={r['folder']:r for r in SCOPE};statuses=folders=0
for a,b in zip(before,after):
 expected=a.copy()
 if a['folder']in scope:
  expected['status']='aktif';statuses+=1
  expected['folder']=str(destination(a['mapel'],int(a['nomor_materi'])).relative_to(ROOT));folders+=expected['folder']!=a['folder']
 assert b==expected,(a['folder'],'Unexpected progress change')
assert(statuses,folders)==(24,1)
active=[r for r in after if r['kelas']=='kelas-09-smp'and r['status']=='aktif'];assert len(active)==48 and len({r['mapel']for r in active})==6

# Check only new catalogue blocks; old history is retained without expanding this task.
for backup in BACK.glob('doc__*'):
 target=ROOT/backup.name[5:].replace('__','/');prior=backup.read_text();text=target.read_text()
 assert text.startswith(prior)or text.endswith(prior.rstrip()+'\n'),(target,'Prior catalogue not preserved')
 markdown.append(target)
assert(oldp/'README.md').read_text().endswith((BACK/'english08-original-README.md').read_text().rstrip()+'\n')
markdown.append(oldp/'README.md')
markdown.extend(AUDIT.glob('*.md'))
for s in SUBJECTS:markdown.append(destination(s,1).parent/'README.md')
markdown.append(HERE/'research/README.md');links=0
for p in set(markdown):
 text=p.read_text()
 if '<!-- '+MARK+' -->'in text:text=text.split('<!-- '+MARK+' -->',1)[1].split('<!-- /'+MARK+' -->',1)[0]
 for ref in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',text):
  if re.match(r'^(?:https?://|mailto:|#)',ref):continue
  ref=ref.split('#')[0]
  if not ref:continue
  target=p.parent/ref
  if target==AUDIT/'VERIFIKASI-BERKAS.json':continue
  assert target.exists(),(str(p.relative_to(ROOT)),ref);links+=1
research=json.loads((HERE/'RESEARCH.json').read_text())
for entry in research['downloaded_guides_private_archive']:
 assert digest(BACK/'research'/entry['name'])==entry['sha256']
assert not list((HERE/'research').glob('*.pdf'))
pyfiles=list(HERE.glob('*.py'))
for p in pyfiles:ast.parse(p.read_text(),filename=str(p))
phpfiles=[ROOT/'scripts/import_smp_g9_social_20261201.php',ROOT/'application/controllers/cli/Import_smp_g9_social_20261201.php',ROOT/'application/controllers/cli/Copyedit_smp_g9_social_20261201.php',HERE/'copyedit.php',HERE/'snapshot.php']
for p in phpfiles:
 run=subprocess.run(['php','-l',str(p)],text=True,capture_output=True);assert run.returncode==0,(p,run.stdout)
guards=[(['php','scripts/import_smp_g9_social_20261201.php','kelas-09-smp','ips',destination('ips',1).name,'apply'],'Published material is frozen'),(['php','scripts/import_smp_g9_social_20261201.php','kelas-09-smp','bahasa-inggris',oldp.name,'apply'],'Published material is frozen'),(['php',str(HERE/'copyedit.php')],'Completed copyedit is frozen'),(['python',str(HERE/'build.py'),'ips','1'],'Published material is frozen'),(['python',str(HERE/'curate.py'),'ips','1'],'Published material is frozen')]
guard_results=[]
for command,message in guards:
 run=subprocess.run(command,cwd=ROOT,text=True,capture_output=True);assert run.returncode!=0 and message in run.stdout+run.stderr,(command,'Freeze guard failed')
 guard_results.append(dict(command=command[0],guard=message,status='passed'))
result=dict(status='passed',date='2026-12-01',active_packets=24,questions=2400,difficulty={'mudah':720,'sedang':720,'sulit':960},answer_key_distribution=dict.fromkeys('ABCD',600),source_files_sha256=source_hashes,local_links_checked=links,initial_publication_history_preserved=True,copyedit_changed_csv_cells=1,copyedit_option_ids_and_key_preserved=True,progress_status_changes=24,progress_folder_changes=1,unrelated_progress_rows_preserved=True,grade9_active_materials=48,grade9_active_subjects=6,python_ast_files=len(pyfiles),php_lint_files=len(phpfiles),freeze_guards=guard_results,materials=manifest,limits=['HTTP sources were recorded with reading scope; the link check here verifies local file targets.','No complete browser UI test was performed.'])
save(AUDIT/'VERIFIKASI-BERKAS.json',result);save(HERE/'FINAL-MANIFEST.json',result)
print(json.dumps({k:v for k,v in result.items()if k not in['materials','source_files_sha256']},ensure_ascii=False))
