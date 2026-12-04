<?php
// Run after the CI QA bootstrap; never against the production database.
$ci=&get_instance();if($ci->db->database!=='study_qa_monitor_sso039'||PHP_SAPI!=='cli')exit(2);
$ci->load->model(array('Bank_model','Standalone_model','Practice_model','Essay_review_model'));$ci->load->library(array('question_import','question_pdf'));
function pdfcheck($ok,$label){if(!$ok)throw new RuntimeException($label);echo "PASS $label\n";}
$admin=$ci->db->get_where('st_users',array('username'=>'monitor1'))->row_array();$admin['auth_stamp']=study_credential_stamp($admin);
$name='qa-pdf-'.bin2hex(random_bytes(4));$now=gmdate('Y-m-d H:i:s');$ci->db->insert('st_users',array('username'=>$name,'password_hash'=>password_hash('Pdf-QA-Only-2026!',PASSWORD_DEFAULT),'display_name'=>'QA PDF Uraian','account_kind'=>'adult','learning_stage'=>'adult','status'=>'active','created_at'=>$now,'updated_at'=>$now));$uid=$ci->db->insert_id();$user=$ci->db->get_where('st_users',array('id'=>$uid))->row_array();$user['auth_stamp']=study_credential_stamp($user);
$state=array('user_id'=>$uid,'username'=>$name,'questions'=>array(),'exams'=>array(),'attempts'=>array(),'tokens'=>array(),'images'=>array());$statefile='/tmp/study-pdf-qa.json';file_put_contents($statefile,json_encode($state));
$a=$ci->question_import->analyze(FCPATH.'docs/source/MTK.pdf','pdf',array('mapel'=>'matematika','kelas'=>'sd_1','tingkat'=>'basic','kesulitan'=>''));
pdfcheck(count($a['items'])===32&&count($a['images'])===5,'PDF: 32 questions and 5 raster/vector illustrations');
$images=$ci->question_pdf->store_images($a['images']);$state['images']=$images;unset($a['images']);file_put_contents($statefile,json_encode($state));
$r=$ci->Bank_model->inspect_import($a,'owned','QA PDF sample supplied by owner',$images);pdfcheck($r['ready'],'All 32 rows validated: '.json_encode($r['errors']));
pdfcheck(count(array_filter($r['questions'],fn($q)=>$q['question_type']==='essay'))===2,'Two essays with reference answers');
// Distinguish QA content from any pre-existing bank items.
foreach($r['questions'] as &$q){$q['prompt'].=' [QA '.$name.']';$q['fingerprint']=$ci->Bank_model->fingerprint($q);}unset($q);
$p=$ci->Bank_model->preview($admin,$r['questions']);pdfcheck($p['ok'],'Preview created');$state['tokens'][]=$p['token'];file_put_contents($statefile,json_encode($state));$commit=$ci->Bank_model->commit($admin,$p['token'],TRUE);pdfcheck($commit['ok'],'Import committed');
foreach($r['questions'] as $q)$state['questions'][]=(int)$ci->db->get_where('st_bank_questions',array('fingerprint'=>$q['fingerprint']))->row_array()['question_id'];file_put_contents($statefile,json_encode($state));
pdfcheck($ci->Bank_model->commit($admin,$p['token'],TRUE)['existing']===TRUE,'Duplicate confirmation is idempotent');
$values=array('title'=>'QA PDF mixed exam','grade_id'=>(string)study_grades()['sd_1']['id'],'question_difficulty'=>'','question_kind'=>'mixed','draw_count'=>'0','duration_minutes'=>'0','max_daily'=>'20','credit_price'=>'0','revision'=>'0','status'=>'draft','question_shuffle'=>'0','option_shuffle'=>'0','parent_live_enabled'=>'1','available_from'=>'','available_until'=>'')+Practice_sheet::defaults();
$e=$ci->Exam_model->save($admin,0,$values);pdfcheck($e['ok'],'Mixed exam created');$eid=$e['id'];$state['exams'][]=$eid;file_put_contents($statefile,json_encode($state));
pdfcheck($ci->Exam_model->select($admin,$eid,'1',array_map('strval',$state['questions']))['ok'],'All question types attached');pdfcheck($ci->Exam_model->set_status($admin,$eid,'2','published')['ok'],'Mixed exam published');
$start=$ci->Standalone_model->start($user,array(),bin2hex(random_bytes(32)),$eid);pdfcheck($start['ok'],'Mixed attempt starts');$aid=$start['id'];$state['attempts'][]=$aid;file_put_contents($statefile,json_encode($state));
$attempt=$ci->Practice_model->find_attempt($aid,$uid);$display=$ci->Practice_model->display_questions($attempt);pdfcheck(count($display)===32,'All snapshot types render');foreach($display as $q){pdfcheck(!isset($q['answer_key'])&&!isset($q['explanation'])&&!isset($q['options'][0]['is_correct']),'No answer-key leak #'.$q['id']);}
$answers=array();foreach($state['questions'] as $qid){$q=$ci->Bank_model->get($qid);$answers[$qid]=$q['question_type']==='essay'?'8 stiker; 24 dibagi 4 lalu tambah 2.':(string)array_values(array_filter($q['options'],fn($o)=>$o['is_correct']))[0]['id'];}
$bad=$answers;$bad[$state['questions'][30]]=array('invalid');pdfcheck(!$ci->Practice_model->save_answers($aid,$uid,0,$bad,FALSE)['ok'],'Malformed essay rejected');
$save=$ci->Practice_model->save_answers($aid,$uid,0,$answers,FALSE);pdfcheck($save['ok'],'Essay and PG autosave');$state['browser_attempt']=$aid;$state['browser_exam']=$eid;file_put_contents($statefile,json_encode($state));
$live=$ci->Practice_live_model->answers($attempt);pdfcheck($live[$state['questions'][30]]===$answers[$state['questions'][30]],'Parent live preserves essay text');
$finish=$ci->Practice_model->save_answers($aid,$uid,1,$answers,TRUE);pdfcheck($finish['ok']&&$finish['status']==='submitted','Mixed finish waits for manual grading');$attempt=$ci->Practice_model->find_attempt($aid,$uid);pdfcheck($attempt['score']===NULL,'No misleading zero score while pending');
$scores=array((string)$state['questions'][30]=>'100',(string)$state['questions'][31]=>'50');$feedback=array_fill_keys(array_keys($scores),'Langkah awal sudah benar; jelaskan langkah akhir.');
pdfcheck(!$ci->Essay_review_model->review($user,$aid,'2',$scores,$feedback)['ok'],'Learner cannot grade');
pdfcheck(!$ci->Essay_review_model->review($admin,$aid,'1',$scores,$feedback)['ok'],'Stale review rejected');
pdfcheck($ci->Essay_review_model->review($admin,$aid,'2',$scores,$feedback)['ok'],'Admin manual review succeeds');$graded=$ci->Practice_model->find_attempt($aid,$uid);pdfcheck($graded['status']==='graded'&&(float)$graded['score']===98.44,'Mixed weighted score 98.44 with partial credit');pdfcheck(!$ci->Essay_review_model->review($admin,$aid,'2',$scores,$feedback)['ok'],'Double review cannot overwrite');
$v=array('grade_id'=>(string)study_grades()['sd_1']['id'],'subject_id'=>(string)$r['questions'][0]['subject_id'],'question_difficulty'=>'','question_kind'=>'essay','count'=>'2','minutes'=>'0','option_shuffle'=>'1')+Practice_sheet::defaults();$s=$ci->Standalone_model->start($user,$v,bin2hex(random_bytes(32)));pdfcheck($s['ok'],'Essay-only independent practice starts');$state['attempts'][]=$s['id'];$state['browser_attempt']=$s['id'];file_put_contents($statefile,json_encode($state));$d=$ci->Practice_model->display_questions($ci->Practice_model->find_attempt($s['id'],$uid));pdfcheck(count($d)===2&&count(array_filter($d,fn($q)=>$q['question_type']==='essay'))===2,'Essay filter selects only essay snapshots');
echo "QA browser fixture ready.\n";
