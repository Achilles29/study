from pathlib import Path
import csv,json,hashlib,re,ast
from urllib.parse import unquote
from core import ROOT,destination,SUBJECTS,HERE
HERE=Path(__file__).resolve().parent;BASE=ROOT/'docs/kurikulum/kelas-07-smp/bank-soal';BACK=Path('/root/backups/smp7-stage5-20261130')
audit=json.loads((BASE/'AUDIT-TAHAP-5.json').read_text());assert audit['status']=='complete'and audit['exact_database_content_matches']==7200
before=list(csv.DictReader((BACK/'docs__kurikulum__bank-soal-progres.csv').open(encoding='utf-8-sig')));after=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')));assert len(before)==len(after)
changed=[]
for a,b in zip(before,after):
 if a!=b:
  assert b['kelas']=='kelas-07-smp'and b['mapel']in SUBJECTS and b['status']=='aktif';assert {k:v for k,v in a.items()if k!='status'}=={k:v for k,v in b.items()if k!='status'};changed.append(b['folder'])
assert len(changed)==72
for f in ['scripts/import_reviewed_smp7_stage4_material.php','application/controllers/cli/Import_reviewed_smp7_stage4_material.php']:
 assert (ROOT/f).read_bytes()==(BACK/f.replace('/','__')).read_bytes(),f

for relative in ['docs/kurikulum/bank-soal-progres.md','docs/kurikulum/README.md','docs/kurikulum/kelas-07-smp/bank-soal/README.md']:
 assert (ROOT/relative).read_bytes().startswith((BACK/relative.replace('/','__')).read_bytes()),relative
links=0;blocks=0;total_media=0;keys={};new=shared=0
for s in SUBJECTS:
 for n in range(1,9):
  p=destination(s,n);r=json.loads((p/'import-receipt.json').read_text());v=json.loads((p/'review.json').read_text());a=json.loads((p/'AUTHORING.json').read_text());origin=json.loads((p/'ASAL-BUTIR.json').read_text());k=json.loads((p/'KURASI.json').read_text())
  assert r['status']==v['import_status']=='published'and v['readback_exact_matches']==100 and k['status']=='passed'
  assert hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest()==r['sha256_csv']==v['sha256_csv']
  rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));assert len(rows)==100
  for q,x,row in zip(a,origin,rows):
   assert {('source_number'if key=='number'else key):value for key,value in q['source'].items()}=={key:value for key,value in x.items()if key!='number'}
   if'existing'not in q:
    source=ROOT/q['source']['authoring_file'];assert hashlib.sha256(source.read_bytes()).hexdigest()==q['source']['authoring_file_sha256']
   keys[row['kunci']]=keys.get(row['kunci'],0)+1
  md=(p/'SOAL-DAN-PEMBAHASAN.md').read_text();assert len(re.findall(r'^## \d+\.',md,re.M))==100;blocks+=100;new+=r['new'];shared+=r['reused']
  for name,digest in v['sha256_images'].items():assert hashlib.sha256((p/'gambar'/name).read_bytes()).hexdigest()==digest;total_media+=1
for p in list(BASE.rglob('*.md'))+list((ROOT/'docs/kurikulum/pengayaan-smp/kelas-07-smp/bank-soal').rglob('*.md')):
 for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',p.read_text()):
  if re.match(r'^(?:https?://|mailto:|#)',target):continue
  path=unquote(target.split('#')[0].split(' "')[0]);assert (p.parent/path).exists() or (p.parent/path)==BASE/'VERIFIKASI-BERKAS-TAHAP-5.json',(p,target);links+=1
for p in HERE.glob('*.py'):ast.parse(p.read_text(),filename=str(p))
assert blocks==7200 and(new,shared)==(5294,1906)
report={'status':'passed','question_blocks':blocks,'new':new,'shared':shared,'changed_progress_rows':len(changed),'local_links':links,'answer_positions':keys,'image_manifest_entries':total_media,'stage4_importers_unchanged':True,'csv_and_source_bindings_match':True,'python_syntax_passed':True}
(BASE/'VERIFIKASI-BERKAS-TAHAP-5.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps(report,ensure_ascii=False))
