<?php
if(PHP_SAPI!=='cli'||getenv('ENGLISH_COURSE_QA')!=='study_qa_monitor_sso039')exit(2);
$db=new PDO('mysql:unix_socket=/tmp/mysql-study.sock;dbname=study_qa_monitor_sso039;charset=utf8mb4','root','',array(PDO::ATTR_ERRMODE=>PDO::ERRMODE_EXCEPTION));
if(($argv[1]??'')==='create'){
 $name='qa-english-design-'.bin2hex(random_bytes(6));$password='Design-QA-Only-2026!';
 $q=$db->prepare("INSERT INTO st_users(username,password_hash,display_name,account_kind,learning_stage,status,created_at,updated_at) VALUES(?,?,?,'adult','adult','active',UTC_TIMESTAMP(),UTC_TIMESTAMP())");$q->execute(array($name,password_hash($password,PASSWORD_DEFAULT),'QA English Design'));
 echo json_encode(array('id'=>(int)$db->lastInsertId(),'username'=>$name,'password'=>$password));
}elseif(($argv[1]??'')==='clean'&&ctype_digit($argv[2]??'')){
 $id=(int)$argv[2];$q=$db->prepare("SELECT username FROM st_users WHERE id=? AND username LIKE 'qa-english-design-%'");$q->execute(array($id));if(!$q->fetchColumn())exit(3);
 $db->beginTransaction();
 foreach(array('st_english_attempts','st_english_submissions','st_english_progress') as $table){$q=$db->prepare('DELETE FROM '.$table.' WHERE learner_user_id=?');$q->execute(array($id));}
 $q=$db->prepare('DELETE FROM st_audit_events WHERE actor_user_id=?');$q->execute(array($id));
 foreach(array('st_operational_events','st_traffic_events') as $table){$q=$db->prepare('UPDATE '.$table.' SET user_id=NULL WHERE user_id=?');$q->execute(array($id));}
 $q=$db->prepare('DELETE FROM st_users WHERE id=?');$q->execute(array($id));$db->commit();echo 'Fixture cleaned';
}else exit(2);
