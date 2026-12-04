"""Validate only English stage-two artifacts and its eight permitted progress edits."""
from pathlib import Path
from urllib.parse import unquote
import csv,json,hashlib,re,py_compile
from build_english import ROOT,HERE,destination
BASE=ROOT/'docs/kurikulum/kelas-05-sd/bank-soal';ENGLISH=BASE/'bahasa-inggris'
BACKUP=Path('/root/backups/sd5-stage2-20261120')
for n in range(1,9):
 folder=destination('bahasa-inggris',n)
 rows=list(csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
 digest=hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest()
 for name,key in [('review.json','sha256_csv'),('import-receipt.json','sha256_csv'),('KURASI.json','csv_sha256')]:
  assert json.loads((folder/name).read_text())[key]==digest
 md=(folder/'SOAL-DAN-PEMBAHASAN.md').read_text()
 assert len(re.findall(r'^## \d+\. ',md,re.M))==100
 for row in rows:
  assert f"**Kunci: {row['kunci']}.** {row['bahasan']}"in md
paths=list(ENGLISH.rglob('*.md'))+[BASE/'README.md',BASE/'TAHAP-2.md']
links=0
for path in paths:
 for target in re.findall(r'!?\[[^\]\n]*\]\(([^)\n]+)\)',path.read_text()):
  if re.match(r'^(https?://|#)',target):continue
  resolved=unquote(target.split('#',1)[0].strip('<>'))
  if target=='VERIFIKASI-TAHAP-2.json':continue
  assert(path.parent/resolved).exists(),(path,target)
  links+=1
reader=lambda path:list(csv.DictReader(path.open(encoding='utf-8-sig')))
old=reader(BACKUP/'progres.csv');new=reader(ROOT/'docs/kurikulum/bank-soal-progres.csv')
assert len(old)==len(new)
diff=[(a,b)for a,b in zip(old,new)if a!=b]
assert len(diff)==8
for a,b in diff:
 assert b['kelas']=='kelas-05-sd'and b['mapel']=='bahasa-inggris'and b['jalur']=='inti'
 assert dict(a,status='aktif')==b
doc=(ROOT/'docs/kurikulum/bank-soal-progres.md').read_text()
assert re.sub(r'<!-- sd5-stage2-english-20261120 -->.*?<!-- /sd5-stage2-english-20261120 -->','',doc,flags=re.S).rstrip()==(BACKUP/'progres.md').read_text().rstrip()
for path in HERE.glob('*.py'):py_compile.compile(str(path),doraise=True)
report={'date':'2026-11-20','status':'passed','materials':8,'questions':800,'review_receipt_csv_hashes_match':8,
 'readable_key_and_explanation_matches':800,'local_markdown_links_valid':links,'only_authorized_progress_rows_changed':8,
 'prior_progress_document_preserved':True,'python_syntax_files':len(list(HERE.glob('*.py'))),'errors':[],
 'limits':['Integritas berkas tidak menggantikan peninjauan semantik atau uji seluruh antarmuka aplikasi.']}
(BASE/'VERIFIKASI-TAHAP-2.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False))
