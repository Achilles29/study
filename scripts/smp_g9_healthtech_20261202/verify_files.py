from core import *
import re,ast,subprocess
report=json.loads((HERE/'CHECKPOINT-600.json').read_text());checked=0
files=[]
for r in report['published']:
 p=ROOT/r['folder'];files+=list(p.glob('*.md'))
 receipt=json.loads((p/'import-receipt.json').read_text());review=json.loads((p/'review.json').read_text())
 assert digest(p/'impor.csv')==receipt['sha256_csv']==review['sha256_csv']
 assert (p/'impor.csv.sha256').read_text().split()[0]==digest(p/'impor.csv')
 text=(p/'SOAL-DAN-PEMBAHASAN.md').read_text();assert len(re.findall(r'^## \d+\. ',text,re.M))==100
 assert len(re.findall(r'\*\*Kunci: [ABCD]\.\*\*',text))==100
 assert len(re.findall(r'^- \*\*[ABCD]\.\*\*',text,re.M))==400
 for name,sha in review['sha256_images'].items():assert digest(p/'gambar'/name)==sha
 if(r['subject'],r['material'])in [('pjok',1)]:assert '**Bacaan 1**'in text
for s in SUBJECTS:files.append(ROOT/'docs/kurikulum/kelas-09-smp/bank-soal'/s/'README.md')
files += [ROOT/'docs/kurikulum/kelas-09-smp/audit-pjok-informatika-koding-20261202/README.md',HERE/'WORK.md']
for p in files:
 for target in re.findall(r'!?\[[^\]]*\]\(([^\n)]+)\)',p.read_text()):
  if re.match(r'https?://|#',target):continue
  target=target.split('#',1)[0].strip('<>');assert(p.parent/target).exists(),(p,target);checked+=1
# Check only current banners, without claiming old history links were audited.
for p in [ROOT/'docs/kurikulum/kelas-09-smp/bank-soal/README.md',ROOT/'docs/kurikulum/bank-soal-progres.md']:
 text=p.read_text().split('<!-- /smp-g9-healthtech-20261202 -->',1)[0]
 for target in re.findall(r'!?\[[^\]]*\]\(([^\n)]+)\)',text):
  if re.match(r'https?://|#',target):continue
  assert(p.parent/target.split('#',1)[0]).exists(),(p,target);checked+=1
 assert '18 materi'in text and '5.400'in text
for p in HERE.glob('*.py'):ast.parse(p.read_text(),filename=str(p))
for p in [HERE/'snapshot.php',ROOT/'scripts/import_smp_g9_healthtech_20261202.php',ROOT/'application/controllers/cli/Import_smp_g9_healthtech_20261202.php']:
 run=subprocess.run(['php','-l',str(p)],text=True,capture_output=True);assert run.returncode==0
published=sum(1 for r in SCOPE if(destination(r['mapel'],int(r['nomor_materi']))/'import-receipt.json').exists())
assert published==6 and not(HERE/'COMPLETION.json').exists()
record=dict(status='passed',local_links_checked=checked,review_question_headings=600,answer_keys=600,options=2400,python_ast_files=len(list(HERE.glob('*.py'))),php_lint_files=3,complete_task=False,remaining_materials=18)
save(HERE/'FILES-CHECK-600.json',record)
print(json.dumps(record,ensure_ascii=False))
