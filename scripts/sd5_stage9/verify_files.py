"""Check KKA package integrity, readable exports, links, and scoped progress edits."""
from pathlib import Path
from urllib.parse import unquote
import csv,json,hashlib,re,py_compile
from build_digital import ROOT,HERE,BACKUP,SUBJECT,destination
BASE=ROOT/'docs/kurikulum/pengayaan-sd/kelas-05-sd/bank-soal';SUB=BASE/SUBJECT
output=BASE/'VERIFIKASI-TAHAP-9.json'
def read_csv(path):return list(csv.DictReader(path.open(encoding='utf-8-sig')))
for n in range(1,9):
 folder=destination(SUBJECT,n);rows=read_csv(folder/'impor.csv')
 digest=hashlib.sha256((folder/'impor.csv').read_bytes()).hexdigest()
 assert (folder/'impor.csv.sha256').read_text()==digest+'  impor.csv\n'
 for filename,key in [('review.json','sha256_csv'),('import-receipt.json','sha256_csv'),('KURASI.json','csv_sha256')]:
  assert json.loads((folder/filename).read_text())[key]==digest
 md=(folder/'SOAL-DAN-PEMBAHASAN.md').read_text()
 assert len(re.findall(r'^## \d+\. ',md,re.M))==100
 assert len(re.findall(r'^\*\*Kunci: [ABCD]\.\*\* ',md,re.M))==100
 def media(text):
  return re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'\n\n![Ilustrasi soal](gambar/'+m[1].strip()+')\n\n',text)
 for number,row in enumerate(rows,1):
  block='\n'.join([f"## {number}. {row['kesulitan'].capitalize()}",'',media(row['soal']),'']+
   [f'{letter.upper()}. {media(row[letter])}'for letter in'abcd']+['',f"**Kunci: {row['kunci']}.** {row['bahasan']}",''])
  assert block in md,(n,number,'Readable export differs')
before=read_csv(BACKUP/'progres.csv');after=read_csv(ROOT/'docs/kurikulum/bank-soal-progres.csv')
assert len(before)==len(after)
changes=[(a,b)for a,b in zip(before,after)if a!=b];assert len(changes)==8
for a,b in changes:
 assert b['jalur']=='pengayaan-sd'and b['kelas']=='kelas-05-sd'and b['mapel']==SUBJECT
 assert dict(a,status='aktif')==b
doc=(ROOT/'docs/kurikulum/bank-soal-progres.md').read_text()
assert re.sub(r'<!-- sd5-stage9-digital-20261122 -->.*?<!-- /sd5-stage9-digital-20261122 -->','',doc,flags=re.S).rstrip()==(BACKUP/'progres.md').read_text().rstrip()
links=0
for path in list(SUB.rglob('*.md'))+[BASE/'README.md',BASE/'TAHAP-9.md',ROOT/'docs/kurikulum/PEDOMAN-MUTU-BANK-SOAL.md',ROOT/'docs/kurikulum/kelas-05-sd/bank-soal/README.md']:
 for target in re.findall(r'!?\[[^\]\n]*\]\(([^)\n]+)\)',path.read_text()):
  if re.match(r'^(https?://|#)',target):continue
  resolved=path.parent/unquote(target.split('#',1)[0].strip('<>'))
  if resolved.resolve()==output.resolve():continue
  assert resolved.exists(),(path,target)
  links+=1
source=(ROOT/'application/controllers/cli/Import_reviewed_sd_material.php').read_text()
previous=(BACKUP/'importer-before.php').read_text()
assert source==previous.replace('pengayaan-sd-kelas-04-sd)\\z/','pengayaan-sd-kelas-0[45]-sd)\\z/').replace("$grade === 'pengayaan-sd-kelas-04-sd' ?", "strpos($grade, 'pengayaan-sd-') === 0 ?").replace('core or grade 4 enrichment packages','core or grade 4/5 enrichment packages')
wrapper=(ROOT/'scripts/import_reviewed_sd_material.php').read_text()
assert wrapper==(BACKUP/'wrapper-before.php').read_text().replace('pengayaan-sd-kelas-04-sd)\\z/','pengayaan-sd-kelas-0[45]-sd)\\z/')
for path in HERE.glob('*.py'):py_compile.compile(str(path),doraise=True)
audit=json.loads((BASE/'AUDIT-TAHAP-9.json').read_text())
assert audit['status']=='complete'and audit['exact_database_content_matches']==800
guide=Path('/tmp/sd5-kka-guide2025.pdf')
report={'date':'2026-11-22','status':'passed','materials':8,'questions':800,
 'csv_review_receipt_and_curation_hashes_match':8,'readable_question_blocks_match':800,
 'local_markdown_links_valid':links+1,'only_authorized_progress_rows_changed':8,'prior_progress_document_preserved':True,
 'only_grade5_enrichment_import_support_added':True,'python_syntax_files':len(list(HERE.glob('*.py'))),
 'research_guide_sha256':hashlib.sha256(guide.read_bytes()).hexdigest(),
 'errors':[],'limits':['Integritas berkas dan kecocokan bank tidak menggantikan peninjauan semantik atau uji semua antarmuka aplikasi.']}
output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
assert output.exists()
print(json.dumps(report,ensure_ascii=False))
