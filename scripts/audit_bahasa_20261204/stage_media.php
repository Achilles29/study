<?php
if(PHP_SAPI!=='cli'||$argc!==2||!preg_match('/\A(?:0[1-9]|[1-9][0-9]{1,2})\z/',$argv[1]))throw new RuntimeException('Expected stage');
$stage=$argv[1];$root=dirname(__DIR__,2);
$settings=parse_ini_file('/etc/projectpintar/environment.conf',false,INI_SCANNER_RAW);$env=$settings['env'];
if(($env['DB_DATABASE']??'')!=='db_study')throw new RuntimeException('Wrong database');
foreach(['APP_BASE_URL','APP_ENCRYPTION_KEY','APP_COOKIE_SECURE','DB_HOST','DB_PORT','DB_USERNAME','DB_PASSWORD','DB_DATABASE','STUDY_MEDIA_ROOT']as $key)if(isset($env[$key]))putenv($key.'='.$env[$key]);
putenv('CI_ENV=development');putenv('STUDY_LANGUAGE_REVIEW=1');
$manifest=$root.'/scripts/audit_bahasa_20261204/stage-'.$stage.'/MEDIA-SOURCE.json';if(!is_file($manifest))throw new RuntimeException('Media manifest missing');putenv('STUDY_LANGUAGE_PLAN_SHA='.hash_file('sha256',$manifest));
chdir($root);$_SERVER['argv']=['index.php','cli/revise_bank_language_20261204','media',$stage];require $root.'/index.php';
