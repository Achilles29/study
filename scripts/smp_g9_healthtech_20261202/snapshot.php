<?php
// Read-only private snapshots. No credentials or reporter details are printed.
if (PHP_SAPI!=='cli'||$argc!==2||!in_array($argv[1],['before','after','checkpoint-600','before-stage03','checkpoint-900','before-stage04','checkpoint-1200','before-stage05','checkpoint-1500'],true)) throw new RuntimeException('Expected before|after|checkpoint-600');
$settings=parse_ini_file('/etc/projectpintar/environment.conf',false,INI_SCANNER_RAW);$env=$settings['env'];
if(($env['DB_DATABASE']??'')!=='db_study')throw new RuntimeException('Wrong database');
$folder='/root/backups/smp-g9-healthtech-20261202';if(!is_dir($folder))mkdir($folder,0700,true);
$out=$folder.'/'.$argv[1].'.json';if(file_exists($out))throw new RuntimeException('Snapshot already exists');
$db=new mysqli($env['DB_HOST'],$env['DB_USERNAME'],$env['DB_PASSWORD'],$env['DB_DATABASE'],(int)$env['DB_PORT']);$db->set_charset('utf8mb4');
$db->query('SET TRANSACTION ISOLATION LEVEL REPEATABLE READ');$db->query('START TRANSACTION WITH CONSISTENT SNAPSHOT');
$questions=$db->query("SELECT q.*,b.fingerprint,b.image_json,b.question_difficulty FROM st_questions q JOIN st_bank_questions b ON b.question_id=q.id WHERE EXISTS(SELECT 1 FROM st_bank_scopes s JOIN st_learning_grades g ON g.id=s.grade_id WHERE s.question_id=q.id AND g.code IS NOT NULL) ORDER BY q.id")->fetch_all(MYSQLI_ASSOC);
$scopes=$db->query("SELECT s.*,c.slug subject,c.name subject_name,c.status subject_status,g.code grade FROM st_bank_scopes s JOIN st_categories c ON c.id=s.subject_id JOIN st_learning_grades g ON g.id=s.grade_id ORDER BY s.question_id,s.grade_id,s.subject_id,s.difficulty")->fetch_all(MYSQLI_ASSOC);
$options=$db->query("SELECT o.* FROM st_question_options o JOIN st_bank_questions b ON b.question_id=o.question_id WHERE EXISTS(SELECT 1 FROM st_bank_scopes s JOIN st_learning_grades g ON g.id=s.grade_id WHERE s.question_id=o.question_id AND g.code IS NOT NULL) ORDER BY o.question_id,o.sort_order,o.id")->fetch_all(MYSQLI_ASSOC);
$opt=[];$scope=[];foreach($options as $x)$opt[$x['question_id']][]=$x;foreach($scopes as $x)$scope[$x['question_id']][]=$x;
foreach($questions as &$q){$q['options']=$opt[$q['id']]??[];$q['scopes']=$scope[$q['id']]??[];}unset($q);
$grades=$db->query('SELECT * FROM st_learning_grades ORDER BY sort_order')->fetch_all(MYSQLI_ASSOC);
$db->commit();file_put_contents($out,json_encode(['questions'=>$questions,'grades'=>$grades],JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR),LOCK_EX);chmod($out,0600);
echo json_encode(['snapshot'=>$argv[1],'questions'=>count($questions),'grades'=>$grades],JSON_UNESCAPED_UNICODE),PHP_EOL;
