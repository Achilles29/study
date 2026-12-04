<?php
defined('BASEPATH') OR exit('No direct script access allowed');
/** Digest-bound, optimistic versioned revisions; never inserts or removes scopes. */
class Revise_bank_language_20261204 extends CI_Controller
{
 public function index($mode='check',$stage='')
 {
  if(PHP_SAPI!=='cli'||getenv('STUDY_LANGUAGE_REVIEW')!=='1'||!in_array($mode,['check','apply'],true)||!preg_match('/\A[0-9]{2}\z/',$stage)){show_404();exit(1);}
  $base=FCPATH.'scripts/audit_bahasa_20261204/stage-'.$stage.'/';$file=$base.'PLAN.json';$digest=hash_file('sha256',$file);
  if(!hash_equals($digest,(string)getenv('STUDY_LANGUAGE_PLAN_SHA')))throw new RuntimeException('Plan hash mismatch');
  if(is_file($base.'RECEIPT.json'))throw new RuntimeException('Published revision stage frozen');
  $p=json_decode(file_get_contents($file),true,512,JSON_THROW_ON_ERROR);$review=json_decode(file_get_contents($base.'REVIEW.json'),true,512,JSON_THROW_ON_ERROR);
  if($p['stage']!==$stage||$review['status']!=='reviewed_with_limits'||$review['plan_sha256']!==$digest||$review['questions_read']!==count($p['entries']))throw new RuntimeException('Review missing');
  if(!preg_match('~\Adocs/kurikulum/(?:kelas-[0-9]{2}-(?:sd|smp|sma)|pengayaan-(?:sd|smp|sma)/kelas-[0-9]{2}-(?:sd|smp|sma))/bank-soal/[a-z0-9-]+/[0-9]{2}-[a-z0-9-]+(?:/revisi-[0-9]+)?\z~',$p['folder']))throw new RuntimeException('Invalid source folder');
  foreach($p['source_files']as $name=>$sha)if(basename($name)!==$name||hash_file('sha256',FCPATH.$p['folder'].'/'.$name)!==$sha)throw new RuntimeException('Concurrent source edit');
  $this->load->database();$this->db->db_debug=false;if($this->db->database!=='db_study')throw new RuntimeException('Wrong database');
  $admin=$this->db->query("SELECT u.* FROM st_users u JOIN st_user_roles ur ON ur.user_id=u.id JOIN st_roles r ON r.id=ur.role_id WHERE u.id=1 AND u.status='active' AND r.role_code='system_admin'")->row_array();
  if(!$admin)throw new RuntimeException('Administrator unavailable');$admin['auth_stamp']=study_credential_stamp($admin);$this->load->model('Bank_model');
  $scopeKey=static function($rows){$out=array_map(static function($s){return [(int)$s['subject_id'],(int)$s['grade_id'],$s['difficulty']];},$rows);sort($out);return $out;};
  $pending=[];$fingerprints=[];$ids=[];
  foreach($p['entries']as $e){
   $id=$e['id'];if(isset($ids[$id]))throw new RuntimeException('Duplicate target ID');$ids[$id]=true;
   $old=$this->Bank_model->get($id);$expected=$e['old'];
   if(!$old||$old['question_type']!=='single_choice'||$old['rights_status']!=='owned'||$old['status']!=='published'||$old['content_version']!==$expected['content_version']||$old['fingerprint']!==$expected['fingerprint']||$old['prompt']!==$expected['prompt']||$old['explanation']!==$expected['explanation']||$old['options']!==$expected['options']||$old['image_json']!==$expected['image_json']||$old['source_note']!==$expected['source_note']||$old['question_difficulty']!==$expected['question_difficulty']||$scopeKey($old['scopes'])!==$scopeKey($expected['scopes']))throw new RuntimeException('Question '.$id.' changed; re-review needed');
   $s=$expected['scopes'][0];$image=$e['keep_image']?$old['image']:null;
   $row=['mapel'=>$s['subject'],'kelas'=>$s['grade'],'tingkat'=>$s['difficulty'],'kesulitan'=>$old['question_difficulty']??'','soal'=>$e['new_prompt'],'a'=>$e['new_options'][0],'b'=>$e['new_options'][1],'c'=>$e['new_options'][2],'d'=>$e['new_options'][3],'kunci'=>'ABCD'[$e['correct']],'bahasan'=>$e['new_explanation'],'gambar'=>$image?'__existing_image__':''];
   $q=$this->Bank_model->normalize_rows([$row],$old['rights_status'],$old['source_note'],$image?['__existing_image__'=>$image]:[])[0];
   if($q['image']!==$image||$q['options']!==$e['new_options']||$q['prompt']!==$e['new_prompt']||$q['explanation']!==$e['new_explanation']||$q['question_difficulty']!==$old['question_difficulty'])throw new RuntimeException('Normalization changed expected content');
   foreach($old['options']as $i=>$o)if((int)$o['is_correct']!==($i===$e['correct']?1:0))throw new RuntimeException('Historical key positions must remain');
   if(isset($fingerprints[$q['fingerprint']])||$this->Bank_model->rows('SELECT question_id FROM st_bank_questions WHERE fingerprint=? AND question_id<>?',[$q['fingerprint'],$id]))throw new RuntimeException('Duplicate revised content');
   $fingerprints[$q['fingerprint']]=true;$pending[]=[$e,$old,$q];
  }
  if($mode==='check'){echo json_encode(['status'=>'ready','stage'=>$stage,'questions'=>count($pending),'native_normalization_and_duplicate_checks'=>true]),PHP_EOL;return;}
  $done=[];
  foreach($pending as [$e,$old,$q]){
   $r=$this->Bank_model->save($admin,(string)$e['id'],(string)$old['content_version'],$q,'published');if(empty($r['ok']))throw new RuntimeException('Native save refused '.$e['id']);
   $now=$this->Bank_model->get($e['id']);
   if((int)$now['content_version']!==(int)$old['content_version']+1||$now['status']!=='published'||$now['prompt']!==$q['prompt']||$now['explanation']!==$q['explanation']||$now['fingerprint']!==$q['fingerprint']||$now['image']!==$q['image']||$now['scopes']!==$old['scopes']||$now['source_note']!==$old['source_note']||$now['rights_status']!==$old['rights_status']||$now['question_difficulty']!==$old['question_difficulty'])throw new RuntimeException('Question readback differs');
   foreach($now['options']as $i=>$o)if($o['id']!==$old['options'][$i]['id']||$o['sort_order']!==$old['options'][$i]['sort_order']||$o['is_correct']!==$old['options'][$i]['is_correct']||$o['option_text']!==$q['options'][$i])throw new RuntimeException('Option readback differs');
   $done[]=['id'=>$e['id'],'number'=>$e['number'],'old_version'=>(int)$old['content_version'],'new_version'=>(int)$now['content_version'],'fingerprint'=>$now['fingerprint'],'exact_readback'=>true];
   file_put_contents($base.'IN-PROGRESS.json',json_encode(['plan_sha256'=>$digest,'entries'=>$done],JSON_PRETTY_PRINT|JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR).PHP_EOL,LOCK_EX);
  }
  $receipt=['status'=>'published_revisions','stage'=>$stage,'plan_sha256'=>$digest,'questions'=>count($done),'entries'=>$done,'new_questions'=>0,'ids_options_keys_scopes_status_preserved'=>true];
  file_put_contents($base.'RECEIPT.json',json_encode($receipt,JSON_PRETTY_PRINT|JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR).PHP_EOL,LOCK_EX);
  echo json_encode(['status'=>$receipt['status'],'exact_readbacks'=>count($done),'new_questions'=>0]),PHP_EOL;
 }
}
