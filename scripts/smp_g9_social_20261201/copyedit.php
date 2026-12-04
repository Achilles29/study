<?php
if(PHP_SAPI!=='cli')exit(1);
$parsed=parse_ini_file('/etc/projectpintar/environment.conf',false,INI_SCANNER_RAW);$e=$parsed['env'];if(($e['DB_DATABASE']??'')!=='db_study')throw new RuntimeException('Wrong target');
foreach(array('APP_BASE_URL','APP_ENCRYPTION_KEY','APP_COOKIE_SECURE','DB_HOST','DB_PORT','DB_USERNAME','DB_PASSWORD','DB_DATABASE','STUDY_MEDIA_ROOT')as $key)if(isset($e[$key]))putenv($key.'='.$e[$key]);
putenv('CI_ENV=development');putenv('STUDY_COPYEDIT_G9_SOCIAL=1');putenv('STUDY_COPYEDIT_G9_SHA='.hash_file('sha256',__DIR__.'/COPYEDIT-PLAN.json'));
$root=dirname(__DIR__,2);chdir($root);$_SERVER['argv']=array('index.php','cli/copyedit_smp_g9_social_20261201','index');require $root.'/index.php';
