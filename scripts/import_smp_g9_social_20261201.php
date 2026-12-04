<?php
if(PHP_SAPI!=='cli'||$argc!==5)throw new RuntimeException('Expected grade, subject, topic, check|apply');
[$script,$grade,$subject,$topic,$mode]=$argv;
if(!in_array($mode,['check','apply'],true)||!preg_match('/\Akelas-09-smp\z/',$grade)||!preg_match('/\A[a-z0-9-]+\z/',$subject)||!preg_match('/\A\d{2}-[a-z0-9-]+\z/',$topic))throw new RuntimeException('Rejected arguments');
$parsed=parse_ini_file('/etc/projectpintar/environment.conf',false,INI_SCANNER_RAW);$e=$parsed['env']??[];if(($e['DB_DATABASE']??'')!=='db_study')throw new RuntimeException('Wrong target');
foreach(['APP_BASE_URL','APP_ENCRYPTION_KEY','APP_COOKIE_SECURE','DB_HOST','DB_PORT','DB_USERNAME','DB_PASSWORD','DB_DATABASE','STUDY_MEDIA_ROOT'] as $key)if(isset($e[$key]))putenv($key.'='.$e[$key]);putenv('CI_ENV=development');putenv('STUDY_IMPORT_REVIEWED_SMP_G9_SOCIAL_20261201=1');
$root='/www/wwwroot/study';$grade_folder=preg_replace('/\A(pengayaan-(?:sd|smp|sma))-/', '$1/', $grade);$csv=$root.'/docs/kurikulum/'.$grade_folder.'/bank-soal/'.$subject.'/'.$topic.(($subject==='bahasa-inggris'&&strpos($topic,'08-')===0)?'/revisi-20261201':'').'/impor.csv';if($mode==='apply')putenv('STUDY_IMPORT_BANK_MATERIAL='.hash_file('sha256',$csv));
chdir($root);$_SERVER['argv']=['index.php','cli/import_smp_g9_social_20261201','index',$grade,$subject,$topic,$mode];require $root.'/index.php';
