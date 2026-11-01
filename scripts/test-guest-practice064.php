<?php
if(PHP_SAPI!=='cli'||getenv('DB_DATABASE')!=='study_qa_monitor_sso039')exit(2);
$ci=&get_instance();$ci->load->model('Guest_practice_model');$m=$ci->Guest_practice_model;$db=$ci->db;$keys=array();
function guest64_check($v,$message){if(!$v)throw new RuntimeException($message);}
function guest64_values($m,$key,$scope,$count){return array('grade_id'=>(string)$scope['grade_id'],'subject_id'=>(string)$scope['subject_id'],'count'=>(string)$count,'start_token'=>$m->start_token($key));}
function guest64_answers($m,$key,$secret,$id){$qs=json_decode($m->attempt($key,$secret,$id)['snapshot_json'],TRUE);$answers=array();foreach($qs as $qid=>$q)foreach($q['options'] as $i=>$o)if($o['correct'])$answers[$qid]=(string)$i;return $answers;}
try{
 $scopes=$m->availability();guest64_check(count($scopes)>1,'Multiple scopes available');
 $expected=(int)$db->query("SELECT COUNT(*) n FROM (SELECT s.grade_id,s.subject_id FROM st_bank_scopes s JOIN st_bank_questions b ON b.question_id=s.question_id JOIN st_questions q ON q.id=s.question_id JOIN st_categories c ON c.id=s.subject_id WHERE q.status='published' AND q.visibility='shared' AND q.target_child_user_id IS NULL AND q.question_type='single_choice' AND c.status='active' GROUP BY s.grade_id,s.subject_id) a")->row_array()['n'];guest64_check(count($scopes)===$expected,'All published shared scopes without explanation/rights exclusions');
 $key=$m->ip_key('198.18.64.1');$keys[]=$key;$secret=bin2hex(random_bytes(32));
 guest64_check($key===$m->ip_key('::ffff:198.18.64.1'),'Normalized IP');
 guest64_check($m->state($key,$secret)['remaining']===3,'Initial quota three');
 $scope=NULL;foreach($scopes as $candidate){if((int)$candidate['total']<3)continue;$v=guest64_values($m,$key,$candidate,3);$r=$m->start($key,$secret,$v);if($r['ok']){$scope=$candidate;break;}}
 guest64_check((bool)$scope,'QA usable scope');$first=$r['id'];
 guest64_check($m->start($key,$secret,$v)['id']===$first,'Repeated start request resumes');
 guest64_check($m->start($key,$secret,guest64_values($m,$key,$scope,1))['id']===$first,'New form while active resumes');
 guest64_check($m->start($key,str_repeat('b',64),$v)['code']===409,'Other browser cannot replay request');
 guest64_check($m->state($key,str_repeat('b',64))['kind']==='busy','Other browser busy');guest64_check($m->attempt($key,str_repeat('b',64),$first)===NULL,'Owner-only session');
 $qs=json_decode($m->attempt($key,$secret,$first)['snapshot_json'],TRUE);guest64_check(count($qs)===3,'Selected count used');
 foreach($qs as $qid=>$q)guest64_check($db->query('SELECT 1 FROM st_bank_scopes WHERE question_id=? AND grade_id=? AND subject_id=?',array($qid,$scope['grade_id'],$scope['subject_id']))->num_rows()===1,'Questions match chosen class and subject');
 $answers=guest64_answers($m,$key,$secret,$first);guest64_check(!$m->finish($key,$secret,$first,array())['ok'],'Incomplete answers denied');$bad=$answers;$bad[array_key_first($bad)]=array('0');guest64_check(!$m->finish($key,$secret,$first,$bad)['ok'],'Nested answer denied');
 guest64_check($m->finish($key,$secret,$first,$answers)['ok'],'Finish first');guest64_check((int)$m->attempt($key,$secret,$first)['score']===100,'Server grading');
 guest64_check($m->start($key,$secret,$v)['id']===$first&&$m->state($key,$secret)['remaining']===2,'Resubmit completed start does not consume another session');
 foreach(array('51','0','-1',array('1')) as $count){$bad=guest64_values($m,$key,$scope,1);$bad['count']=$count;guest64_check(!$m->start($key,$secret,$bad)['ok'],'Bad count rejected');}
 $bad=guest64_values($m,$key,$scope,1);$bad['subject_id']='999999';guest64_check(!$m->start($key,$secret,$bad)['ok'],'Unavailable scope rejected');$bad['start_token']='forged';guest64_check(!$m->start($key,$secret,$bad)['ok'],'Forged request rejected');guest64_check($m->state($key,$secret)['remaining']===2,'Bad requests preserve quota');
 foreach(array(1,2) as $count){$next=$m->start($key,$secret,guest64_values($m,$key,$scope,$count));guest64_check($next['ok']&&$next['id']!==$first,'Next independent session');guest64_check(count(json_decode($m->attempt($key,$secret,$next['id'])['snapshot_json'],TRUE))===$count,'Variable count');guest64_check($m->finish($key,$secret,$first,array())['ok'],'Old submit stays on first session');guest64_check($m->attempt($key,$secret,$next['id'])['status']==='in_progress','Old form cannot finish new session');guest64_check($m->finish($key,$secret,$next['id'],guest64_answers($m,$key,$secret,$next['id']))['ok'],'Finish next');}
 guest64_check($m->state($key,$secret)['remaining']===0,'Exactly three used');guest64_check($m->start($key,$secret,guest64_values($m,$key,$scope,1))['reason']==='quota_used','Fourth session rejected');
 $db->where('ip_key',$key)->update('st_guest_practice_attempts',array('expires_at'=>gmdate('Y-m-d H:i:s',time()-10)));guest64_check($m->attempt($key,$secret,$first)===NULL,'Expired content inaccessible');guest64_check($m->purge_expired(),'Retention succeeds');guest64_check($m->state($key,$secret)['remaining']===0,'Quota survives purge');
 $fault=$m->ip_key('198.18.64.2');$keys[]=$fault;$fv=guest64_values($m,$fault,$scope,1);
 guest64_check($db->query("CREATE TRIGGER qa064_guest_fail BEFORE INSERT ON st_guest_practice_attempts FOR EACH ROW SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT='QA064 fault'"),'Fault trigger');
 try{guest64_check(!$m->start($fault,$secret,$fv)['ok'],'Storage failure reported');guest64_check($m->state($fault,$secret)['remaining']===3,'Failure rolls back quota');}finally{$db->query('DROP TRIGGER qa064_guest_fail');}
 guest64_check($m->start($fault,$secret,$fv)['ok'],'Retry after fault');
 // Legacy one-session ledger migrates with its usage and contents retained.
 $legacy=$m->ip_key('198.18.64.3');$keys[]=$legacy;$now=gmdate('Y-m-d H:i:s');
 $db->insert('st_guest_practice',array('ip_key'=>$legacy,'owner_key'=>hash('sha256',$secret),'status'=>'completed','title'=>'Legacy QA','snapshot_json'=>json_encode($qs),'answers_json'=>json_encode($answers),'score'=>100,'created_at'=>$now,'expires_at'=>gmdate('Y-m-d H:i:s',time()+3600)));
 require_once APPPATH.'migrations/064_expand_guest_practice.php';(new Migration_Expand_guest_practice())->up();guest64_check($m->state($legacy,$secret)['remaining']===2,'Legacy trial leaves two remaining');guest64_check((int)$m->attempt($legacy,$secret)['score']===100,'Legacy result retained');
 echo "PASS: all scopes, counts, ownership, three-session quota, request replay, stale-form isolation, scoring, retention, atomic failure and legacy migration.\n";
}finally{if($keys){$db->where_in('ip_key',$keys)->delete('st_guest_practice_attempts');$db->where_in('ip_key',$keys)->delete('st_guest_practice');}}
