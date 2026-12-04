<?php
if (PHP_SAPI!=='cli' || $argc!==2 || !in_array($argv[1],array('check','apply'),TRUE)) { throw new RuntimeException('Expected check|apply'); }
$parsed=parse_ini_file('/etc/projectpintar/environment.conf',false,INI_SCANNER_RAW);$env=$parsed['env']??array();
if (($env['DB_DATABASE']??'')!=='db_study') { throw new RuntimeException('Wrong target'); }
foreach (array('APP_BASE_URL','APP_ENCRYPTION_KEY','APP_COOKIE_SECURE','DB_HOST','DB_PORT','DB_USERNAME','DB_PASSWORD','DB_DATABASE','STUDY_MEDIA_ROOT') as $key) { if (isset($env[$key])) { putenv($key.'='.$env[$key]); } }
putenv('CI_ENV=development');putenv('STUDY_REVISE_PJOK_HARD=1');
if ($argv[1]==='apply') { putenv('STUDY_REVISE_PJOK_SHA='.hash_file('sha256','/tmp/sd1-pjok-hard-review/proposal.json')); }
$mode=$argv[1];$root=dirname(__DIR__,2);chdir($root);$_SERVER['argv']=array('index.php','cli/revise_reviewed_pjok_hard','index',$mode);require $root.'/index.php';
