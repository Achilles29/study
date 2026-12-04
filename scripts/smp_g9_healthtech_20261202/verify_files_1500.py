from core import *
import re,ast,subprocess
report=json.loads((HERE/'CHECKPOINT-1500.json').read_text());checked=0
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
files += [ROOT/'docs/kurikulum/kelas-09-smp/audit-pjok-informatika-koding-20261202/README.md',ROOT/'docs/kurikulum/kelas-09-smp/audit-pjok-informatika-koding-20261202/tahap-03/README.md',ROOT/'docs/kurikulum/kelas-09-smp/audit-pjok-informatika-koding-20261202/tahap-04/README.md',ROOT/'docs/kurikulum/kelas-09-smp/audit-pjok-informatika-koding-20261202/tahap-05/README.md',HERE/'WORK.md']
for p in files:
 for target in re.findall(r'!?\[[^\]]*\]\(([^\n)]+)\)',p.read_text()):
  if re.match(r'https?://|#',target):continue
  target=target.split('#',1)[0].strip('<>');assert(p.parent/target).exists(),(p,target);checked+=1
# Check only current banners, without claiming old history links were audited.
for p in [ROOT/'docs/kurikulum/kelas-09-smp/bank-soal/README.md',ROOT/'docs/kurikulum/bank-soal-progres.md']:
 text=p.read_text().split('<!-- /smp-g9-healthtech-stage05-20261204 -->',1)[0]
 for target in re.findall(r'!?\[[^\]]*\]\(([^\n)]+)\)',text):
  if re.match(r'https?://|#',target):continue
  assert(p.parent/target.split('#',1)[0]).exists(),(p,target);checked+=1
 assert re.search(r'\b9\b[^.\n]{0,30}\bmateri\b',text)and '6.300'in text
for p in HERE.glob('*.py'):ast.parse(p.read_text(),filename=str(p))
for p in [HERE/'snapshot.php',ROOT/'scripts/import_smp_g9_healthtech_20261202.php',ROOT/'application/controllers/cli/Import_smp_g9_healthtech_20261202.php']:
 run=subprocess.run(['php','-l',str(p)],text=True,capture_output=True);assert run.returncode==0
published=sum(1 for r in SCOPE if(destination(r['mapel'],int(r['nomor_materi']))/'import-receipt.json').exists())
assert published==15 and not(HERE/'COMPLETION.json').exists()
record=dict(status='passed',local_links_checked=checked,review_question_headings=1500,answer_keys=1500,options=6000,python_ast_files=len(list(HERE.glob('*.py'))),php_lint_files=3,complete_task=False,remaining_materials=9)

old=json.loads((BACK/'before-stage05.json').read_text())
def norm(t):return re.sub(r'\s+',' ',re.sub(r'\[GAMBAR:[^]]+\]','[gambar]',t)).strip().casefold()
old_prompts={norm(q['prompt'])for q in old['questions']}
new_prompts=[norm(q['prompt'])for s in SUBJECTS for q in read_draft(s,5)]
assert len(new_prompts)==len(set(new_prompts))==300 and not(old_prompts&set(new_prompts))
record['stage05_exact_prompt_collisions']=0
record['stage05_existing_questions_compared']=len(old['questions'])
# Verify the three material statuses changed and every other progress field stayed intact.
baseline=list(csv.DictReader((BACK/'progress-before-stage05.csv').open(encoding='utf-8-sig')))
current=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
assert len(baseline)==len(current)
changed=0
for a,b in zip(baseline,current):
 expected=a.copy()
 if a['kelas']=='kelas-09-smp' and a['mapel']in SUBJECTS and a['nomor_materi']=='5':expected['status']='aktif';changed+=1
 assert expected==b
assert changed==3
save(HERE/'FILES-CHECK-1500.json',record)
print(json.dumps(record,ensure_ascii=False))
