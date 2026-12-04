<?php
// Run after the CI QA bootstrap; never against the production database.
$ci=&get_instance();if($ci->db->database!=='study_qa_monitor_sso039'||PHP_SAPI!=='cli')exit(2);
$ci->load->model(array('Bank_model','Standalone_model','Practice_model','Essay_review_model','Guest_practice_model'));$ci->load->library(array('question_import','question_pdf'));
function pdfcheck($ok,$label){if(!$ok)throw new RuntimeException($label);echo "PASS $label\n";}
$admin=$ci->db->get_where('st_users',array('username'=>'monitor1'))->row_array();$admin['auth_stamp']=study_credential_stamp($admin);
$name='qa-pdf-'.bin2hex(random_bytes(4));$now=gmdate('Y-m-d H:i:s');$ci->db->insert('st_users',array('username'=>$name,'password_hash'=>password_hash('Pdf-QA-Only-2026!',PASSWORD_DEFAULT),'display_name'=>'QA PDF Uraian','account_kind'=>'adult','learning_stage'=>'adult','status'=>'active','created_at'=>$now,'updated_at'=>$now));$uid=$ci->db->insert_id();$user=$ci->db->get_where('st_users',array('id'=>$uid))->row_array();$user['auth_stamp']=study_credential_stamp($user);
$state=array('user_id'=>$uid,'username'=>$name,'questions'=>array(),'exams'=>array(),'attempts'=>array(),'tokens'=>array(),'images'=>array());$statefile='/tmp/study-pdf-qa.json';file_put_contents($statefile,json_encode($state));
$ci->db->insert('st_categories',array('slug'=>$name,'name'=>'QA Pancasila '.$name,'status'=>'active','created_at'=>$now,'updated_at'=>$now));$category=$ci->db->insert_id();
try {
$a=$ci->question_import->analyze(glob(FCPATH.'docs/source/Pendidikan Pancasila*.pdf')[0],'pdf',array('mapel'=>$name,'kelas'=>'sd_2','tingkat'=>'basic','kesulitan'=>''));
pdfcheck(count($a['items'])===40&&count($a['images'])===19,'PDF: 40 questions, 17 pictures and 2 statement tables');
$images=$ci->question_pdf->store_images($a['images']);$state['images']=$images;unset($a['images']);file_put_contents($statefile,json_encode($state));
$r=$ci->Bank_model->inspect_import($a,'owned','QA PDF sample supplied by owner',$images);pdfcheck($r['ready'],'All 40 rows validated: '.json_encode($r['errors']));
pdfcheck(count(array_filter($r['questions'],fn($q)=>$q['question_type']==='essay'))===20,'20 written responses with complete reference answers');
// Distinguish QA content from any pre-existing bank items.
foreach($r['questions'] as &$q){$q['prompt'].=' [QA '.$name.']';$q['fingerprint']=$ci->Bank_model->fingerprint($q);}unset($q);
$p=$ci->Bank_model->preview($admin,$r['questions']);pdfcheck($p['ok'],'Preview created');$state['tokens'][]=$p['token'];file_put_contents($statefile,json_encode($state));$commit=$ci->Bank_model->commit($admin,$p['token'],TRUE);pdfcheck($commit['ok'],'Import committed');
foreach($r['questions'] as $q)$state['questions'][]=(int)$ci->db->get_where('st_bank_questions',array('fingerprint'=>$q['fingerprint']))->row_array()['question_id'];file_put_contents($statefile,json_encode($state));
pdfcheck($ci->Bank_model->commit($admin,$p['token'],TRUE)['existing']===TRUE,'Duplicate confirmation is idempotent');
$values=array('title'=>'QA PDF mixed exam','grade_id'=>(string)study_grades()['sd_2']['id'],'question_difficulty'=>'','question_kind'=>'mixed','draw_count'=>'0','duration_minutes'=>'0','max_daily'=>'20','credit_price'=>'0','revision'=>'0','status'=>'draft','question_shuffle'=>'0','option_shuffle'=>'0','parent_live_enabled'=>'1','available_from'=>'','available_until'=>'')+Practice_sheet::defaults();
$e=$ci->Exam_model->save($admin,0,$values);pdfcheck($e['ok'],'Mixed exam created');$eid=$e['id'];$state['exams'][]=$eid;file_put_contents($statefile,json_encode($state));
pdfcheck($ci->Exam_model->select($admin,$eid,'1',array_map('strval',$state['questions']))['ok'],'All question types attached');pdfcheck($ci->Exam_model->set_status($admin,$eid,'2','published')['ok'],'Mixed exam published');
$start=$ci->Standalone_model->start($user,array(),bin2hex(random_bytes(32)),$eid);pdfcheck($start['ok'],'Mixed attempt starts');$aid=$start['id'];$state['attempts'][]=$aid;file_put_contents($statefile,json_encode($state));
$attempt=$ci->Practice_model->find_attempt($aid,$uid);$display=$ci->Practice_model->display_questions($attempt);pdfcheck(count($display)===40,'All snapshot types render');foreach($display as $q){pdfcheck(!isset($q['answer_key'])&&!isset($q['explanation'])&&!isset($q['options'][0]['is_correct']),'No answer-key leak #'.$q['id']);}
$answers=array();foreach($state['questions'] as $qid){$q=$ci->Bank_model->get($qid);$answers[$qid]=$q['question_type']==='essay'?$q['answer_key']:(string)array_values(array_filter($q['options'],fn($o)=>$o['is_correct']))[0]['id'];}

$save=$ci->Practice_model->save_answers($aid,$uid,0,$answers,FALSE);pdfcheck($save['ok'],'All three-option choices and 20 written answers autosave');
$finish=$ci->Practice_model->save_answers($aid,$uid,1,$answers,TRUE);pdfcheck($finish['ok']&&$finish['status']==='submitted','Mixed exam waits for manual review');
$scores=array();foreach(array_slice($state['questions'],20) as $qid)$scores[(string)$qid]='100';$feedback=array_fill_keys(array_keys($scores),'Jawaban sesuai pedoman.');
pdfcheck($ci->Essay_review_model->review($admin,$aid,'2',$scores,$feedback)['ok'],'All 20 written responses can be reviewed');
$graded=$ci->Practice_model->find_attempt($aid,$uid);pdfcheck($graded['status']==='graded'&&(float)$graded['score']===100.0,'Mixed exam graded 100');
$display=$ci->Practice_model->display_questions($graded);pdfcheck(count(array_filter($display,fn($q)=>!empty($q['explanation'])))===40,'All 40 explanations available after review');
$qid=$state['questions'][0];$stored=$ci->Bank_model->get($qid);$normalized=$r['questions'][0];$normalized['explanation'].=' QA edit.';
pdfcheck($ci->Bank_model->save($admin,$qid,(string)$stored['content_version'],$normalized,'published')['ok'],'Existing three-option bank question editable');
$edit=$ci->Bank_model->get($qid);pdfcheck(count($edit['options'])===3&&array_column($edit['options'],'id')===array_column($stored['options'],'id'),'Editing preserves three option IDs');
$normalized['options'][]='Pilihan tambahan';$normalized['fingerprint']=$ci->Bank_model->fingerprint($normalized);
pdfcheck(!$ci->Bank_model->save($admin,$qid,(string)$edit['content_version'],$normalized,'published')['ok'],'Changing saved option count rejected without partial update');
$v=array('grade_id'=>(string)study_grades()['sd_2']['id'],'subject_id'=>(string)$category,'question_difficulty'=>'','question_kind'=>'single_choice','count'=>'10','minutes'=>'0','option_shuffle'=>'1')+Practice_sheet::defaults();
$start=$ci->Standalone_model->start($user,$v,bin2hex(random_bytes(32)));pdfcheck($start['ok'],'Three-option independent practice starts with shuffle');$state['attempts'][]=$start['id'];file_put_contents($statefile,json_encode($state));
$attempt=$ci->Practice_model->find_attempt($start['id'],$uid);$display=$ci->Practice_model->display_questions($attempt);pdfcheck(count($display)===10&&count(array_filter($display,fn($q)=>count($q['options'])===3))===10,'Independent practice displays exactly three options');
$drill_answers=array();foreach($display as $q)$drill_answers[$q['id']]=$answers[$q['id']];
pdfcheck($ci->Practice_model->save_answers($start['id'],$uid,0,$drill_answers,TRUE)['ok'],'Shuffled three-option answers submitted');
$graded=$ci->Practice_model->find_attempt($start['id'],$uid);pdfcheck($graded['status']==='graded'&&(float)$graded['score']===100.0,'Three-option practice automatically graded 100');
$guest_ip=hash('sha256',$name);$secret=bin2hex(random_bytes(32));
$g=$ci->Guest_practice_model->start($guest_ip,$secret,array('grade_id'=>(string)study_grades()['sd_2']['id'],'subject_id'=>(string)$category,'count'=>'20','start_token'=>$ci->Guest_practice_model->start_token($guest_ip)));pdfcheck($g['ok'],'Guest practice starts with three options and images');
$ga=$ci->Guest_practice_model->attempt($guest_ip,$secret,$g['id']);$ganswers=array();foreach(json_decode($ga['snapshot_json'],TRUE) as $qid=>$q){pdfcheck(count($q['options'])===3,'Guest option count #'.$qid);foreach($q['options'] as $i=>$o)if($o['correct'])$ganswers[$qid]=(string)$i;}
$invalid=$ganswers;$invalid[array_key_first($invalid)]='3';pdfcheck(!$ci->Guest_practice_model->finish($guest_ip,$secret,$g['id'],$invalid)['ok'],'Guest nonexistent fourth option rejected');
pdfcheck($ci->Guest_practice_model->finish($guest_ip,$secret,$g['id'],$ganswers)['ok'],'Guest three-option answers graded');
$ga=$ci->Guest_practice_model->attempt($guest_ip,$secret,$g['id']);pdfcheck((int)$ga['score']===100,'Guest practice score 100');
} finally {
 if(isset($guest_ip)){$ci->db->where('ip_key',$guest_ip)->delete('st_guest_practice_attempts');$ci->db->where('ip_key',$guest_ip)->delete('st_guest_practice');}
 require __DIR__.'/cleanup_qa.php';
 $ci->db->where('id',$category)->delete('st_categories');
}
