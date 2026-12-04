<?php
// Read-only snapshot for the final content comparison. Never print credentials.
if (PHP_SAPI !== 'cli') { exit(1); }
$settings = parse_ini_file('/etc/projectpintar/environment.conf', false, INI_SCANNER_RAW);
$env = $settings['env'];
if (($env['DB_DATABASE'] ?? '') !== 'db_study') { throw new RuntimeException('Wrong database'); }
$db = new mysqli($env['DB_HOST'], $env['DB_USERNAME'], $env['DB_PASSWORD'], $env['DB_DATABASE'], (int)$env['DB_PORT']);
$db->set_charset('utf8mb4');
$questions = $db->query("SELECT q.*,b.fingerprint,b.image_json,b.question_difficulty,c.slug subject,g.code grade,s.difficulty scope_difficulty FROM st_questions q JOIN st_bank_questions b ON b.question_id=q.id JOIN st_bank_scopes s ON s.question_id=q.id JOIN st_categories c ON c.id=s.subject_id JOIN st_learning_grades g ON g.id=s.grade_id WHERE g.code='sd_4'")->fetch_all(MYSQLI_ASSOC);
$options = $db->query("SELECT o.* FROM st_question_options o WHERE o.question_id IN(SELECT s.question_id FROM st_bank_scopes s JOIN st_learning_grades g ON g.id=s.grade_id WHERE g.code='sd_4') ORDER BY o.sort_order,o.id")->fetch_all(MYSQLI_ASSOC);
$by_id = array();
foreach ($options as $option) { $by_id[$option['question_id']][] = $option; }
foreach ($questions as &$question) { $question['options'] = $by_id[$question['id']] ?? array(); }
unset($question);
$counts = $db->query("SELECT g.code,COUNT(DISTINCT q.id) published FROM st_questions q JOIN st_bank_scopes s ON s.question_id=q.id JOIN st_learning_grades g ON g.id=s.grade_id WHERE q.status='published' AND g.code IN('sd_1','sd_3','sd_4') GROUP BY g.code")->fetch_all(MYSQLI_ASSOC);
$output = '/tmp/sd4-current-bank-final.json';
file_put_contents($output, json_encode(array('questions'=>$questions,'grade_counts'=>$counts), JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR), LOCK_EX);
chmod($output,0600);
echo 'Read-only snapshot: ',count($questions),' grade-4 scope rows.',PHP_EOL;
