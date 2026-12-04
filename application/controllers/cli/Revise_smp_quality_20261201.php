<?php
defined('BASEPATH') OR exit('No direct script access allowed');
class Revise_smp_quality_20261201 extends CI_Controller
{
 public function index($mode='')
 {
  if(PHP_SAPI!=='cli'||getenv('STUDY_RETIRE_SMP_20261201')!=='1'||!in_array($mode,array('check','apply'),TRUE)){show_404();exit(1);}
  $base=FCPATH.'scripts/smp_quality_g9_20261201/';$file=$base.'REPLACEMENT-PLAN.json';$sha=hash_file('sha256',$file);
  if($mode==='apply'&&getenv('STUDY_RETIRE_SMP_SHA')!==$sha)throw new RuntimeException('Digest gate disabled');
  $lock=fopen($base.'retire.lock','c');if(!$lock||!flock($lock,LOCK_EX|LOCK_NB))throw new RuntimeException('Retirement already running');
  $plan=json_decode(file_get_contents($file),TRUE,512,JSON_THROW_ON_ERROR);if(count($plan)!==770)throw new RuntimeException('Unexpected scope');
  $this->load->database();$this->db->db_debug=FALSE;if($this->db->database!=='db_study')throw new RuntimeException('Target denied');
  $this->load->model('Bank_model');
  $user=$this->db->query("SELECT u.* FROM st_users u JOIN st_user_roles ur ON ur.user_id=u.id JOIN st_roles r ON r.id=ur.role_id WHERE u.id=1 AND u.status='active' AND r.role_code='system_admin'")->row_array();if(!$user)throw new RuntimeException('Admin missing');$user['auth_stamp']=study_credential_stamp($user);
  $completed=array();$journal=$base.'RETIRE-JOURNAL.jsonl';
  if(is_file($journal))foreach(file($journal,FILE_IGNORE_NEW_LINES|FILE_SKIP_EMPTY_LINES)as $line){$entry=json_decode($line,TRUE,512,JSON_THROW_ON_ERROR);if($entry['plan_sha256']!==$sha)throw new RuntimeException('Journal plan changed');$completed[$entry['id']]=$entry;}
  if(is_file($base.'RETIRE-RECEIPT.json')&&$mode==='apply')throw new RuntimeException('Completed revision is frozen');
  $counts=array('archive'=>0,'remove_scope'=>0);$exam_refs=0;
  foreach($plan as $e){
   if(!in_array($e['subject'],array('matematika','ipa','bahasa-indonesia'),TRUE)||!in_array($e['action'],array('archive','remove_scope'),TRUE)||$e['scope']['grade']!=='smp_8')throw new RuntimeException('Plan entry outside scope');
   $q=$this->Bank_model->get($e['id']);if(!$q||$q['fingerprint']!==$e['fingerprint'])throw new RuntimeException('Question changed');
   if(isset($completed[$e['id']])){if((int)$q['content_version']!==$e['version']+1)throw new RuntimeException('Completed revision changed');continue;}
   if($q['status']!=='published'||(int)$q['content_version']!==$e['version'])throw new RuntimeException('Version conflict');
   $scope=array_filter($q['scopes'],static function($s)use($e){return (int)$s['subject_id']===(int)$e['scope']['subject_id']&&(int)$s['grade_id']===(int)$e['scope']['grade_id']&&$s['difficulty']===$e['scope']['difficulty'];});if(count($scope)!==1)throw new RuntimeException('Scope conflict');
   if(($e['action']==='archive')!==(count($q['scopes'])===1))throw new RuntimeException('Unexpected cross-grade scopes');
   $linked=$this->db->query('SELECT COUNT(*) n FROM st_exam_questions x JOIN st_exam_templates t ON t.id=x.exam_id WHERE x.question_id=? AND t.grade_id=?',array($e['id'],$e['scope']['grade_id']))->row_array();$exam_refs+=(int)$linked['n'];$counts[$e['action']]++;
  }
  if($exam_refs)throw new RuntimeException('Questions linked to grade8 exam templates need reconciliation before removal');
  if($mode==='check'){echo json_encode(array('status'=>'ready','plan_sha256'=>$sha,'planned'=>770,'actions'=>$counts,'grade8_exam_links'=>$exam_refs),JSON_THROW_ON_ERROR),PHP_EOL;return;}
  // Every replacement package must already be committed and exactly read back.
  $build=json_decode(file_get_contents($base.'BUILD.json'),TRUE,512,JSON_THROW_ON_ERROR);
  foreach($build as $e)if($e['grade']===8){
   $p=FCPATH.$e['folder'];$receipt=json_decode(file_get_contents($p.'/import-receipt.json'),TRUE,512,JSON_THROW_ON_ERROR);
   if($receipt['status']!=='published'||$receipt['readback_exact_matches']!==100||$receipt['sha256_csv']!==hash_file('sha256',$p.'/impor.csv'))throw new RuntimeException('Replacement package unverified');
  }
  foreach($plan as $e){
   if(isset($completed[$e['id']]))continue;
   $q=$this->Bank_model->get($e['id']);if((int)$q['content_version']!==$e['version']||$q['fingerprint']!==$e['fingerprint'])throw new RuntimeException('Concurrent version conflict');
   if($e['action']==='remove_scope')$r=$this->Bank_model->remove_scope($user,(string)$e['id'],(string)$e['version'],(string)$e['scope']['subject_id'],(string)$e['scope']['grade_id'],$e['scope']['difficulty']);
   else{
    $correct=NULL;$options=array();foreach($q['options']as $i=>$o){$options[]=$o['option_text'];if((int)$o['is_correct'])$correct=$i;}
    $input=array('question_type'=>$q['question_type'],'answer_key'=>$q['answer_key'],'prompt'=>$q['prompt'],'explanation'=>$q['explanation'],'options'=>$options,'correct'=>$correct,'subject_id'=>(int)$e['scope']['subject_id'],'grade_id'=>(int)$e['scope']['grade_id'],'difficulty'=>$e['scope']['difficulty'],'question_difficulty'=>$q['question_difficulty'],'rights_status'=>$q['rights_status'],'source_note'=>$q['source_note'],'image'=>$q['image'],'fingerprint'=>$q['fingerprint']);
    $r=$this->Bank_model->save($user,(string)$e['id'],(string)$e['version'],$input,'archived');
   }
   if(!($r['ok']??FALSE))throw new RuntimeException('Native revision failed for '.$e['id']);
   $actual=$this->Bank_model->get($e['id']);if((int)$actual['content_version']!==$e['version']+1||$actual['fingerprint']!==$e['fingerprint']||$actual['prompt']!==$q['prompt']||$actual['explanation']!==$q['explanation']||$actual['options']!==$q['options'])throw new RuntimeException('Post-revision mismatch');
   $scope=array_filter($actual['scopes'],static function($s)use($e){return (int)$s['subject_id']===(int)$e['scope']['subject_id']&&(int)$s['grade_id']===(int)$e['scope']['grade_id'];});
   if($e['action']==='archive'&&($actual['status']!=='archived'||$actual['scopes']!==$q['scopes']))throw new RuntimeException('Archive mismatch');
   if($e['action']==='remove_scope'&&($actual['status']!=='published'||$scope))throw new RuntimeException('Scope removal mismatch');
   $entry=array('id'=>$e['id'],'action'=>$e['action'],'old_version'=>$e['version'],'new_version'=>$e['version']+1,'plan_sha256'=>$sha,'reason'=>$e['reason']);file_put_contents($journal,json_encode($entry,JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR).PHP_EOL,FILE_APPEND|LOCK_EX);$completed[$e['id']]=$entry;
  }
  $receipt=array('status'=>'complete','plan_sha256'=>$sha,'revisions'=>count($completed),'actions'=>array_count_values(array_column($completed,'action')),'content_and_option_ids_preserved'=>TRUE,'entries'=>array_values($completed));file_put_contents($base.'RETIRE-RECEIPT.json',json_encode($receipt,JSON_PRETTY_PRINT|JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR).PHP_EOL,LOCK_EX);echo json_encode(array_diff_key($receipt,array('entries'=>1)),JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR),PHP_EOL;
 }
}
