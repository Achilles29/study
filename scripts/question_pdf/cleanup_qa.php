<?php
// Run after the isolated QA CI bootstrap. Never disable foreign keys.
$ci=&get_instance();$db=$ci->db;if(PHP_SAPI!=='cli'||$db->database!=='study_qa_monitor_sso039')exit(2);
$f=json_decode(file_get_contents('/tmp/study-pdf-qa.json'),TRUE);if(!$f||strpos($f['username'],'qa-pdf-')!==0)exit(2);
$ci->load->library('lesson_image_store');$images=array();foreach($f['images']??array() as $im)$images[$im['storage_key']]=$im;
$tokens=array_unique(array_merge($f['tokens']??array(),$f['upload_tokens']??array(),isset($f['upload_token'])?array($f['upload_token']):array()));
foreach($tokens as $token){$r=$db->get_where('st_bank_imports',array('token'=>$token))->row_array();if(!$r)continue;foreach(json_decode($r['payload_json'],TRUE) as $q)if(!empty($q['image']))foreach(array_merge(array($q['image']),$q['image']['additional_images']??array()) as $im)$images[$im['storage_key']]=$im;}
$attempts=$db->get_where('st_practice_attempts',array('learner_user_id'=>$f['user_id']))->result_array();$aids=array_column($attempts,'id');$sessions=array_column($attempts,'session_id');$qids=$f['questions'];foreach($f['courses']??array() as $cid)$qids=array_merge($qids,array_column($db->get_where('st_questions',array('course_id'=>$cid))->result_array(),'id'));
$db->trans_begin();
if($aids){foreach(array('st_practice_answer_events','st_practice_live_state','st_practice_focus_events','st_practice_answers') as $t)$db->where_in('attempt_id',$aids)->delete($t);$db->where_in('id',$aids)->delete('st_practice_attempts');}
if($sessions){foreach(array('st_session_questions','st_drill_sessions') as $t)$db->where_in('session_id',$sessions)->delete($t);$db->where_in('id',$sessions)->delete('st_practice_sessions');}
if($tokens)$db->where_in('token',$tokens)->delete('st_bank_imports');
if($f['exams']){$db->where_in('exam_id',$f['exams'])->delete('st_exam_questions');$db->where_in('id',$f['exams'])->delete('st_exam_templates');}
if($qids){foreach(array('st_bank_scopes','st_bank_questions','st_question_options') as $t)$db->where_in('question_id',$qids)->delete($t);$db->where_in('id',$qids)->delete('st_questions');}
if(!empty($f['courses']))$db->where_in('id',$f['courses'])->delete('st_courses');
foreach(array('practice_attempt'=>$aids,'exam_template'=>$f['exams'],'bank_question'=>$qids,'question'=>$qids,'course'=>$f['courses']??array()) as $type=>$ids){if($ids)$db->where('entity_type',$type)->where_in('entity_id',$ids)->delete('st_audit_events');}
$db->where('actor_user_id',$f['user_id'])->delete('st_audit_events');$db->where('learner_user_id',$f['user_id'])->delete('st_drill_daily');
foreach(array('st_operational_events','st_traffic_events') as $table)if($db->table_exists($table))$db->where('user_id',$f['user_id'])->update($table,array('user_id'=>NULL));
$db->where('id',$f['user_id'])->delete('st_users');
if(!$db->trans_status()){$db->trans_rollback();throw new RuntimeException('QA cleanup rolled back.');}$db->trans_commit();foreach($images as $im)$ci->lesson_image_store->remove($im['storage_key']);echo 'QA cleanup: '.count($qids).' questions, '.count($aids).' attempts, '.count($images).' images removed; production untouched.'.PHP_EOL;
