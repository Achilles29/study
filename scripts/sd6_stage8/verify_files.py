"""Final file checks: frozen source bindings, readable export, receipts, scoped progress and links."""
from pathlib import Path
from urllib.parse import unquote
import json,csv,re,hashlib,subprocess
from build import *
BASE=ROOT/'docs/kurikulum/pengayaan-sd/kelas-06-sd/bank-soal';CORE=ROOT/'docs/kurikulum/kelas-06-sd/bank-soal';OUTPUT=BASE/'VERIFIKASI-TAHAP-8.json'
materials=[];blocks=0;new=shared=0
for s in SUBJECTS:
 for n in range(1,9):
  folder=destination(s,n);rows=list(csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')));digest=hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest()
  assert(folder/'impor.csv.sha256').read_text()==digest+'  impor.csv\n'
  for name,key in [('review.json','sha256_csv'),('import-receipt.json','sha256_csv'),('KURASI.json','csv_sha256')]:assert json.loads((folder/name).read_text())[key]==digest
  receipt=json.loads((folder/'import-receipt.json').read_text());review=json.loads((folder/'review.json').read_text())
  assert review['import_status']=='published'and review['readback_exact_matches']==100 and receipt['readback_exact_matches']==100
  assert review['subject_alignment_verified']and review['semantic_review_completed']and review['natural_language_review_completed']
  new+=receipt['new'];shared+=receipt['reused'];md=(folder/'SOAL-DAN-PEMBAHASAN.md').read_text()
  assert len(re.findall(r'^## \d+\. ',md,re.M))==100 and len(re.findall(r'^\*\*Kunci: [ABCD]\.\*\* ',md,re.M))==100
  def media(text):return re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'\n\n![Ilustrasi soal](gambar/'+m[1].strip()+')\n\n',text)
  for i,row in enumerate(rows,1):
   block='\n'.join([f"## {i}. {row['kesulitan'].capitalize()}",'',media(row['soal']),'']+[f'{c.upper()}. {media(row[c])}'for c in'abcd']+['',f"**Kunci: {row['kunci']}.** {row['bahasan']}",''])
   assert block in md,(s,n,i,'Readable export changed');blocks+=1
  materials.append({'subject':s,'number':n,'csv_sha256':digest,'status':'passed'})
assert(new,shared,blocks)==(500,300,800)
def csvrows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig')))
before=csvrows(BACKUP/'progres.csv');after=csvrows(ROOT/'docs/kurikulum/bank-soal-progres.csv');assert len(before)==len(after)
changes=[(a,b)for a,b in zip(before,after)if a!=b];assert len(changes)==8
for a,b in changes:
 assert b['kelas']=='kelas-06-sd'and b['jalur']=='pengayaan-sd'and b['mapel']in SUBJECTS and dict(a,status='aktif')==b
assert sum(r['kelas']=='kelas-06-sd'and r['status']=='aktif'for r in after)==112
progress=(ROOT/'docs/kurikulum/bank-soal-progres.md').read_text();marker='sd6-stage8-social-20261127'
assert re.sub(r'<!-- '+marker+r' -->.*?<!-- /'+marker+r' -->','',progress,flags=re.S).rstrip()==(BACKUP/'progres.md').read_text().rstrip()
links=0
for p in [*BASE.rglob('*.md'),*CORE.rglob('*.md')]:
 for target in re.findall(r'!?\[[^\]\n]*\]\(([^)\n]+)\)',p.read_text()):
  if re.match(r'^(https?://|#)',target):continue
  dest=p.parent/unquote(target.split('#',1)[0].strip('<>'))
  if dest.resolve()==OUTPUT.resolve():continue
  assert dest.exists(),(p,target);links+=1
# No application change needed; existing native importer and snapshot syntax must remain valid.
for target in ['scripts/import_reviewed_sd_material.php','application/controllers/cli/Import_reviewed_sd_material.php']:
 subprocess.run(['php','-l',str(ROOT/target)],capture_output=True,text=True,check=True)
# Earlier stage reports are frozen; root catalog records this added stage.
for name in [f'{prefix}-TAHAP-{n}.json'for n in (1,2,3,4)for prefix in ('AUDIT','VERIFIKASI')]+[f'TAHAP-{n}.md'for n in (1,2,3,4)]:
 assert(CORE/name).read_bytes()==(BACKUP/name).read_bytes(),(name,'Prior report modified')
for p in HERE.glob('*.py'):compile(p.read_text(),str(p),'exec')
subprocess.run(['php','-l',str(HERE/'snapshot.php')],capture_output=True,text=True,check=True)
preflight=json.loads((BASE/'PREFLIGHT-TAHAP-8.json').read_text());assert len(preflight['checks'])==8
assert sum(c['expected_new']for c in preflight['checks'])==500 and sum(c['expected_reused']for c in preflight['checks'])==300
for m,c in zip(materials,preflight['checks']):assert m['csv_sha256']==c['sha256_csv']
audit=json.loads((BASE/'AUDIT-TAHAP-8.json').read_text());assert audit['status']=='complete'and audit['exact_database_content_matches']==800 and audit['media']['question_image_references']==16
for name,backup in [('scripts/import_reviewed_sd_material.php','import-wrapper.php'),('application/controllers/cli/Import_reviewed_sd_material.php','import-controller.php')]:
 assert(ROOT/name).read_bytes()==(BACKUP/backup).read_bytes(),(name,'Importer changed')
for name in [f'TAHAP-{n}.md'for n in (5,6,7)]+[f'{prefix}-TAHAP-{n}.json'for n in (5,6,7)for prefix in ('AUDIT','VERIFIKASI')]:
 assert(BASE/name).read_bytes()==(BACKUP/name).read_bytes(),(name,'Previous enrichment report changed')
assert json.loads((BASE/'VERIFIKASI-ISI-TAHAP-8.json').read_text())==json.loads((HERE/'CONTENT-REVIEW.json').read_text())
assert json.loads((BASE/'RESEARCH-NOTES-TAHAP-8.json').read_text())==json.loads((HERE/'RESEARCH-NOTES.json').read_text())
# Remaining grade6 enrichment stays pending; next stage is social science.
pending=[r for r in after if r['kelas']=='kelas-06-sd'and r['jalur']=='pengayaan-sd'and r['status']=='belum_dibuat']
assert len(pending)==8 and len(set(r['mapel']for r in pending))==1
report={'status':'passed','date':'2026-11-27','materials':8,'questions':800,'new':500,'shared':300,'csv_review_curation_receipt_hashes_match':8,'readable_blocks_match':blocks,'local_markdown_links_valid':links,'only_authorized_progress_rows_changed':8,'prior_progress_document_preserved':True,'php_importer_and_snapshot_syntax_valid':True,'prior_stage_reports_preserved':True,'native_preflight_checks':8,'native_readback_exact_matches':800,'importer_files_unchanged_from_baseline':True,'remaining_enrichment_materials':8,'python_syntax_files':len(list(HERE.glob('*.py'))),'errors':[],'materials_verified':materials,'limits':['File integrity and readback support curation; they are not an exhaustive interface or real-user calibration test.']}
OUTPUT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items()if k!='materials_verified'},ensure_ascii=False))
