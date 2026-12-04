<?php
if(PHP_SAPI!=='cli'||$argc!==2||!in_array($argv[1],array('check','apply'),TRUE))throw new RuntimeException('Expected check|apply');
$mode=$argv[1];$parsed=parse_ini_file('/etc/projectpintar/environment.conf',false,INI_SCANNER_RAW);$env=$parsed['env'];if($env['DB_DATABASE']!=='db_study')throw new RuntimeException('Wrong target');
foreach(array('APP_BASE_URL','APP_ENCRYPTION_KEY','APP_COOKIE_SECURE','DB_HOST','DB_PORT','DB_USERNAME','DB_PASSWORD','DB_DATABASE','STUDY_MEDIA_ROOT')as $key)if(isset($env[$key]))putenv($key.'='.$env[$key]);
putenv('CI_ENV=development');putenv('STUDY_REVISE_SD5_EXPLANATIONS=1');$root='/www/wwwroot/study';if($mode==='apply')putenv('STUDY_REVISE_SD5_EXPLANATIONS_SHA='.hash_file('sha256',$root.'/scripts/sd5_stage1/EXPLANATION-REVISION-PLAN.json'));
chdir($root);$_SERVER['argv']=array('index.php','cli/revise_sd5_explanations','index',$mode);require $root.'/index.php';
