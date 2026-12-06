<?php
defined('BASEPATH') OR exit('No direct script access allowed');
/** Digest-bound, optimistic versioned revisions; never inserts or removes scopes. */
class Revise_bank_language_20261204 extends CI_Controller
{
 /** Stage original illustrations for a future versioned revision. No bank mutation. */
 public function media($stage='')
 {
  if(PHP_SAPI!=='cli'||getenv('STUDY_LANGUAGE_REVIEW')!=='1'||!preg_match('/\A(?:0[1-9]|[1-9][0-9]{1,2})\z/',$stage)){show_404();exit(1);}
  $base=FCPATH.'scripts/audit_bahasa_20261204/stage-'.$stage.'/';
  $manifest=$base.'MEDIA-SOURCE.json';if(!is_file($manifest))throw new RuntimeException('Media manifest missing');$digest=hash_file('sha256',$manifest);
  if(!hash_equals($digest,(string)getenv('STUDY_LANGUAGE_PLAN_SHA'))||is_file($base.'RECEIPT.json'))throw new RuntimeException('Media manifest mismatch or stage frozen');
  $m=json_decode(file_get_contents($manifest),true,512,JSON_THROW_ON_ERROR);
  if($m['stage']!==$stage||!preg_match('~\Adocs/kurikulum/(?:kelas-[0-9]{2}-(?:sd|smp|sma)|pengayaan-(?:sd|smp|sma)/kelas-[0-9]{2}-(?:sd|smp|sma))/bank-soal/[a-z0-9-]+/[0-9]{2}-[a-z0-9-]+(?:/revisi-[0-9]+)?\z~',$m['folder'])||!is_array($m['files'])||!count($m['files'])||count($m['files'])>100)throw new RuntimeException('Invalid media manifest');
  $this->load->library('lesson_image_store');$this->config->load('lesson_media',true);
  $root=realpath($this->config->item('root','lesson_media'));
  if(!$root)throw new RuntimeException('Media root unavailable');
  $existing=$base.'MEDIA-NATIVE.json';
  $reuse=is_file($existing)?json_decode(file_get_contents($existing),true,512,JSON_THROW_ON_ERROR):null;
  if($reuse&&($reuse['manifest_sha256']!==$digest||array_keys($reuse['files'])!==array_keys($m['files'])))throw new RuntimeException('Staged media is stale');
  $items=[];
  foreach($m['files']as $name=>$hash){
   if(!preg_match('/\A[a-z0-9][a-z0-9-]*\.png\z/',$name)||!preg_match('/\A[a-f0-9]{64}\z/',$hash))throw new RuntimeException('Invalid media file name/hash');
   $path=FCPATH.$m['folder'].'/gambar/'.$name;
   if(!is_file($path)||is_link($path)||hash_file('sha256',$path)!==$hash)throw new RuntimeException('Media source changed');
  }
  try {
   foreach($m['files']as $name=>$hash){
    if($reuse){$image=$reuse['files'][$name];}
    else{
     $result=$this->lesson_image_store->from_local_file(FCPATH.$m['folder'].'/gambar/'.$name,$name);
     if($result['status']!=='ok')throw new RuntimeException('Native media rejected '.$name);
     $image=$result['image']+['original_name'=>$name,'text_markers_version'=>1];
    }
    $items[$name]=$image;$target=$root.DIRECTORY_SEPARATOR.$image['storage_key'];
    if($image['original_name']!==$name||$this->lesson_image_store->read($image)===false||!is_file($target)||realpath($target)!==$target||!chown($target,'www')||!chgrp($target,'www')||!chmod($target,0600))throw new RuntimeException('Native media readback/ownership mismatch');
   }
   if(!$reuse&&file_put_contents($existing,json_encode(['manifest_sha256'=>$digest,'files'=>$items],JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES|JSON_THROW_ON_ERROR)."\n",LOCK_EX)===false)throw new RuntimeException('Cannot seal media receipt');
  }catch(Throwable $ex){if(!$reuse)foreach($items as $im)$this->lesson_image_store->remove($im['storage_key']);throw $ex;}
  echo json_encode(['status'=>'media_staged','files'=>count($items),'bank_writes'=>0]),PHP_EOL;
 }
 public function index($mode='check',$stage='')
 {
  if(PHP_SAPI!=='cli'||getenv('STUDY_LANGUAGE_REVIEW')!=='1'||!in_array($mode,['check','apply'],true)||!preg_match('/\A(?:0[1-9]|[1-9][0-9]{1,2})\z/',$stage)){show_404();exit(1);}
  $base=FCPATH.'scripts/audit_bahasa_20261204/stage-'.$stage.'/';$file=$base.'PLAN.json';$digest=hash_file('sha256',$file);
  if(!hash_equals($digest,(string)getenv('STUDY_LANGUAGE_PLAN_SHA')))throw new RuntimeException('Plan hash mismatch');
  if(is_file($base.'RECEIPT.json'))throw new RuntimeException('Published revision stage frozen');
  $p=json_decode(file_get_contents($file),true,512,JSON_THROW_ON_ERROR);$review=json_decode(file_get_contents($base.'REVIEW.json'),true,512,JSON_THROW_ON_ERROR);
  if($p['stage']!==$stage||$review['status']!=='reviewed_with_limits'||$review['plan_sha256']!==$digest||$review['questions_read']!==count($p['entries']))throw new RuntimeException('Review missing');
  if(!preg_match('~\Adocs/kurikulum/(?:kelas-[0-9]{2}-(?:sd|smp|sma)|pengayaan-(?:sd|smp|sma)/kelas-[0-9]{2}-(?:sd|smp|sma))/bank-soal/[a-z0-9-]+/[0-9]{2}-[a-z0-9-]+(?:/revisi-[0-9]+)?\z~',$p['folder']))throw new RuntimeException('Invalid source folder');
  foreach($p['source_files']as $name=>$sha)if(basename($name)!==$name||hash_file('sha256',FCPATH.$p['folder'].'/'.$name)!==$sha)throw new RuntimeException('Concurrent source edit');
  foreach(($p['alias_sources']??[]) as $alias){
   $af=$alias['folder'];
   if(!preg_match('~\Adocs/kurikulum/(?:kelas-[0-9]{2}-(?:sd|smp|sma)|pengayaan-(?:sd|smp|sma)/kelas-[0-9]{2}-(?:sd|smp|sma))/bank-soal/[a-z0-9-]+/[0-9]{2}-[a-z0-9-]+(?:/revisi-[0-9]+)?\z~',$af)||$af===$p['folder'])throw new RuntimeException('Invalid shared source folder');
   foreach($alias['source_files'] as $name=>$sha)if(basename($name)!==$name||!is_file(FCPATH.$af.'/'.$name)||hash_file('sha256',FCPATH.$af.'/'.$name)!==$sha)throw new RuntimeException('Concurrent shared source edit: '.$af);
   $stageCsv=$alias['staged_csv'];if(!preg_match('~\AALIASES/[0-9]{3}/impor\.csv\z~',$stageCsv)||!is_file($base.$stageCsv)||hash_file('sha256',$base.$stageCsv)!==$alias['staged_csv_sha256'])throw new RuntimeException('Shared staged source changed');
  }
  $this->load->database();$this->db->db_debug=false;if($this->db->database!=='db_study')throw new RuntimeException('Wrong database');
  $admin=$this->db->query("SELECT u.* FROM st_users u JOIN st_user_roles ur ON ur.user_id=u.id JOIN st_roles r ON r.id=ur.role_id WHERE u.id=1 AND u.status='active' AND r.role_code='system_admin'")->row_array();
  if(!$admin)throw new RuntimeException('Administrator unavailable');$admin['auth_stamp']=study_credential_stamp($admin);$this->load->model('Bank_model');
  $scopeKey=static function($rows){$out=array_map(static function($s){return [(int)$s['subject_id'],(int)$s['grade_id'],$s['difficulty']];},$rows);sort($out);return $out;};
  $pending=[];$fingerprints=[];$ids=[];
  foreach($p['entries']as $e){
   $id=$e['id'];if(isset($ids[$id]))throw new RuntimeException('Duplicate target ID');$ids[$id]=true;
   $old=$this->Bank_model->get($id);$expected=$e['old'];
   if(!$old||$old['question_type']!=='single_choice'||$old['rights_status']!=='owned'||$old['status']!=='published'||$old['content_version']!==$expected['content_version']||$old['fingerprint']!==$expected['fingerprint']||$old['prompt']!==$expected['prompt']||$old['explanation']!==$expected['explanation']||$old['options']!==$expected['options']||$old['image_json']!==$expected['image_json']||$old['source_note']!==$expected['source_note']||$old['question_difficulty']!==$expected['question_difficulty']||$scopeKey($old['scopes'])!==$scopeKey($expected['scopes']))throw new RuntimeException('Question '.$id.' changed; re-review needed');
   $action=$e['action']??'revise';
   if(!in_array($action,['revise','retain'],true))throw new RuntimeException('Unknown editorial disposition');
   $s=$expected['scopes'][0];$image=$e['keep_image']?$old['image']:null;
   if($action==='retain'&&(isset($e['new_image'])||$image!==$old['image']||$e['new_prompt']!==$old['prompt']||$e['new_explanation']!==$old['explanation']||$e['new_options']!==array_column($old['options'],'option_text')))throw new RuntimeException('Retained question has proposed mutation');
   if(isset($e['new_image'])){
    if($e['keep_image']||!isset($e['new_image_source_sha256'],$p['media_native_sha256'],$p['media_source_sha256']))throw new RuntimeException('Unsealed replacement media');
    $manifest=$base.'MEDIA-SOURCE.json';$media=$base.'MEDIA-NATIVE.json';
    if(hash_file('sha256',$manifest)!==$p['media_source_sha256']||hash_file('sha256',$media)!==$p['media_native_sha256'])throw new RuntimeException('Replacement media receipt changed');
    $m=json_decode(file_get_contents($manifest),true,512,JSON_THROW_ON_ERROR);$n=json_decode(file_get_contents($media),true,512,JSON_THROW_ON_ERROR);
    $name=$e['new_image']['original_name'];
    if($m['stage']!==$stage||$m['folder']!==$p['folder']||$n['manifest_sha256']!==$p['media_source_sha256']||!preg_match('/\A[a-z0-9][a-z0-9-]*\.png\z/',$name)||($m['files'][$name]??null)!==$e['new_image_source_sha256']||($n['files'][$name]??null)!==$e['new_image']||hash_file('sha256',FCPATH.$p['folder'].'/gambar/'.$name)!==$e['new_image_source_sha256'])throw new RuntimeException('Replacement media source mismatch');
    $this->load->library('lesson_image_store');$image=$e['new_image'];
    if($this->lesson_image_store->read($image)===false)throw new RuntimeException('Replacement media unreadable');
   }

   $row=['mapel'=>$s['subject'],'kelas'=>$s['grade'],'tingkat'=>$s['difficulty'],'kesulitan'=>$old['question_difficulty']??'','soal'=>$e['new_prompt'],'a'=>$e['new_options'][0],'b'=>$e['new_options'][1],'c'=>$e['new_options'][2],'d'=>$e['new_options'][3],'kunci'=>'ABCD'[$e['correct']],'bahasan'=>$e['new_explanation'],'gambar'=>$image?'__existing_image__':''];
   $q=$this->Bank_model->normalize_rows([$row],$old['rights_status'],$old['source_note'],$image?['__existing_image__'=>$image]:[])[0];
   if($q['image']!==$image||$q['options']!==$e['new_options']||$q['prompt']!==$e['new_prompt']||$q['explanation']!==$e['new_explanation']||$q['question_difficulty']!==$old['question_difficulty'])throw new RuntimeException('Normalization changed expected content');
   foreach($old['options']as $i=>$o)if((int)$o['is_correct']!==($i===$e['correct']?1:0))throw new RuntimeException('Historical key positions must remain');
   if(isset($fingerprints[$q['fingerprint']])||$this->Bank_model->rows('SELECT question_id FROM st_bank_questions WHERE fingerprint=? AND question_id<>?',[$q['fingerprint'],$id]))throw new RuntimeException('Duplicate revised content');
   if($action==='retain'&&$q['fingerprint']!==$old['fingerprint'])throw new RuntimeException('Retained question fingerprint differs');
   $fingerprints[$q['fingerprint']]=true;$pending[]=[$e,$old,$q,$action];
  }
  if($mode==='check'){echo json_encode(['status'=>'ready','stage'=>$stage,'questions'=>count($pending),'native_normalization_and_duplicate_checks'=>true]),PHP_EOL;return;}
  $done=[];
  foreach($pending as [$e,$old,$q,$action]){
   if($action==='revise'){
    $r=$this->Bank_model->save($admin,(string)$e['id'],(string)$old['content_version'],$q,'published');if(empty($r['ok']))throw new RuntimeException('Native save refused '.$e['id']);
   }
   $now=$this->Bank_model->get($e['id']);
   if($action==='retain'&&$now!==$old)throw new RuntimeException('Retained question changed during readback');
   if((int)$now['content_version']!==(int)$old['content_version']+($action==='retain'?0:1)||$now['status']!=='published'||$now['prompt']!==$q['prompt']||$now['explanation']!==$q['explanation']||$now['fingerprint']!==$q['fingerprint']||$now['image']!==$q['image']||$now['scopes']!==$old['scopes']||$now['source_note']!==$old['source_note']||$now['rights_status']!==$old['rights_status']||$now['question_difficulty']!==$old['question_difficulty'])throw new RuntimeException('Question readback differs');
   foreach($now['options']as $i=>$o)if($o['id']!==$old['options'][$i]['id']||$o['sort_order']!==$old['options'][$i]['sort_order']||$o['is_correct']!==$old['options'][$i]['is_correct']||$o['option_text']!==$q['options'][$i])throw new RuntimeException('Option readback differs');
   $done[]=['id'=>$e['id'],'number'=>$e['number'],'old_version'=>(int)$old['content_version'],'new_version'=>(int)$now['content_version'],'fingerprint'=>$now['fingerprint'],'exact_readback'=>true,'action'=>$action];
   file_put_contents($base.'IN-PROGRESS.json',json_encode(['plan_sha256'=>$digest,'entries'=>$done],JSON_PRETTY_PRINT|JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR).PHP_EOL,LOCK_EX);
  }
  $receipt=['status'=>'published_revisions','stage'=>$stage,'plan_sha256'=>$digest,'questions'=>count($done),'questions_revised'=>count(array_filter($done,static function($d){return $d['action']==='revise';})),'questions_retained'=>count(array_filter($done,static function($d){return $d['action']==='retain';})),'entries'=>$done,'new_questions'=>0,'ids_options_keys_scopes_status_preserved'=>true];
  file_put_contents($base.'RECEIPT.json',json_encode($receipt,JSON_PRETTY_PRINT|JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR).PHP_EOL,LOCK_EX);
  echo json_encode(['status'=>$receipt['status'],'exact_readbacks'=>count($done),'revised'=>$receipt['questions_revised'],'retained'=>$receipt['questions_retained'],'new_questions'=>0]),PHP_EOL;
 }
}
