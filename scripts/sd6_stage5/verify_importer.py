"""Narrow importer support regression, with read-only native checks on old packages."""
from pathlib import Path
import subprocess,re,json
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent;BACKUP=Path('/root/backups/sd6-stage5-20261124')
files=[('scripts/import_reviewed_sd_material.php','import-wrapper.php'),('application/controllers/cli/Import_reviewed_sd_material.php','import-controller.php')];patterns=[]
for name,backup in files:
 old=(BACKUP/backup).read_text();expected=old.replace('pengayaan-sd-kelas-0[45]-sd','pengayaan-sd-kelas-0[456]-sd').replace('or grade 4/5 enrichment','or grade 4/5/6 enrichment');current=(ROOT/name).read_text();assert current==expected,(name,'Changes outside scoped grade support')
 patterns.append(re.search(r"preg_match\('([^']+)'",current)[1]);subprocess.run(['php','-l',str(ROOT/name)],capture_output=True,text=True,check=True)
cases={f'kelas-{n:02}-sd':n in [1,4,5,6]for n in range(1,13)}
cases.update({f'pengayaan-sd-kelas-{n:02}-sd':n in [4,5,6]for n in range(1,13)})
cases.update({'../kelas-06-sd':False,'pengayaan-sd/kelas-06-sd':False,'kelas-06-sd/../../':False,'pengayaan-sd-kelas-06-sd\n':False,'kelas-06-smp':False})
php="foreach(json_decode($argv[1],true) as $p){foreach(json_decode($argv[2],true) as $v=>$expected){if((bool)preg_match($p,$v)!==$expected){throw new RuntimeException($v);}}} echo 'passed';"
r=subprocess.run(['php','-r',php,json.dumps(patterns),json.dumps(cases)],capture_output=True,text=True,check=True);assert r.stdout=='passed'
old_checks=[]
for grade,subject,base in [('kelas-06-sd','matematika',ROOT/'docs/kurikulum/kelas-06-sd/bank-soal'),('pengayaan-sd-kelas-05-sd','informatika-dan-literasi-digital',ROOT/'docs/kurikulum/pengayaan-sd/kelas-05-sd/bank-soal')]:
 topic=next((base/subject).glob('01-*'));cmd=['php',str(ROOT/'scripts/import_reviewed_sd_material.php'),grade,subject,topic.name,'check'];p=subprocess.run(cmd,capture_output=True,text=True,timeout=120,check=True);check=json.loads(p.stdout);assert check['status']=='ready'and(check['expected_new'],check['expected_reused'])==(0,100);old_checks.append(check)
for grade in ['kelas-02-sd','kelas-07-sd','pengayaan-sd-kelas-03-sd','pengayaan-sd-kelas-07-sd','../kelas-06-sd']:
 r=subprocess.run(['php',str(ROOT/'scripts/import_reviewed_sd_material.php'),grade,'matematika','01-test','check'],capture_output=True,text=True);assert r.returncode!=0 and'Rejected arguments'in r.stderr
report={'date':'2026-11-24','status':'passed','only_grade6_enrichment_allowlist_and_comment_changed':True,'syntax_checks':2,'grade_pattern_cases':len(cases),'patterns_tested':2,'unsupported_paths_rejected':5,'old_core_and_enrichment_native_checks':old_checks};(HERE/'IMPORTER-CHECK.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print('Importer checked:29 grade cases ×2 patterns;5 rejected paths;2 old native preflights unchanged.')
