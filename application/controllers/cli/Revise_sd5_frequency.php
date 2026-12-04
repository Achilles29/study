<?php
defined('BASEPATH') OR exit('No direct script access allowed');
/** Four explicitly reviewed Grade5 physics clarifications, using versioned native edits. */
class Revise_sd5_frequency extends CI_Controller
{
 public function index($mode='check')
 {
  if(PHP_SAPI!=='cli'||getenv('STUDY_REVISE_SD5_FREQUENCY')!=='1'||!in_array($mode,array('check','apply'),TRUE)){show_404();exit(1);}
  $path=FCPATH.'scripts/sd5_stage1/FREQUENCY-REVISION-PLAN.json';$digest=hash_file('sha256',$path);
  if($mode==='apply'&&!hash_equals($digest,(string)getenv('STUDY_REVISE_SD5_SHA')))throw new RuntimeException('Revision digest gate disabled.');
  $plan=json_decode(file_get_contents($path),TRUE,512,JSON_THROW_ON_ERROR);
  $folder='docs/kurikulum/kelas-05-sd/bank-soal/ipas/04-cahaya-bunyi-dan-energi';
  if(($plan['review_complete']??FALSE)!==TRUE||$plan['folder']!==$folder||count($plan['entries'])!==4||hash_file('sha256',FCPATH.$folder.'/impor.csv')!==$plan['old_csv_sha256'])throw new RuntimeException('Reviewed source drift.');
  $receipt=json_decode(file_get_contents(FCPATH.$folder.'/import-receipt.json'),TRUE,512,JSON_THROW_ON_ERROR);
  $this->load->database();$this->db->db_debug=FALSE;if($this->db->database!=='db_study')throw new RuntimeException('Wrong database.');
  $this->load->model('Bank_model');
  $admin=$this->db->query("SELECT u.* FROM st_users u JOIN st_user_roles ur ON ur.user_id=u.id JOIN st_roles r ON r.id=ur.role_id WHERE u.id=1 AND u.status='active' AND r.role_code='system_admin'")->row_array();
  if(!$admin)throw new RuntimeException('Administrator unavailable.');$admin['auth_stamp']=study_credential_stamp($admin);
  $pending=array();
  foreach($plan['entries']as $offset=>$e){
   $number=77+$offset;$id=(int)$e['id'];if($e['number']!==$number||(int)$receipt['question_ids'][$number-1]!==$id||$receipt['fingerprints'][$number-1]!==$e['old_fingerprint'])throw new RuntimeException('Identity drift.');
   $old=$this->Bank_model->get($id);$row=$e['new_row'];
   if(!$old||$old['status']!=='published'||$old['image']!==NULL||count($old['scopes'])!==1||$row['mapel']!=='ipas'||$row['kelas']!=='sd_5'||$row['kesulitan']!=='sulit'||$row['kunci']!==$e['old_row']['kunci']||$row['gambar']!=='')throw new RuntimeException('Content or scope drift.');
   $q=$this->Bank_model->normalize_rows(array($row),$old['rights_status'],$old['source_note'],array())[0];$scope=$old['scopes'][0];
   if((int)$q['subject_id']!==(int)$scope['subject_id']||(int)$q['grade_id']!==(int)$scope['grade_id']||$q['difficulty']!==$scope['difficulty']||$q['correct']!==array_search($row['kunci'],array('A','B','C','D'),TRUE))throw new RuntimeException('Key or scope changed.');
   $already=$old['fingerprint']===$q['fingerprint'];
   if(!$already&&($old['fingerprint']!==$e['old_fingerprint']||(int)$old['content_version']!==$e['old_version']))throw new RuntimeException('Concurrent edit.');
   if($already&&(int)$old['content_version']!==$e['old_version']+1)throw new RuntimeException('Unexpected resumed version.');
   $other=$this->Bank_model->rows('SELECT question_id FROM st_bank_questions WHERE fingerprint=? AND question_id<>?',array($q['fingerprint'],$id));if($other)throw new RuntimeException('Revision duplicates existing question.');
   $pending[]=array($e,$old,$q,$already);
  }
  if($mode==='check'){echo json_encode(array('status'=>'ready','questions'=>4,'proposal_sha256'=>$digest,'ids_keys_media_scopes_preserved'=>TRUE)),PHP_EOL;return;}
  $results=array();
  foreach($pending as [$e,$old,$q,$already]){
   if(!$already){$r=$this->Bank_model->save($admin,$e['id'],(string)$old['content_version'],$q,'published');if(empty($r['ok']))throw new RuntimeException('Native edit rejected.');}
   $actual=$this->Bank_model->get($e['id']);
   if($actual['status']!=='published'||$actual['prompt']!==$q['prompt']||$actual['explanation']!==$q['explanation']||$actual['fingerprint']!==$q['fingerprint']||$actual['image']!==$old['image']||$actual['scopes']!==$old['scopes']||(int)$actual['content_version']!==$e['old_version']+1)throw new RuntimeException('Revision readback mismatch.');
   foreach($actual['options']as $i=>$option){if($option['id']!==$old['options'][$i]['id']||$option['option_text']!==$q['options'][$i]||(int)$option['is_correct']!==($i===$q['correct']?1:0))throw new RuntimeException('Option drift.');}
   $results[]=array('number'=>$e['number'],'question_id'=>$e['id'],'old_fingerprint'=>$e['old_fingerprint'],'new_fingerprint'=>$q['fingerprint'],'old_version'=>$e['old_version'],'new_version'=>(int)$actual['content_version'],'readback_exact_match'=>TRUE);
   file_put_contents(FCPATH.'scripts/sd5_stage1/FREQUENCY-REVISION-RECEIPT.json',json_encode(array('status'=>'in_progress','proposal_sha256'=>$digest,'entries'=>$results),JSON_PRETTY_PRINT|JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR).PHP_EOL,LOCK_EX);
  }
  $result=array('status'=>'published_revisions','proposal_sha256'=>$digest,'entries'=>$results,'ids_keys_media_scopes_preserved'=>TRUE);
  file_put_contents(FCPATH.'scripts/sd5_stage1/FREQUENCY-REVISION-RECEIPT.json',json_encode($result,JSON_PRETTY_PRINT|JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR).PHP_EOL,LOCK_EX);
  echo json_encode(array('status'=>'published_revisions','verified_revisions'=>4)),PHP_EOL;
 }
}
