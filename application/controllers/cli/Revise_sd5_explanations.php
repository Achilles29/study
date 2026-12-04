<?php
defined('BASEPATH') OR exit('No direct script access allowed');
/** Reviewed explanation-only edits; preserve question and option identities. */
class Revise_sd5_explanations extends CI_Controller
{
 public function index($mode='check')
 {
  if(PHP_SAPI!=='cli'||getenv('STUDY_REVISE_SD5_EXPLANATIONS')!=='1'||!in_array($mode,array('check','apply'),TRUE)){show_404();exit(1);}
  $path=FCPATH.'scripts/sd5_stage1/EXPLANATION-REVISION-PLAN.json';$digest=hash_file('sha256',$path);
  if($mode==='apply'&&!hash_equals($digest,(string)getenv('STUDY_REVISE_SD5_EXPLANATIONS_SHA')))throw new RuntimeException('Revision digest gate disabled.');
  $plan=json_decode(file_get_contents($path),TRUE,512,JSON_THROW_ON_ERROR);
  if(($plan['review_complete']??FALSE)!==TRUE||count($plan['entries'])!==115)throw new RuntimeException('Unreviewed proposal.');
  foreach($plan['csv_sha256']as $folder=>$sha){
   if(!preg_match('~\Adocs/kurikulum/kelas-05-sd/bank-soal/(?:bahasa-indonesia|ipas)/[0-9]{2}-[a-z0-9-]+\z~',$folder)||hash_file('sha256',FCPATH.$folder.'/impor.csv')!==$sha)throw new RuntimeException('Source drift.');
  }
  $this->load->database();$this->db->db_debug=FALSE;if($this->db->database!=='db_study')throw new RuntimeException('Wrong database.');
  $this->load->model('Bank_model');
  $admin=$this->db->query("SELECT u.* FROM st_users u JOIN st_user_roles ur ON ur.user_id=u.id JOIN st_roles r ON r.id=ur.role_id WHERE u.id=1 AND u.status='active' AND r.role_code='system_admin'")->row_array();
  if(!$admin)throw new RuntimeException('Administrator unavailable.');$admin['auth_stamp']=study_credential_stamp($admin);
  $pending=array();$ids=array();
  foreach($plan['entries']as $e){
   $id=(int)$e['id'];$number=(int)$e['number'];$folder=$e['folder'];
   if(!isset($plan['csv_sha256'][$folder])||isset($ids[$id])||$number<1||$number>100)throw new RuntimeException('Identity drift.');$ids[$id]=TRUE;
   $receipt=json_decode(file_get_contents(FCPATH.$folder.'/import-receipt.json'),TRUE,512,JSON_THROW_ON_ERROR);
   if((int)$receipt['question_ids'][$number-1]!==$id||$receipt['fingerprints'][$number-1]!==$e['old_fingerprint'])throw new RuntimeException('Receipt drift.');
   $row=$e['new_row'];$oldRow=$e['old_row'];$same=$row;$same['bahasan']=$oldRow['bahasan'];
   if($same!==$oldRow||$row['bahasan']===$oldRow['bahasan']||$row['gambar']!==''||$row['kelas']!=='sd_5'||!in_array($row['mapel'],array('bahasa-indonesia','ipas'),TRUE))throw new RuntimeException('Only reviewed explanation edits allowed.');
   $old=$this->Bank_model->get($id);
   if(!$old||$old['status']!=='published'||$old['image']!==NULL||count($old['scopes'])!==1||$old['fingerprint']!==$e['old_fingerprint'])throw new RuntimeException('Stored content drift.');
   $q=$this->Bank_model->normalize_rows(array($row),$old['rights_status'],$old['source_note'],array())[0];$scope=$old['scopes'][0];
   if($q['fingerprint']!==$old['fingerprint']||$q['prompt']!==$old['prompt']||$q['question_difficulty']!==$old['question_difficulty']||(int)$q['subject_id']!==(int)$scope['subject_id']||(int)$q['grade_id']!==(int)$scope['grade_id']||$q['difficulty']!==$scope['difficulty'])throw new RuntimeException('Question or scope changed.');
   foreach($old['options']as $i=>$o){if($o['option_text']!==$q['options'][$i]||(int)$o['is_correct']!==($i===$q['correct']?1:0))throw new RuntimeException('Option or key drift.');}
   $already=$old['explanation']===$q['explanation'];
   if(!$already&&($old['explanation']!==$oldRow['bahasan']||(int)$old['content_version']!==$e['old_version']))throw new RuntimeException('Concurrent edit.');
   if($already&&(int)$old['content_version']!==$e['old_version']+1)throw new RuntimeException('Unexpected resumed version.');
   $pending[]=array($e,$old,$q,$already);
  }
  if($mode==='check'){echo json_encode(array('status'=>'ready','questions'=>count($pending),'proposal_sha256'=>$digest,'explanation_only'=>TRUE)),PHP_EOL;return;}
  $results=array();
  foreach($pending as [$e,$old,$q,$already]){
   if(!$already){$result=$this->Bank_model->save($admin,$e['id'],(string)$old['content_version'],$q,'published');if(empty($result['ok']))throw new RuntimeException('Native save rejected.');}
   $actual=$this->Bank_model->get($e['id']);
   if($actual['status']!=='published'||$actual['prompt']!==$old['prompt']||$actual['explanation']!==$q['explanation']||$actual['fingerprint']!==$old['fingerprint']||$actual['image']!==$old['image']||$actual['scopes']!==$old['scopes']||$actual['options']!==$old['options']||(int)$actual['content_version']!==$e['old_version']+1)throw new RuntimeException('Readback mismatch.');
   $results[]=array('folder'=>$e['folder'],'number'=>$e['number'],'question_id'=>$e['id'],'fingerprint'=>$old['fingerprint'],'old_version'=>$e['old_version'],'new_version'=>(int)$actual['content_version'],'readback_exact_match'=>TRUE);
   file_put_contents(FCPATH.'scripts/sd5_stage1/EXPLANATION-REVISION-RECEIPT.json',json_encode(array('status'=>'in_progress','proposal_sha256'=>$digest,'entries'=>$results),JSON_PRETTY_PRINT|JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR).PHP_EOL,LOCK_EX);
  }
  $report=array('status'=>'published_revisions','proposal_sha256'=>$digest,'entries'=>$results,'explanation_only'=>TRUE);
  file_put_contents(FCPATH.'scripts/sd5_stage1/EXPLANATION-REVISION-RECEIPT.json',json_encode($report,JSON_PRETTY_PRINT|JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR).PHP_EOL,LOCK_EX);
  echo json_encode(array('status'=>'published_revisions','verified_revisions'=>count($results))),PHP_EOL;
 }
}
