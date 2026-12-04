<?php
if(PHP_SAPI!=='cli'||$argc!==2||!in_array($argv[1],array('check','apply'),TRUE))throw new RuntimeException('Expected check|apply');
$parsed=parse_ini_file('/etc/projectpintar/environment.conf',false,INI_SCANNER_RAW);$e=$parsed['env']??array();
if(($e['DB_DATABASE']??'')!=='db_study')throw new RuntimeException('Wrong target');
foreach(array('APP_BASE_URL','APP_ENCRYPTION_KEY','APP_COOKIE_SECURE','DB_HOST','DB_PORT','DB_USERNAME','DB_PASSWORD','DB_DATABASE','STUDY_MEDIA_ROOT')as $key)if(isset($e[$key]))putenv($key.'='.$e[$key]);
putenv('CI_ENV=development');putenv('STUDY_SD_QUALITY_20261127=1');
$root=dirname(__DIR__,2);if($argv[1]==='apply')putenv('STUDY_SD_QUALITY_SHA='.hash_file('sha256',$root.'/scripts/sd_quality_20261127/REVISION-PLAN.json'));
chdir($root);$_SERVER['argv']=array('index.php','cli/revise_sd_quality_20261127','index',$argv[1]);require $root.'/index.php';
