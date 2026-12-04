<?php
// Read-only private snapshots. No credentials or reporter details are printed.
if (PHP_SAPI!=='cli'||$argc!==2||!in_array($argv[1],['before','after'],true)) throw new RuntimeException('Expected before|after');
$settings=parse_ini_file('/etc/projectpintar/environment.conf',false,INI_SCANNER_RAW);$env=$settings['env'];
if(($env['DB_DATABASE']??'')!=='db_study')throw new RuntimeException('Wrong database');
$folder='/root/backups/sd-quality-20261127';if(!is_dir($folder))mkdir($folder,0700,true);
$out=$folder.'/'.$argv[1].'.json';if(file_exists($out))throw new RuntimeException('Snapshot already exists');
$db=new mysqli($env['DB_HOST'],$env['DB_USERNAME'],$env['DB_PASSWORD'],$env['DB_DATABASE'],(int)$env['DB_PORT']);$db->set_charset('utf8mb4');
$db->query('SET TRANSACTION ISOLATION LEVEL REPEATABLE READ');$db->query('START TRANSACTION WITH CONSISTENT SNAPSHOT');
$questions=$db->query("SELECT q.*,b.fingerprint,b.image_json,b.question_difficulty FROM st_questions q JOIN st_bank_questions b ON b.question_id=q.id WHERE EXISTS(SELECT 1 FROM st_bank_scopes s JOIN st_learning_grades g ON g.id=s.grade_id WHERE s.question_id=q.id AND g.code IN('sd_1','sd_2','sd_3','sd_4','sd_5','sd_6')) ORDER BY q.id")->fetch_all(MYSQLI_ASSOC);
$scopes=$db->query("SELECT s.*,c.slug subject,c.name subject_name,c.status subject_status,g.code grade FROM st_bank_scopes s JOIN st_categories c ON c.id=s.subject_id JOIN st_learning_grades g ON g.id=s.grade_id ORDER BY s.question_id,s.grade_id,s.subject_id,s.difficulty")->fetch_all(MYSQLI_ASSOC);
$options=$db->query("SELECT o.* FROM st_question_options o JOIN st_bank_questions b ON b.question_id=o.question_id WHERE EXISTS(SELECT 1 FROM st_bank_scopes s JOIN st_learning_grades g ON g.id=s.grade_id WHERE s.question_id=o.question_id AND g.code IN('sd_1','sd_2','sd_3','sd_4','sd_5','sd_6')) ORDER BY o.question_id,o.sort_order,o.id")->fetch_all(MYSQLI_ASSOC);
$opt=[];$scope=[];foreach($options as $x)$opt[$x['question_id']][]=$x;foreach($scopes as $x)$scope[$x['question_id']][]=$x;
foreach($questions as &$q){$q['options']=$opt[$q['id']]??[];$q['scopes']=$scope[$q['id']]??[];}unset($q);
$reports=$db->query("SELECT id,event_type,entity_id,details_json,created_at FROM st_audit_events WHERE event_type IN('question.reported','question.report_status') ORDER BY id")->fetch_all(MYSQLI_ASSOC);
$events=$db->query("SELECT id,event_type,entity_id,details_json,created_at FROM st_audit_events WHERE event_type LIKE 'bank.%' AND entity_id IN(SELECT q.id FROM st_questions q JOIN st_bank_questions b ON b.question_id=q.id WHERE q.status='draft' AND EXISTS(SELECT 1 FROM st_bank_scopes s JOIN st_learning_grades g ON g.id=s.grade_id WHERE s.question_id=q.id AND g.code='sd_5')) ORDER BY id")->fetch_all(MYSQLI_ASSOC);
$tables=[];foreach(['st_questions','st_bank_questions','st_bank_scopes','st_question_options','st_audit_events']as $table)$tables[$table]=$db->query('SHOW COLUMNS FROM '.$table)->fetch_all(MYSQLI_ASSOC);
$counts=$db->query("SELECT g.code,q.status,COUNT(DISTINCT q.id) count FROM st_questions q JOIN st_bank_scopes s ON s.question_id=q.id JOIN st_learning_grades g ON g.id=s.grade_id WHERE g.code IN('sd_1','sd_2','sd_3','sd_4','sd_5','sd_6') GROUP BY g.code,q.status ORDER BY g.sort_order,q.status")->fetch_all(MYSQLI_ASSOC);
$db->commit();file_put_contents($out,json_encode(['questions'=>$questions,'reports'=>$reports,'draft_events'=>$events,'schema'=>$tables,'counts'=>$counts],JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR),LOCK_EX);chmod($out,0600);
echo json_encode(['snapshot'=>$argv[1],'bank_questions'=>count($questions),'report_events'=>count($reports),'counts'=>$counts],JSON_UNESCAPED_UNICODE),PHP_EOL;
