<?php
defined('BASEPATH') OR exit('No direct script access allowed');

/** Apply only the explicitly reviewed SD audit edits through native versioned saves. */
class Revise_sd_quality_20261127 extends CI_Controller
{
 public function index($mode='check')
 {
  if(PHP_SAPI!=='cli'||getenv('STUDY_SD_QUALITY_20261127')!=='1'||!in_array($mode,array('check','apply'),TRUE)){show_404();exit(1);}
  $base=FCPATH.'scripts/sd_quality_20261127/';$path=$base.'REVISION-PLAN.json';$digest=hash_file('sha256',$path);
  if($mode==='apply'&&!hash_equals($digest,(string)getenv('STUDY_SD_QUALITY_SHA')))throw new RuntimeException('Revision digest gate disabled.');
  $plan=json_decode(file_get_contents($path),TRUE,512,JSON_THROW_ON_ERROR);
  $review=json_decode(file_get_contents($base.'SEMANTIC-REVIEW.json'),TRUE,512,JSON_THROW_ON_ERROR);
  if(($plan['review_complete']??FALSE)!==TRUE||count($plan['entries'])!==179||$review['status']!=='passed'||$review['proposal_sha256']!==$digest)throw new RuntimeException('Proposal not reviewed.');
  foreach($plan['packages']as $folder=>$info){
   if(!preg_match('~\Adocs/kurikulum/(?:kelas-0[12]-sd|pengayaan-sd/kelas-05-sd)/bank-soal/[a-z0-9-]+/[0-9]{2}-[a-z0-9-]+\z~',$folder)||hash_file('sha256',FCPATH.$folder.'/impor.csv')!==$info['csv_sha256'])throw new RuntimeException('Source package drift.');
  }
  $this->load->database();$this->db->db_debug=FALSE;if($this->db->database!=='db_study')throw new RuntimeException('Wrong database.');
  $this->load->model('Bank_model');
  $admin=$this->db->query("SELECT u.* FROM st_users u JOIN st_user_roles ur ON ur.user_id=u.id JOIN st_roles r ON r.id=ur.role_id WHERE u.id=1 AND u.status='active' AND r.role_code='system_admin'")->row_array();
  if(!$admin)throw new RuntimeException('Administrator unavailable.');$admin['auth_stamp']=study_credential_stamp($admin);
  $expected=array(91382,4134,4136,4140,4142,4146,4148,4152,4154,4158,4160,4164,4166,4170,4172,4176,4178,4182,4184,4188,4190,5668,54772,18408,18412,18414,18416,18430,18410,18418,18420,18422,18424,18426,18428,18432,18434,18436,18438,18440,742,743,1672,1674,1676,1680,1682,1692,1694,1696,1890,1904,2036,2042,2048,2050,2052,2054,2056,2058,2062,2064,2066,2072,2074,2076,2106,2256,2270,2618,2666,2668,2670,2676,2678,2680,2682,2684,2746,2748,2750,2752,2754,2756,2758,2760,2762,2764,2918,2926,2940,2942,2944,3054,3070,3078,3082,3090,3096,3100,3264,3276,3286,3292,3294,3300,3308,3574,3600,3610,3632,3634,3650,3672,3694,3698,3702,3718,3720,3724,3728,3730,3734,3736,3740,3742,3746,3750,3754,3758,3762,3766,3768,3772,3782,3784,3786,3790,3794,3796,3798,3806,3810,3812,3818,3822,3828,3830,3836,3846,3848,3864,3866,3868,3874,3876,3878,3880,3882,3884,3888,3894,3896,3900,3908,3926,3948,3964,3990,4006,4014,4016,4030,4042,4044,4062,4066,4068,4070);
  $ids=array_map(static function($e){return $e['id'];},$plan['entries']);if($ids!==$expected)throw new RuntimeException('Unexpected target identities.');
  $scopes=static function($rows){$out=array_map(static function($s){return array((int)$s['subject_id'],(int)$s['grade_id'],$s['difficulty']);},$rows);sort($out);return $out;};
  $pending=array();
  foreach($plan['entries']as $e){
   $old=$this->Bank_model->get($e['id']);if(!$old||$old['question_type']!=='single_choice'||count($old['scopes'])!==1||$old['rights_status']!==$e['rights_status']||$old['source_note']!==$e['source_note']||$old['question_difficulty']!==$e['question_difficulty']||$old['image']!==($e['image_json']?json_decode($e['image_json'],TRUE):NULL)||$scopes($old['scopes'])!==$scopes($e['expected_scopes']))throw new RuntimeException('Stored context drift.');
   $scope=$e['expected_scopes'][0];
   if(!empty($e['quarantine_only'])){
    if($e['new_status']!=='draft'||$e['new_prompt']!==$e['old_prompt']||$e['new_explanation']!==$e['old_explanation']||$e['new_options']!==array_column($e['old_options'],'option_text'))throw new RuntimeException('Quarantine must preserve all content.');
    $q=array('question_type'=>'single_choice','answer_key'=>NULL,'prompt'=>$old['prompt'],'explanation'=>$old['explanation'],'options'=>array_column($old['options'],'option_text'),'correct'=>$e['correct'],'subject_id'=>(int)$scope['subject_id'],'grade_id'=>(int)$scope['grade_id'],'difficulty'=>$scope['difficulty'],'question_difficulty'=>$old['question_difficulty'],'rights_status'=>$old['rights_status'],'source_note'=>$old['source_note'],'image'=>$old['image'],'fingerprint'=>$old['fingerprint']);
   }else{
    if($old['rights_status']!=='owned'||$e['new_status']!=='published')throw new RuntimeException('Unexpected editable status.');
    $names=$old['image']?'__existing_image__':'';
    $row=array('mapel'=>$scope['subject'],'kelas'=>$scope['grade'],'tingkat'=>$scope['difficulty'],'soal'=>$e['new_prompt'],'a'=>$e['new_options'][0],'b'=>$e['new_options'][1],'c'=>$e['new_options'][2],'d'=>$e['new_options'][3],'kunci'=>array('A','B','C','D')[$e['correct']],'bahasan'=>$e['new_explanation'],'gambar'=>$names,'kesulitan'=>$old['question_difficulty']??'');
    $q=$this->Bank_model->normalize_rows(array($row),$old['rights_status'],$old['source_note'],$old['image']?array($names=>$old['image']):array())[0];
   }
   if($q['image']!==$old['image']||$q['subject_id']!==(int)$scope['subject_id']||$q['grade_id']!==(int)$scope['grade_id']||$q['difficulty']!==$scope['difficulty']||$q['question_difficulty']!==$old['question_difficulty'])throw new RuntimeException('Normalized identity/scope drift.');
   $already=(int)$old['content_version']===$e['old_version']+1&&$old['prompt']===$q['prompt']&&$old['explanation']===$q['explanation']&&$old['fingerprint']===$q['fingerprint']&&$old['status']===$e['new_status'];
   if(!$already&&((int)$old['content_version']!==$e['old_version']||$old['fingerprint']!==$e['old_fingerprint']||$old['prompt']!==$e['old_prompt']||$old['explanation']!==$e['old_explanation']||$old['status']!==$e['old_status']||$old['options']!==$e['old_options']))throw new RuntimeException('Concurrent edit.');
   foreach($old['options']as $i=>$o)if($o['id']!==$e['old_options'][$i]['id']||$o['sort_order']!==$e['old_options'][$i]['sort_order']||(int)$o['is_correct']!==($i===$e['correct']?1:0))throw new RuntimeException('Historical option/key drift.');
   $duplicates=$this->Bank_model->rows('SELECT question_id FROM st_bank_questions WHERE fingerprint=? AND question_id<>?',array($q['fingerprint'],$e['id']));if($duplicates)throw new RuntimeException('Revision '.$e['id'].' duplicates existing question '.$duplicates[0]['question_id']);
   $pending[]=array($e,$old,$q,$already);
  }
  if($mode==='check'){echo json_encode(array('status'=>'ready','questions'=>179,'revised_active'=>34,'quarantine'=>145,'proposal_sha256'=>$digest,'ids_keys_media_scopes_preserved'=>TRUE)),PHP_EOL;return;}
  $results=array();
  foreach($pending as [$e,$old,$q,$already]){
   if(!$already){$r=$this->Bank_model->save($admin,$e['id'],(string)$old['content_version'],$q,$e['new_status']);if(empty($r['ok']))throw new RuntimeException('Native save rejected for '.$e['id']);}
   $now=$this->Bank_model->get($e['id']);
   if($now['prompt']!==$q['prompt']||$now['explanation']!==$q['explanation']||$now['fingerprint']!==$q['fingerprint']||$now['status']!==$e['new_status']||$now['image']!==$old['image']||$now['scopes']!==$old['scopes']||(int)$now['content_version']!==$e['old_version']+1||$now['rights_status']!==$old['rights_status']||$now['source_note']!==$old['source_note'])throw new RuntimeException('Question readback mismatch.');
   foreach($now['options']as $i=>$o)if($o['id']!==$e['old_options'][$i]['id']||$o['sort_order']!==$e['old_options'][$i]['sort_order']||$o['option_text']!==$q['options'][$i]||(int)$o['is_correct']!==($i===$q['correct']?1:0))throw new RuntimeException('Option readback mismatch.');
   $results[]=array('question_id'=>$e['id'],'old_version'=>$e['old_version'],'new_version'=>(int)$now['content_version'],'old_fingerprint'=>$e['old_fingerprint'],'new_fingerprint'=>$now['fingerprint'],'new_status'=>$now['status'],'readback_exact_match'=>TRUE);
   file_put_contents($base.'APPLY-RECEIPT.json',json_encode(array('status'=>'in_progress','proposal_sha256'=>$digest,'entries'=>$results),JSON_PRETTY_PRINT|JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR).PHP_EOL,LOCK_EX);
  }
  $receipt=array('status'=>'published_revisions','proposal_sha256'=>$digest,'questions'=>179,'revised_active'=>34,'quarantined'=>145,'ids_keys_options_media_scopes_preserved'=>TRUE,'entries'=>$results);
  file_put_contents($base.'APPLY-RECEIPT.json',json_encode($receipt,JSON_PRETTY_PRINT|JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR).PHP_EOL,LOCK_EX);
  echo json_encode(array('status'=>'published_revisions','exact_readbacks'=>179,'revised_active'=>34,'quarantined'=>145)),PHP_EOL;
 }
}
