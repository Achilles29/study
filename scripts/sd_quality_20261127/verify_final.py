from pathlib import Path
from urllib.parse import unquote
from collections import Counter
import csv,json,re,hashlib,subprocess
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1];B=Path('/root/backups/sd-quality-20261127');OUT=ROOT/'docs/kurikulum/audit-mutu-sd/2026-11-27';P=json.loads((HERE/'REVISION-PLAN.json').read_text());A=json.loads((B/'after.json').read_text());D=json.loads((B/'before.json').read_text());after={int(q['id']):q for q in A['questions']};before={int(q['id']):q for q in D['questions']};J=json.loads((HERE/'APPLY-RECEIPT.json').read_text());R=json.loads((HERE/'RECONCILED.json').read_text());T=json.loads((HERE/'AFTER-TRIAGE.json').read_text());E={e['id']:e for e in P['entries']}
assert len(E)==len(J['entries'])==179 and J['proposal_sha256']==hashlib.sha256((HERE/'REVISION-PLAN.json').read_bytes()).hexdigest()
assert len(before)==len(after)==52401 and before.keys()==after.keys()
for ident,q in before.items():
 new=after[ident]
 if ident not in E:assert q==new,(ident,'Unrelated question changed');continue
 e=E[ident];assert new['status']==e['new_status']and new['prompt']==e['new_prompt']and new['explanation']==e['new_explanation']and int(new['content_version'])==int(q['content_version'])+1
 assert new['scopes']==q['scopes']and new['image_json']==q['image_json']and new['question_difficulty']==q['question_difficulty']and new['rights_status']==q['rights_status']and new['source_note']==q['source_note']
 for i,(a,b)in enumerate(zip(q['options'],new['options'])):
  assert {k:v for k,v in a.items()if k!='option_text'}=={k:v for k,v in b.items()if k!='option_text'}
  assert b['option_text']==e['new_options'][i]
 if e.get('quarantine_only'):assert new['prompt']==q['prompt']and new['explanation']==q['explanation']and new['options']==q['options']and new['fingerprint']==q['fingerprint']
old_drafts=[q for q in before.values()if q['status']=='draft'];assert len(old_drafts)==167 and all(after[int(q['id'])]==q for q in old_drafts)
assert sum(q['status']=='published'for q in before.values())==51683 and sum(q['status']=='published'for q in after.values())==51538
assert sum(e['new_status']=='published'for e in E.values())==34 and sum(e['new_status']=='draft'for e in E.values())==145
assert A['reports']==D['reports']and not T['flags']and not T['conflicting_key_groups']and not T['image_integrity_errors']and T['automatic_arithmetic_checks']==290
# No previously reported question was overwritten, and all old reports remain resolved/as before.
assert before[6936]==after[6936]
for g in json.loads((HERE/'DUPLICATE-DECISIONS.json').read_text()):
 active=[int(i)for i in g['ids']if after[int(i)]['status']=='published'];assert len(active)<=1
 if g['keeper']:assert active==[g['keeper']]
for ident in P['legacy_level_ids_reviewed']:assert after[ident]['status']=='draft'
assert all(q['status']=='published'for q in after.values()if any(s['grade']=='sd_6'for s in q['scopes']))
# Recheck all400source rows and revision manifests against the after-snapshot.
def canonical(t,names):return re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'[GAMBAR:'+str(int(m[1])if m[1].strip().isdigit()else names.index(m[1].strip())+1)+']',t)
source_rows=0
for m in R['source_packages']:
 folder=ROOT/m['folder'];rows=list(csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')));sha=hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest();assert sha==m['current_csv_sha256']and len(rows)==100
 assert(folder/'impor.csv.sha256').read_text()==sha+'  impor.csv\n'
 for name,key in [('import-receipt.json','sha256_csv'),('review.json','sha256_csv'),('KURASI.json','csv_sha256'),('audit.json','sha256_csv')]:
  p=folder/name
  if p.exists():
   d=json.loads(p.read_text())
   if key in d:assert d[key]==sha,(folder,name)
 record=json.loads((folder/'REVISION-QUALITY-20261127.json').read_text());assert record['current_csv_sha256']==sha and record['question_ids']==m['ids']
 md=(folder/'SOAL-DAN-PEMBAHASAN.md').read_text();assert len(re.findall(r'^## \d+\.',md,re.M))==100
 lower=folder/'soal-dan-pembahasan.md'
 if lower.exists():assert lower.read_bytes()==(folder/'SOAL-DAN-PEMBAHASAN.md').read_bytes()
 for row,ident in zip(rows,m['ids']):
  q=after[ident];names=row['gambar'].split('|')if row['gambar']else[]
  assert q['prompt']==canonical(row['soal'].strip(),names)and q['explanation']==row['bahasan'].strip()and q['status']=='published'
  for c,o in zip('abcd',q['options']):assert o['option_text']==canonical(row[c].strip(),names)and bool(int(o['is_correct']))==(c.upper()==row['kunci'])
  source_rows+=1
# Check every exported active/draft review row, identities, version and copied media.
audit=json.loads((OUT/'HASIL-AUDIT.json').read_text());exported=0
for m in audit['exports']:
 f=OUT/m['folder'];meta=json.loads((f/m['csv'].replace('.csv','.json')).read_text());assert(f/meta['native_receipt']).resolve()==(OUT/'BUKTI-REVISI.json').resolve()
 rows=list(csv.DictReader((f/m['csv']).open(encoding='utf-8-sig')));assert hashlib.sha256((f/m['csv']).read_bytes()).hexdigest()==m['csv_sha256']and len(rows)==m['questions']
 for row,ident,version in zip(rows,m['question_ids'],m['versions']):
  q=after[ident];names=row['gambar'].split('|')if row['gambar']else[];assert q['status']==m['status']and int(q['content_version'])==version and q['prompt']==canonical(row['soal'],names)and q['explanation']==row['bahasan']
  for c,o in zip('abcd',q['options']):assert o['option_text']==canonical(row[c],names)and bool(int(o['is_correct']))==(c.upper()==row['kunci'])
  im=json.loads(q['image_json'])if q['image_json']else None;bundle=[im]+im.get('additional_images',[])if im else[];assert len(names)==len(bundle)
  for name,item in zip(names,bundle):assert hashlib.sha256((f/'gambar'/name).read_bytes()).hexdigest()==item['sha256']
  exported+=1
assert source_rows==400 and exported==179
# Catalog and curriculum status updates are additive only; previous stage reports unchanged.
assert(ROOT/'docs/kurikulum/bank-soal-progres.csv').read_bytes()==(B/'catalogs/bank-soal-progres.csv').read_bytes()
marker='sd-quality-20261127';catalogs=[ROOT/'docs/kurikulum/bank-soal-progres.md',*[ROOT/f'docs/kurikulum/kelas-0{g}-sd/bank-soal/README.md'for g in[1,2,5,6]]]
for p in catalogs:
 original=B/'catalogs'/('bank-soal-progres.md'if p.name=='bank-soal-progres.md'else p.parents[1].name+'-README.md');t=re.sub(r'<!-- '+marker+r' -->.*?<!-- /'+marker+r' -->','',p.read_text(),flags=re.S);assert t.rstrip()==original.read_text().rstrip()
# Validate links in audit, affected material README/readable files and bounded catalogs.
files=[*OUT.rglob('*.md'),*catalogs,*[ROOT/m['folder']/'README.md'for m in R['source_packages']],*[ROOT/m['folder']/'SOAL-DAN-PEMBAHASAN.md'for m in R['source_packages']]];links=0
for p in files:
 for target in re.findall(r'!?\[[^\]\n]*\]\(([^)\n]+)\)',p.read_text()):
  if re.match(r'^(https?://|#)',target):continue
  dest=(p.parent/unquote(target.split('#',1)[0].strip('<>'))).resolve()
  if dest==(OUT/'VERIFIKASI.json').resolve():continue
  assert dest.exists(),(p,target);links+=1
for p in HERE.glob('*.py'):compile(p.read_text(),str(p),'exec')
for p in [HERE/'apply.php',HERE/'snapshot.php',ROOT/'application/controllers/cli/Revise_sd_quality_20261127.php']:
 subprocess.run(['php','-l',str(p)],capture_output=True,text=True,check=True)
report={'status':'passed','date':'2026-11-27','native_revisions_exact':179,'active_questions_corrected':34,'questions_quarantined_as_draft':145,'source_package_rows_exact':400,'review_export_rows_exact':179,'all_original_ids_option_ids_key_positions_scopes_media_retained':True,'unrelated_questions_preserved':52222,'original_drafts_unchanged':167,'report_history_unchanged':True,'original_reported_question_preserved':6936,'curriculum_progress_csv_unchanged':True,'catalog_edits_additive':True,'current_global_structural_flags':0,'current_exact_arithmetic_checks':290,'current_image_files_integrity_checked':1193,'duplicate_groups_resolved':90,'local_links_checked':links,'python_and_php_syntax_valid':True,'interface_tested':False,'errors':[]}
(OUT/'VERIFIKASI.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps(report,ensure_ascii=False))
