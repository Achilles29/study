<?php
// Read-only: bank questions, options and educational scopes, no user/report data.
if (PHP_SAPI !== 'cli' || $argc > 2) throw new RuntimeException('CLI only');
$label=$argv[1]??'bank';
if (!preg_match('/\A(?:bank|after-(?:0[1-9]|[1-9][0-9]{1,2}))\z/', $label)) throw new RuntimeException('Invalid checkpoint');
$folder = '/root/backups/audit-bahasa-20261204';
if (!is_dir($folder)) mkdir($folder, 0700, true);
$out = $folder.'/'.$label.'.json';
if (file_exists($out)) throw new RuntimeException('Snapshot exists; preserve original');
$settings = parse_ini_file('/etc/projectpintar/environment.conf', false, INI_SCANNER_RAW);
$env = $settings['env'];
if (($env['DB_DATABASE'] ?? '') !== 'db_study') throw new RuntimeException('Wrong database');
$db = new mysqli($env['DB_HOST'], $env['DB_USERNAME'], $env['DB_PASSWORD'], $env['DB_DATABASE'], (int)$env['DB_PORT']);
$db->set_charset('utf8mb4');
$db->query('SET TRANSACTION ISOLATION LEVEL REPEATABLE READ');
$db->query('START TRANSACTION WITH CONSISTENT SNAPSHOT');
$questions = $db->query('SELECT q.*, b.fingerprint, b.image_json, b.question_difficulty FROM st_questions q JOIN st_bank_questions b ON b.question_id=q.id ORDER BY q.id')->fetch_all(MYSQLI_ASSOC);
$options = $db->query('SELECT o.* FROM st_question_options o JOIN st_bank_questions b ON b.question_id=o.question_id ORDER BY o.question_id,o.sort_order,o.id')->fetch_all(MYSQLI_ASSOC);
$scopes = $db->query('SELECT s.*, c.slug subject, c.name subject_name, c.status subject_status, g.code grade FROM st_bank_scopes s JOIN st_categories c ON c.id=s.subject_id JOIN st_learning_grades g ON g.id=s.grade_id ORDER BY s.question_id,s.grade_id,s.subject_id,s.difficulty')->fetch_all(MYSQLI_ASSOC);
$opt=[]; $scope=[];
foreach ($options as $x) $opt[$x['question_id']][]=$x;
foreach ($scopes as $x) $scope[$x['question_id']][]=$x;
foreach ($questions as &$q) { $q['options']=$opt[$q['id']]??[]; $q['scopes']=$scope[$q['id']]??[]; }
unset($q);
$db->commit();
file_put_contents($out,json_encode(['captured_at'=>gmdate('c'),'questions'=>$questions],JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR),LOCK_EX);
chmod($out,0600);
echo json_encode(['bank_questions'=>count($questions),'published'=>count(array_filter($questions,fn($q)=>$q['status']==='published')),'read_only'=>true]),PHP_EOL;
